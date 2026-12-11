#!/usr/bin/env python3
"""Tạo ảnh khủng long từ PROMPTS_87_KHUNG_LONG_3D.md bằng Gemini API (Nano Banana).

Cách dùng:
    export GEMINI_API_KEY=...            # lấy tại https://aistudio.google.com/apikey
    python3 scripts/tao_anh_gemini.py --from 31          # tạo #31 → #100, bỏ qua ảnh đã có
    python3 scripts/tao_anh_gemini.py --only 31 44 82    # chỉ tạo vài số
    python3 scripts/tao_anh_gemini.py --from 31 --force  # tạo lại cả ảnh đã có

Chỉ dùng thư viện chuẩn của Python, không cần cài thêm gì.
"""
import argparse, base64, json, os, re, sys, time, urllib.error, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROMPTS = ROOT / "PROMPTS_87_KHUNG_LONG_3D.md"
API = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
HEADER = re.compile(r"^### #(\d+) .*?File gợi ý: `([^`]+)`", re.M)
EXT = {"image/png": ".png", "image/jpeg": ".jpg", "image/webp": ".webp"}


def load_prompts():
    text = PROMPTS.read_text(encoding="utf-8")
    items = []
    for m in HEADER.finditer(text):
        num, fname = int(m.group(1)), m.group(2)
        block = re.search(r"```text\n(.*?)\n```", text[m.end():], re.S)
        items.append((num, Path(fname).stem, block.group(1).strip()))
    return items


def existing(outdir, num):
    return sorted(p for p in outdir.glob(f"{num:02d}-*") if p.suffix.lower() in EXT.values())


def generate(key, model, prompt, size, ref):
    parts = []
    if ref:
        parts.append({"inline_data": {"mime_type": "image/png",
                                      "data": base64.b64encode(ref.read_bytes()).decode()}})
        prompt = ("Use the attached image only as a STYLE reference (same 3D clay-toy Pixar look, "
                  "lighting, pastel backdrop and framing). Draw a different animal as described: " + prompt)
    parts.append({"text": prompt})
    body = {"contents": [{"parts": parts}],
            "generationConfig": {"responseModalities": ["IMAGE"],
                                 "imageConfig": {"aspectRatio": "1:1", "imageSize": size}}}
    req = urllib.request.Request(API.format(model=model), data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json", "x-goog-api-key": key})
    with urllib.request.urlopen(req, timeout=300) as r:
        data = json.load(r)
    for cand in data.get("candidates", []):
        for p in cand.get("content", {}).get("parts", []):
            inline = p.get("inlineData") or p.get("inline_data")
            if inline:
                return inline.get("mimeType") or inline.get("mime_type"), base64.b64decode(inline["data"])
    raise RuntimeError("Không có ảnh trong phản hồi: " + json.dumps(data)[:500])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--from", dest="start", type=int, default=31)
    ap.add_argument("--to", dest="end", type=int, default=100)
    ap.add_argument("--only", type=int, nargs="*")
    ap.add_argument("--out", default="images")
    ap.add_argument("--model", default=os.environ.get("GEMINI_IMAGE_MODEL", "gemini-3.1-flash-image-preview"))
    ap.add_argument("--size", default="2K", help="1K / 2K / 4K (ảnh cũ là 2048x2048 = 2K)")
    ap.add_argument("--ref", default="images/30-nigersaurus.png", help="ảnh tham chiếu phong cách; '' để tắt")
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()

    key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not key:
        sys.exit("Thiếu GEMINI_API_KEY")
    outdir = ROOT / a.out
    outdir.mkdir(parents=True, exist_ok=True)
    ref = (ROOT / a.ref) if a.ref else None
    todo = [it for it in load_prompts()
            if (it[0] in a.only if a.only else a.start <= it[0] <= a.end)]
    failed = []
    for i, (num, stem, prompt) in enumerate(todo, 1):
        if existing(outdir, num) and not a.force:
            print(f"[{i}/{len(todo)}] #{num} đã có, bỏ qua"); continue
        for attempt in range(4):
            try:
                mime, img = generate(key, a.model, prompt, a.size, ref)
                path = outdir / (stem + EXT.get(mime, ".png"))
                path.write_bytes(img)
                print(f"[{i}/{len(todo)}] #{num} → {path.relative_to(ROOT)} ({len(img)//1024} KB)")
                break
            except urllib.error.HTTPError as e:
                msg = e.read().decode()[:300]
                print(f"  #{num} lỗi HTTP {e.code} (lần {attempt+1}): {msg}")
                if e.code in (400, 401, 403, 404):
                    break
                time.sleep(15 * (attempt + 1))
            except Exception as e:
                print(f"  #{num} lỗi (lần {attempt+1}): {e}")
                time.sleep(10)
        else:
            failed.append(num)
        if not existing(outdir, num) and num not in failed:
            failed.append(num)
    print("Xong." + (f" Chưa tạo được: {failed}" if failed else ""))


if __name__ == "__main__":
    main()
