#!/usr/bin/env python3
"""Tạo giọng đọc truyện bé ngủ bằng Gemini TTS rồi cắt ra mỗi trang một file mp3.

    GEMINI_API_KEY=... python3 scripts/tao_giong_doc.py [all|1,2,3] [nu|nam|both]

Mỗi truyện chỉ tốn 1 lượt gọi cho mỗi giọng (gói miễn phí chỉ có 10 lượt/ngày cho mỗi mẫu):
đọc cả truyện, có <long pause> giữa các đoạn, rồi dò khoảng lặng để cắt thành từng trang.
Giọng mẹ (nu, Sulafat) và giọng bố (nam, Algieba) dùng hai mẫu khác nhau để có 2 hạn mức.

File ra: audio/truyen/NNN-slug-nu-K.mp3 / -nam-K.mp3, K = trang 1..n (trang 1 có tên truyện,
trang cuối có bài học). Truyện đã đủ file thì bỏ qua. Hết lượt trong ngày thì bỏ giọng đó,
chạy lại hôm sau. Cần ffmpeg. Xong thì chạy python3 scripts/tao_truyen.py.
"""
import base64, io, json, os, re, subprocess, sys, tempfile, time, urllib.error, urllib.request, wave
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "audio" / "truyen"
SRC = ROOT / "truyen" / "truyen-be-ngu.json"
API = "https://generativelanguage.googleapis.com/v1beta/interactions"
VOICES = {
    "nu": ("gemini-3.8-flash-tts", "Sulafat", "a loving young mother"),
    "nam": ("gemini-3.8-flash-lite-tts", "Algieba", "a loving young father"),
}
SEC_PER_CHAR = 0.075   # đọc chậm khoảng 0.1 s/chữ; ngắn hơn mức này là bị bỏ sót chữ, làm lại


class DailyLimit(Exception):
    pass


def story_text(s):
    return (s["title"] + ". <long pause> " + " <long pause> ".join(s["parts"]) +
            " <long pause> Bài học: " + s["lesson"])


def tts(text, model, voice, who):
    """Trả về file wav (bytes). Cách dặn giọng nằm trong speech_metadata nên không bị đọc thành tiếng."""
    body = {"model": model,
            "input": [{"type": "user_input", "content": [{"type": "text", "text": text, "annotations": [{
                "type": "speech_metadata",
                "style": who + " telling a bedtime story in Vietnamese: slow, gentle, warm and expressive"}]}]}],
            "response_format": {"type": "audio"},
            "generation_config": {"speech_config": [{"voice": voice}]}}
    for attempt in range(6):
        try:
            req = urllib.request.Request(API, data=json.dumps(body).encode(), headers={
                "Content-Type": "application/json", "x-goog-api-key": os.environ["GEMINI_API_KEY"]})
            r = json.load(urllib.request.urlopen(req, timeout=300))
            return base64.b64decode(r["steps"][-1]["content"][0]["data"])
        except urllib.error.HTTPError as e:
            msg = e.read().decode().replace("\n", " ")
            print("HTTP", e.code, msg[:300], flush=True)
            if e.code == 429 and re.search(r"per ?day", msg, re.I):
                raise DailyLimit(model)
            time.sleep(30 * (attempt + 1))
        except Exception as e:  # mạng chập chờn, trả về thiếu dữ liệu
            print("ERR", e, flush=True)
            time.sleep(20)
    raise RuntimeError("TTS lỗi nhiều lần")


def wav_seconds(wav):
    with wave.open(io.BytesIO(wav)) as w:
        return w.getnframes() / w.getframerate()


def silences(path):
    err = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af", "silencedetect=n=-38dB:d=0.35",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", err)]
    en = [(float(a), float(b)) for a, b in re.findall(r"silence_end: ([\d.]+) \| silence_duration: ([\d.]+)", err)]
    return [(s, e, d) for s, (e, d) in zip(st, en)]


ALIGN_MODEL = "gemini-3.5-flash-lite"


def to_seconds(x):
    """Gemini có lúc trả "00:17" thay vì 17.0."""
    if isinstance(x, str) and ":" in x:
        sec = 0.0
        for part in x.split(":"):
            sec = sec * 60 + float(part)
        return sec
    return float(x)


def align(s, path, total):
    """Hỏi Gemini mỗi đoạn 2..n bắt đầu ở giây thứ mấy trong file audio."""
    starts = [" ".join(p.split()[:7]) for p in s["parts"][1:]]
    prompt = ("Đây là audio đọc một truyện tiếng Việt. Với mỗi câu mở đầu dưới đây, cho biết thời điểm (giây, số thập phân) "
              "mà người đọc BẮT ĐẦU nói câu đó. Trả về đúng một mảng JSON số, theo thứ tự.\n" +
              "\n".join(f"{i + 1}. {x}" for i, x in enumerate(starts)))
    with tempfile.NamedTemporaryFile(suffix=".mp3") as m:
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", path, "-b:a", "48k", m.name], check=True)
        data = base64.b64encode(Path(m.name).read_bytes()).decode()
    body = {"contents": [{"parts": [{"inline_data": {"mime_type": "audio/mp3", "data": data}}, {"text": prompt}]}],
            "generationConfig": {"responseMimeType": "application/json"}}
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{ALIGN_MODEL}:generateContent"
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={
                "Content-Type": "application/json", "x-goog-api-key": os.environ["GEMINI_API_KEY"]})
            r = json.load(urllib.request.urlopen(req, timeout=180))
            times = [to_seconds(x) for x in json.loads(r["candidates"][0]["content"]["parts"][0]["text"])]
            if len(times) == len(starts) and times == sorted(times) and all(1.0 < t < total - 1.0 for t in times):
                return times
            print("align: kết quả lạ", times, flush=True)
        except Exception as e:
            print("align ERR", e, flush=True)
        time.sleep(15)
    return None


def cut_points(s, path, total):
    """Mốc bắt đầu trang 2..n: thời điểm Gemini nghe được, chỉnh về khoảng lặng gần nhất."""
    sil = silences(path)
    times = align(s, path, total)
    if times is None:                           # dự phòng: chia theo độ dài chữ
        segs = [s["title"]] + s["parts"] + ["Bài học: " + s["lesson"]]
        w = [len(x) + 20 for x in segs]
        times = [sum(w[:k + 1]) / sum(w) * total for k in range(1, len(s["parts"]))]
    cuts = []
    for t in times:
        near = [(abs(e - t), a, e) for a, e, d in sil if e - 2.0 <= t <= e + 1.0]
        if near:
            _, a, e = min(near)
            cut = max(a, e - 0.15)
        else:
            cut = max(0.0, t - 0.2)
        cuts.append(round(cut, 2))
    return cuts


def split_pages(s, path, total, names):
    cuts = cut_points(s, path, total)
    bounds = [0.0] + cuts + [total]
    for k, p in enumerate(names):
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(bounds[k]), "-to", str(bounds[k + 1]),
                        "-i", path, "-af", "afade=t=in:d=0.05,apad=pad_dur=0.3", "-c:a", "libmp3lame",
                        "-b:a", "48k", str(p)], check=True)
    return cuts


def make_story(num, s, v):
    model, voice, who = VOICES[v]
    n = len(s["parts"])
    names = [OUT / f"{num:03d}-{s['id']}-{v}-{k}.mp3" for k in range(1, n + 1)]
    if all(p.exists() for p in names):
        return
    text = story_text(s)
    plain = len(text.replace("<long pause>", ""))
    for _ in range(3):
        wav = tts(text, model, voice, who)
        total = wav_seconds(wav)
        if total >= plain * SEC_PER_CHAR:
            break
        print(f"{num:03d} {v}: {total:.1f}s quá ngắn, đọc lại", flush=True)
    with tempfile.NamedTemporaryFile(suffix=".wav") as f:
        f.write(wav); f.flush()
        cuts = split_pages(s, f.name, total, names)
    print(f"{num:03d}-{s['id']}-{v}", round(total, 1), cuts, flush=True)


def main():
    only = sys.argv[1] if len(sys.argv) > 1 else "all"
    which = sys.argv[2] if len(sys.argv) > 2 else "both"
    voices = ["nu", "nam"] if which == "both" else [which]
    data = json.loads(SRC.read_text(encoding="utf-8"))
    stories = [s for t in data["themes"] for s in t["stories"]]
    OUT.mkdir(parents=True, exist_ok=True)
    for num, s in enumerate(stories, 1):
        if only != "all" and str(num) not in only.split(","):
            continue
        for v in list(voices):
            try:
                make_story(num, s, v)
                time.sleep(8)
            except DailyLimit:
                print(f"Hết lượt hôm nay cho giọng {v}", flush=True)
                voices.remove(v)
        if not voices:
            print("DAILY LIMIT", flush=True)
            break


if __name__ == "__main__":
    main()
