#!/usr/bin/env python3
"""One-word captions as a transparent overlay clip.

  python captions.py --voice build/voice.json --out build/captions.mov [--skip-lines 1,7]
                     [--accent "#a8d8ff"] [--total 24.6]

Each spoken word shows alone, from its start until the next word starts. Numbers and
money take the accent colour. Lines listed in --skip-lines get no captions (line 1
normally: the cover already shows the hook words whole).
The clip is a 1080x300 band; compose.py places it. Drawn with PIL, so no libass needed.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import FONTS, FPS, W, read_json, die  # noqa: E402

BAND_H = 300


def clean(word):
    """Caption form of a script word: keep ? and !, drop other edge punctuation."""
    w = word.strip()
    w = re.sub(r"^[\"'(\[]+", "", w)
    w = re.sub(r"[\"')\],.;:]+$", "", w)
    return w.upper()


def draw_word(text, accent, colour_hex, scale=1.0):
    img = Image.new("RGBA", (W, BAND_H), (0, 0, 0, 0))
    if not text:
        return img
    size = 132
    font = ImageFont.truetype(str(FONTS / "Montserrat-900.ttf"), size)
    while size > 60 and font.getlength(text) > 960:
        size -= 6
        font = ImageFont.truetype(str(FONTS / "Montserrat-900.ttf"), size)
    if scale != 1.0:
        font = ImageFont.truetype(str(FONTS / "Montserrat-900.ttf"), max(20, int(size * scale)))
    d = ImageDraw.Draw(img)
    fill = colour_hex if accent else "#ffffff"
    xy = (W // 2, BAND_H // 2)
    d.text((xy[0] + 4, xy[1] + 8), text, font=font, anchor="mm", fill=(0, 0, 0, 150), stroke_width=12, stroke_fill=(0, 0, 0, 150))
    d.text(xy, text, font=font, anchor="mm", fill=fill, stroke_width=12, stroke_fill="#05080c")
    return img


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--voice", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--skip-lines", default="")
    ap.add_argument("--accent", default="#a8d8ff")
    ap.add_argument("--total", type=float, help="clip length in seconds (default: voice length)")
    a = ap.parse_args()

    v = read_json(a.voice)
    skip = {int(x) for x in a.skip_lines.split(",") if x.strip()}
    total = a.total or v["duration"]
    n_frames = int(round(total * FPS))

    # (start_frame, end_frame, text, accent)
    cues = []
    for line in v["lines"]:
        if line["i"] in skip:
            continue
        ws = line["words"]
        for k, w in enumerate(ws):
            text = clean(w["w"])
            if not text:
                continue
            end = ws[k + 1]["start"] if k + 1 < len(ws) else min(w["end"] + 0.12, total)
            cues.append((int(round(w["start"] * FPS)), max(int(round(end * FPS)), int(round(w["start"] * FPS)) + 2), text,
                         bool(re.search(r"\d", text))))

    blank = Image.new("RGBA", (W, BAND_H), (0, 0, 0, 0)).tobytes()
    frames = [None] * n_frames
    for s, e, text, acc in cues:
        full = draw_word(text, acc, a.accent).tobytes()
        pop = [draw_word(text, acc, a.accent, sc).tobytes() for sc in (0.82, 0.94)]
        for f in range(s, min(e, n_frames)):
            frames[f] = pop[f - s] if f - s < 2 else full

    proc = subprocess.Popen(
        ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{BAND_H}",
         "-r", str(FPS), "-i", "-", "-c:v", "qtrle", "-pix_fmt", "argb", a.out], stdin=subprocess.PIPE)
    for fr in frames:
        proc.stdin.write(fr or blank)
    proc.stdin.close()
    if proc.wait() != 0:
        die("ffmpeg could not write the caption clip")
    print(f"{Path(a.out).name}: {len(cues)} caption words over {total:.1f}s")


if __name__ == "__main__":
    main()
