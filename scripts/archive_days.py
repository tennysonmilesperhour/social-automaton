#!/usr/bin/env python3
"""Move old posting days from _daily/ to _archive/ and drop their heavy leftovers.

  python3 scripts/archive_days.py [--keep-days 3] [--dry-run]

A day is archived when it is older than --keep-days and every queue row in it is
posted or held. Build folders and upload copies are deleted; the finished videos,
covers, sheets, plans, queue and reports are kept.
"""
import argparse
import datetime as dt
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

ap = argparse.ArgumentParser()
ap.add_argument("--keep-days", type=int, default=3)
ap.add_argument("--dry-run", action="store_true")
a = ap.parse_args()
cut = (dt.date.today() - dt.timedelta(days=a.keep_days)).isoformat()
moved = 0
for d in sorted((ROOT / "_daily").glob("20??-??-??")):
    if d.name >= cut:
        continue
    q = d / "queue.md"
    text = q.read_text(encoding="utf-8") if q.is_file() else ""
    blocks = re.split(r"(?m)^## ", text)[1:]
    waiting = [b.split("\n", 1)[0] for b in blocks if "status: posted" not in b and "- held:" not in b]
    if waiting:
        print(f"keep {d.name}: not posted yet: {', '.join(waiting)}")
        continue
    print(f"{'would archive' if a.dry_run else 'archive'} {d.name}")
    if a.dry_run:
        continue
    for heavy in list(d.glob("reels/*/build")) + [d / "upload"]:
        shutil.rmtree(heavy, ignore_errors=True)
    (ROOT / "_archive").mkdir(exist_ok=True)
    shutil.move(str(d), str(ROOT / "_archive" / d.name))
    moved += 1
print(f"{moved} day(s) archived")
