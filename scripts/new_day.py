#!/usr/bin/env python3
"""Create a posting day's folder.  python3 scripts/new_day.py --date 2026-12-02"""
import argparse
import datetime as dt
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

ap = argparse.ArgumentParser()
ap.add_argument("--date", help="YYYY-MM-DD (default: tomorrow, local time)")
a = ap.parse_args()
day = a.date or (dt.date.today() + dt.timedelta(days=1)).isoformat()
dt.date.fromisoformat(day)
d = ROOT / "_daily" / day
for sub in ("upload", "plans", "reels"):
    (d / sub).mkdir(parents=True, exist_ok=True)
stubs = {
    "brief.md": f"# Brief for {day}\n\n(Written by the nightly build: general rules, then the reel list.)\n",
    "queue.md": f"# Queue for {day}\n\n(One block per reel. Format: prompts/01-nightly-build.md.)\n",
    "replies.md": f"# Comment replies on {day}\n\n| Time | Platform | Post | Their comment | Our reply |\n|---|---|---|---|---|\n",
}
for name, text in stubs.items():
    if not (d / name).exists():
        (d / name).write_text(text, encoding="utf-8")
print(d)
