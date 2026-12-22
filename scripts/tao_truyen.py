#!/usr/bin/env python3
"""Đưa 100 truyện kể bé ngủ từ truyen/truyen-be-ngu.json vào index.html
và viết prompt vẽ tranh vào images/truyen/PROMPTS.md.

Cách dùng (sau khi sửa/thêm truyện trong file JSON):
    python3 scripts/tao_truyen.py
Tranh: lưu vào images/truyen/NNN-slug.png (đúng tên trong PROMPTS.md),
rồi chạy python3 scripts/tao_anh_web.py để tạo bản webp cho web.
"""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "truyen" / "truyen-be-ngu.json"
HTML = ROOT / "index.html"
PROMPTS = ROOT / "images" / "truyen" / "PROMPTS.md"
MARK = re.compile(r"/\*TRUYEN_DATA\*/.*?/\*END_TRUYEN_DATA\*/", re.S)
STYLE = ("Generate a square 1:1 image: Adorable friendly 3D Pixar-style illustration for a bedtime story: {scene}, "
         "big expressive glossy eyes, sweet warm smiles, smooth soft 3D clay-toy matte render with soft warm lighting, "
         "gentle pastel colors, children's picture book style for toddlers age 3-5, ultra clean, no text, no letters, square 1:1")


# Tranh từng trang: vẽ 5 trang của một truyện trong CÙNG một cuộc trò chuyện Gemini để nhân vật giống nhau.
# Tranh từng trang: vẽ các trang của một truyện trong CÙNG một cuộc trò chuyện Gemini để nhân vật giống nhau.
PAGE_STYLE = ("Big expressive glossy eyes, sweet warm smiles, smooth soft 3D clay-toy matte render with soft warm lighting, "
              "gentle pastel colors, for toddlers age 3-5, ultra clean, no text, no letters, square 1:1")
PAGE1 = ("Generate a square 1:1 image: Adorable friendly 3D Pixar-style picture book illustration, page 1 of a {n}-page bedtime story. "
         "Characters (keep them exactly the same on every page of this story): {cast}. Scene: {scene}. " + PAGE_STYLE)
PAGEK = ("Generate a square 1:1 image: page {k} of the same bedtime story. Draw a NEW picture with a clearly different "
         "composition, camera angle and action for this scene (not a small edit of the previous picture), same art style and the same characters looking exactly "
         "the same as before ({cast}). Scene: {scene}. " + PAGE_STYLE)
AUDIO = ROOT / "audio" / "truyen"


def page_count(num, sid):
    """Số tranh trang liên tiếp đã có (NNN-slug-1.png, -2.png, ...)."""
    k = 0
    while (ROOT / "images" / "truyen" / f"{num:03d}-{sid}-{k + 1}.png").exists():
        k += 1
    return k


def main():
    data = json.loads(SRC.read_text(encoding="utf-8"))
    themes, stories, prompts = [], [], ["# Prompt tranh minh hoạ Truyện kể bé ngủ (Gemini)", "",
                                        "Lưu tranh vào `images/truyen/` đúng tên file, rồi chạy `python3 scripts/tao_anh_web.py`.", ""]
    num = 0
    for ti, t in enumerate(data["themes"]):
        themes.append({"id": t["id"], "emoji": t["emoji"], "title": t["title"], "en": t["en"]})
        prompts += [f"## {t['emoji']} {t['title']}", ""]
        for s in t["stories"]:
            num += 1
            item = {"num": num, "theme": ti, "id": s["id"], "emoji": s["emoji"], "title": s["title"],
                    "parts": s["parts"], "lesson": s["lesson"]}
            pages = page_count(num, s["id"])
            if pages:
                item["pages"] = pages
            # Giọng đọc: audio/truyen/NNN-slug-nu-K.mp3 (giọng mẹ) / -nam-K.mp3 (giọng bố), đủ mọi trang mới bật
            au = [v for v in ("nu", "nam") if all((AUDIO / f"{num:03d}-{s['id']}-{v}-{k}.mp3").exists()
                                                  for k in range(1, len(s["parts"]) + 1))]
            if au:
                item["audio"] = au
            stories.append(item)
            fname = f"{num:03d}-{s['id']}.png"
            prompts += [f"### #{num} {s['title']} · File: `{fname}`", "```text", STYLE.format(scene=s["scene"]), "```", ""]
            scenes = s.get("pageScenes", [])
            for k, sc in enumerate(scenes, 1):
                pf = f"{num:03d}-{s['id']}-{k}.png"
                tpl = PAGE1 if k == 1 else PAGEK
                prompts += [f"#### #{num} trang {k} · File: `{pf}`", "```text",
                            tpl.format(n=len(scenes), k=k, cast=s["cast"], scene=sc), "```", ""]
    block = ("/*TRUYEN_DATA*/\n    const STORY_THEMES = " + json.dumps(themes, ensure_ascii=False) + ";\n"
             "    const STORIES = " + json.dumps(stories, ensure_ascii=False) + ";\n    /*END_TRUYEN_DATA*/")
    html = HTML.read_text(encoding="utf-8")
    if not MARK.search(html):
        raise SystemExit("Không tìm thấy chỗ /*TRUYEN_DATA*/ trong index.html")
    HTML.write_text(MARK.sub(lambda _: block, html), encoding="utf-8")
    PROMPTS.parent.mkdir(parents=True, exist_ok=True)
    PROMPTS.write_text("\n".join(prompts), encoding="utf-8")
    print(f"Đã ghi {len(stories)} truyện vào index.html và {PROMPTS.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
