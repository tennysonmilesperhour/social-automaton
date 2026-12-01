#!/usr/bin/env python3
"""Build a reel's cover and check it against the cover rules.

  python cover.py --reel path/to/reel --out path/<id>-cover.png

The cover comes from shots.json:
  "cover": { "words": "LILLY × LILLY = *$0*", "bg": "assets/photo.jpg", "focus": [50, 40],
             "kicker": "optional small line", "sub": "optional second line" }

Checks (exit 1 on a failure):
  - 2 to 5 big words
  - the words sit inside y 285 to 1635 of the 1080x1920 frame
  - type is big enough to read when the cover is 135 px wide
Also writes build/cover-135.png. Look at that file: it is what the profile grid shows.
"""
import argparse
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import SAFE_TOP, SAFE_BOTTOM, node_script, read_json, write_json, die  # noqa: E402
from reel import Reel, plain  # noqa: E402

MIN_FONT = 120  # px at 1080 wide = 15 px tall at 135 wide


def build_cover(reel, out, motion_spec=False):
    cover = reel.cfg.get("cover")
    if not cover:
        die("shots.json has no cover")
    reel.build.mkdir(exist_ok=True)
    spec = {"template": "cover", "data": cover, "brand": reel.brand, "duration": 1, "base": reel.dir.as_uri() + "/"}
    spec_path = reel.build / "cover.json"
    write_json(spec_path, spec)
    report = reel.build / "cover-report.json"
    node_script("cards.js", ["--spec", spec_path, "--out", out, "--still", "--at", "0", "--report", report])
    return spec, read_json(report)


def check(reel, out, report):
    problems = []
    words = plain(reel.cfg["cover"].get("words", "")).split()
    if not 2 <= len(words) <= 5:
        problems.append(f"cover needs 2 to 5 big words, got {len(words)}")
    for box in report:
        if box["top"] < SAFE_TOP or box["bottom"] > SAFE_BOTTOM:
            problems.append(f"cover {box['what']} runs outside y {SAFE_TOP} to {SAFE_BOTTOM} (it sits at {box['top']:.0f} to {box['bottom']:.0f})")
        if box["what"] == "words" and box["fontSize"] < MIN_FONT:
            problems.append(f"cover words are {box['fontSize']:.0f} px; under {MIN_FONT} px they do not read at 135 px wide. Use fewer or shorter words.")
    img = Image.open(out).convert("RGB")
    if img.size != (1080, 1920):
        problems.append(f"cover is {img.size}, must be 1080x1920")
    img.resize((135, 240), Image.LANCZOS).save(reel.build / "cover-135.png")
    return problems


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--reel", required=True)
    ap.add_argument("--out")
    a = ap.parse_args()
    reel = Reel(a.reel)
    out = Path(a.out) if a.out else reel.dir / f"{reel.id}-cover.png"
    _, report = build_cover(reel, out)
    problems = check(reel, out, report)
    for p in problems:
        print("ERROR " + p)
    print(f"{out.name}: {'FAILED' if problems else 'ok'}. Now look at {reel.build / 'cover-135.png'} and at the full cover.")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
