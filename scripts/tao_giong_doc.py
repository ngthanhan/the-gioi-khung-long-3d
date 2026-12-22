#!/usr/bin/env python3
"""Tạo giọng đọc truyện bé ngủ bằng Gemini TTS, mỗi trang một file mp3.

    GEMINI_API_KEY=... python3 scripts/tao_giong_doc.py [all|1,2,3] [nu|nam|both]

File ra: audio/truyen/NNN-slug-nu-K.mp3 (giọng mẹ, Sulafat) và -nam-K.mp3 (giọng bố, Algieba),
K = trang 1..n. Trang 1 có tên truyện, trang cuối có bài học. File đã có thì bỏ qua.
Gặp giới hạn trong ngày (429 PerDay) thì dừng, chạy lại hôm sau. Cần ffmpeg.
Xong thì chạy python3 scripts/tao_truyen.py để trang web biết truyện nào đã có giọng đọc.
"""
import base64, io, json, os, wave, subprocess, sys, tempfile, time, urllib.error, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "audio" / "truyen"
SRC = ROOT / "truyen" / "truyen-be-ngu.json"
MODEL = os.environ.get("TTS_MODEL", "gemini-3.8-flash-tts")
API = "https://generativelanguage.googleapis.com/v1beta/interactions"
VOICES = {"nu": ("Sulafat", "a loving young mother"), "nam": ("Algieba", "a loving young father")}
SEC_PER_CHAR = 0.075   # đọc chậm khoảng 0.1 s/chữ; ngắn hơn mức này là bị bỏ sót chữ, làm lại


def page_texts(s):
    texts = list(s["parts"])
    texts[0] = s["title"] + ". <long pause> " + texts[0]
    texts[-1] = texts[-1] + " <long pause> Bài học: " + s["lesson"]
    return texts


def tts(text, voice, who):
    """Trả về file wav (bytes). Cách dặn giọng nằm trong speech_metadata nên không bị đọc thành tiếng."""
    body = {"model": MODEL,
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
            print("HTTP", e.code, msg[:600], flush=True)
            if e.code == 429 and ("PerDay" in msg or "per day" in msg):
                raise SystemExit("DAILY LIMIT")
            time.sleep(30 * (attempt + 1))
        except Exception as e:  # mạng chập chờn, trả về thiếu dữ liệu
            print("ERR", e, flush=True)
            time.sleep(20)
    raise RuntimeError("TTS lỗi nhiều lần")


def wav_seconds(wav):
    with wave.open(io.BytesIO(wav)) as w:
        return w.getnframes() / w.getframerate()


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
        for v in voices:
            voice, who = VOICES[v]
            for k, text in enumerate(page_texts(s), 1):
                mp3 = OUT / f"{num:03d}-{s['id']}-{v}-{k}.mp3"
                if mp3.exists():
                    continue
                plain = text.replace("<long pause>", "")
                for tries in range(3):
                    wav = tts(text, voice, who)
                    dur = wav_seconds(wav)
                    if dur >= len(plain) * SEC_PER_CHAR:
                        break
                    print(f"{mp3.name}: {dur:.1f}s quá ngắn, đọc lại", flush=True)
                with tempfile.NamedTemporaryFile(suffix=".wav") as f:
                    f.write(wav); f.flush()
                    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f.name, "-af", "apad=pad_dur=0.4",
                                    "-c:a", "libmp3lame", "-b:a", "48k", str(mp3)], check=True)
                print(mp3.name, round(dur, 1), flush=True)
                time.sleep(21)


if __name__ == "__main__":
    main()
