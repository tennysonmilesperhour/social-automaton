#!/usr/bin/env python3
"""Contact sheets for reading a reel line against frame.

  python contact_sheet.py --video day/<id>.mp4 --reel path/to/reel --out day/<id>

Writes:
  <out>-sheet-1.jpg ...  four spoken lines a page. Each row: three frames from that
                         line (start, middle, end) beside the words spoken and the
                         planned visual. Row 0 is frame 0 beside the cover line.
  <out>-strip.jpg        two frames a second across the whole reel.
The agent cannot hear the audio. These sheets are how every line gets read.
"""
import argparse
import subprocess
import sys
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import FONTS, duration, read_json  # noqa: E402
from reel import Reel  # noqa: E402

TW, TH = 270, 480


def grab(video, t, size=(TW, TH)):
    p = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-ss", f"{max(t, 0):.3f}", "-i", str(video), "-frames:v", "1",
                        "-vf", f"scale={size[0]}:{size[1]}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True)
    if len(p.stdout) != size[0] * size[1] * 3:
        if t > 0.1:  # a seek past the final frame returns nothing: step back rather than show a false blank
            return grab(video, t - 0.1, size)
        return Image.new("RGB", size, "#400")
    return Image.frombytes("RGB", size, p.stdout)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", required=True)
    ap.add_argument("--reel", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    r = Reel(a.reel)
    v = read_json(r.build / "voice.json")
    total = duration(a.video)
    bold = ImageFont.truetype(str(FONTS / "Inter-Bold.otf"), 26)
    reg = ImageFont.truetype(str(FONTS / "Inter-Regular.otf"), 24)
    small = ImageFont.truetype(str(FONTS / "Inter-Regular.otf"), 18)

    rows = [("COVER / frame 0", "", r.cover_line or "", [0.0, 0.0, 0.0])]
    for l in v["lines"]:
        vis = r.visual[l["i"] - 1] if l["i"] <= len(r.visual) else ""
        s, e = l["start"], l["end"]
        rows.append((f"LINE {l['i']}   {s:.1f}s to {e:.1f}s", l["text"], vis, [s + 0.12, (s + e) / 2, max(s, e - 0.08)]))
    rows.append(("LAST FRAME", "", "", [total - 0.05] * 3))

    per_page, text_w, pad = 4, 620, 14
    pages = [rows[i:i + per_page] for i in range(0, len(rows), per_page)]
    for pi, page in enumerate(pages, 1):
        sheet = Image.new("RGB", (pad + 3 * (TW + pad) + text_w, pad + len(page) * (TH + pad)), "#101418")
        d = ImageDraw.Draw(sheet)
        for ri, (head, spoken, vis, times) in enumerate(page):
            y = pad + ri * (TH + pad)
            shown = [times[0]] if len(set(times)) == 1 else times
            for ci, t in enumerate(shown):
                sheet.paste(grab(a.video, t), (pad + ci * (TW + pad), y))
                d.text((pad + ci * (TW + pad) + 6, y + 6), f"{t:.2f}s", font=small, fill="#ffd84a", stroke_width=2, stroke_fill="#000")
            x = pad + 3 * (TW + pad) + 8
            d.text((x, y), head, font=bold, fill="#ffd84a")
            yy = y + 42
            if spoken:
                d.text((x, yy), "VOICE", font=small, fill="#8aa")
                yy += 24
                for ln in textwrap.wrap(spoken, 44):
                    d.text((x, yy), ln, font=bold, fill="#fff")
                    yy += 32
                yy += 12
            if vis:
                d.text((x, yy), "PLANNED ON SCREEN", font=small, fill="#8aa")
                yy += 24
                for ln in textwrap.wrap(vis, 48)[:9]:
                    d.text((x, yy), ln, font=reg, fill="#cde")
                    yy += 30
        sheet.save(f"{a.out}-sheet-{pi}.jpg", quality=88)

    # strip: two frames a second
    n = max(1, int(total * 2))
    cols = 10
    sw, sh = 216, 384
    strip = Image.new("RGB", (cols * sw, ((n + cols - 1) // cols) * sh), "#101418")
    d = ImageDraw.Draw(strip)
    for i in range(n):
        t = i / 2
        x, y = (i % cols) * sw, (i // cols) * sh
        strip.paste(grab(a.video, t, (sw, sh)), (x, y))
        d.text((x + 5, y + 5), f"{t:.1f}", font=small, fill="#ffd84a", stroke_width=2, stroke_fill="#000")
    strip.save(f"{a.out}-strip.jpg", quality=85)
    print(f"{len(pages)} sheet(s) and a strip written beside {Path(a.out).name}.mp4")


if __name__ == "__main__":
    main()
