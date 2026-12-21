#!/usr/bin/env python3
"""Tạo bản ảnh nhẹ cho web và cập nhật danh sách ảnh trong các trang HTML.

Ảnh gốc trong images/ là PNG 2048x2048 (~5-6 MB/ảnh) nên tải rất chậm.
Script này:
  1. Tạo bản WebP 1024x1024 (~25 KB/ảnh) vào images/web/ cho mọi ảnh NN-slug.(png|jpg|jpeg|webp) trong images/.
  2. Ghi danh sách ảnh (EXT_IMG_MANIFEST) vào index.html và trang-*.html,
     để trang hiện ngay ảnh thật thay vì dò từng tên file.

Cách dùng (cần Pillow: pip install pillow):
    python3 scripts/tao_anh_web.py
Chạy lại mỗi khi thêm hoặc thay ảnh trong images/.
"""
import hashlib, json, re
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "images"
OUT = SRC / "web"
SIZE, QUALITY = 1024, 82
NAME = re.compile(r"^(\d+)-([a-z0-9-]+)\.(png|jpe?g|webp)$", re.I)
MARK = re.compile(r"const EXT_IMG_MANIFEST = \{.*?\};", re.S)


def dino_ids(html):
    start = html.index("const DINOS = ") + len("const DINOS = ")
    dinos, _ = json.JSONDecoder().raw_decode(html[start:])
    return {d["num"]: d["id"] for d in dinos}


def lam_anh_thu_muc(ten):
    """Ảnh Ứng xử / Truyện bé ngủ: images/<ten>/NN-slug.png -> images/<ten>/web/NN-slug.webp (trang tự tìm theo tên)."""
    src_dir = SRC / ten
    out_dir = src_dir / "web"
    if not src_dir.is_dir():
        return 0
    out_dir.mkdir(exist_ok=True)
    made = 0
    for src in sorted(src_dir.iterdir()):
        if not NAME.match(src.name):
            continue
        dst = out_dir / f"{src.stem}.webp"
        if not dst.exists() or dst.stat().st_mtime < src.stat().st_mtime:
            im = Image.open(src).convert("RGB")
            im.thumbnail((SIZE, SIZE), Image.LANCZOS)
            im.save(dst, "WEBP", quality=QUALITY, method=6)
            made += 1
    return made


def main():
    OUT.mkdir(exist_ok=True)
    pages = [ROOT / "index.html", *sorted(ROOT.glob("trang-*.html"))]
    ids = dino_ids(pages[0].read_text(encoding="utf-8"))
    manifest, made = {}, 0
    for src in sorted(SRC.iterdir()):
        m = NAME.match(src.name)
        if not m or int(m.group(1)) not in ids:
            continue
        dst = OUT / f"{src.stem}.webp"
        if not dst.exists() or dst.stat().st_mtime < src.stat().st_mtime:
            im = Image.open(src).convert("RGB")
            im.thumbnail((SIZE, SIZE), Image.LANCZOS)
            im.save(dst, "WEBP", quality=QUALITY, method=6)
            made += 1
        ver = hashlib.md5(dst.read_bytes()).hexdigest()[:8]  # đổi ảnh thì đổi link, tránh trình duyệt giữ ảnh cũ
        manifest[ids[int(m.group(1))]] = f"images/web/{dst.name}?v={ver}"
    line = "const EXT_IMG_MANIFEST = " + json.dumps(manifest, separators=(",", ":")) + ";"
    for page in pages:
        html = page.read_text(encoding="utf-8")
        if not MARK.search(html):
            raise SystemExit(f"{page.name}: không thấy EXT_IMG_MANIFEST")
        page.write_text(MARK.sub(lambda _: line, html, count=1), encoding="utf-8")
    made += sum(lam_anh_thu_muc(ten) for ten in ("ung-xu", "truyen"))
    print(f"Tạo mới {made} ảnh web, danh sách có {len(manifest)} loài, cập nhật {len(pages)} trang.")


if __name__ == "__main__":
    main()
