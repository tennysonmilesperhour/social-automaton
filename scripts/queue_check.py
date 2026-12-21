#!/usr/bin/env python3
"""What is due to post right now, and is each file safe to post?

  python3 scripts/queue_check.py --day 2026-12-02 [--now 09:10] [--all]

Reads _daily/<day>/queue.md. A row is a block:

  ## 09:07 <id>
  - file: <id>.mp4
  - md5: <hex>
  - status: built
  - held: <reason>        (optional: never post a held row)

A row is refused when it has a held: line, its md5 does not match the file, the
upload copy is missing, or its report says the voice is a placeholder.
"""
import argparse
import datetime as dt
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def parse(text):
    rows, cur = [], None
    for line in text.splitlines():
        m = re.match(r"^##\s+(\d{1,2}:\d{2})\s+(\S+)", line)
        if m:
            cur = {"time": m.group(1).zfill(5), "id": m.group(2)}
            rows.append(cur)
            continue
        m = re.match(r"^-\s+([a-z0-9_]+):\s*(.*)$", line)
        if m and cur is not None:
            cur[m.group(1)] = m.group(2).strip()
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--day", default=dt.date.today().isoformat())
    ap.add_argument("--now", help="HH:MM (default: the clock)")
    ap.add_argument("--all", action="store_true", help="show every row, not only what is due")
    a = ap.parse_args()
    d = ROOT / "_daily" / a.day
    q = d / "queue.md"
    if not q.is_file():
        print(f"no queue for {a.day}: {q}")
        sys.exit(1)
    now = a.now or dt.datetime.now().strftime("%H:%M")
    rows = parse(q.read_text(encoding="utf-8"))
    due = refused = 0
    for r in rows:
        status = r.get("status", "built")
        is_due = r["time"] <= now.zfill(5) and status != "posted"
        if not (a.all or is_due):
            continue
        problems = []
        if status not in ("posted", "built"):
            problems.append("slot is " + status)
        if (d / "claim.json").exists() or (ROOT / "data" / "reel-days" / (a.day + ".json")).exists():
            problems.append("reserved slot")
        if r.get("held"):
            problems.append("held: " + r["held"])
        f = d / r.get("file", r["id"] + ".mp4")
        if not f.is_file():
            problems.append(f"file missing: {f.name}")
        elif r.get("md5") and hashlib.md5(f.read_bytes()).hexdigest() != r["md5"]:
            problems.append("md5 does not match the queue: the file changed after it was checked")
        elif not r.get("md5"):
            problems.append("no md5 on the row")
        upload = d / "upload" / f.name
        if not upload.is_file():
            problems.append("upload copy missing")
        elif f.is_file() and hashlib.sha256(upload.read_bytes()).digest() != hashlib.sha256(f.read_bytes()).digest():
            problems.append("upload differs from reviewed master")
        rep = d / (r["id"] + ".report.json")
        if rep.is_file():
            rj = json.loads(rep.read_text(encoding="utf-8"))
            if not rj.get("ok_to_post"):
                problems.append("report says not ok to post (placeholder voice or frame 0 is not the cover)")
        else:
            problems.append("report.json missing")
        if status == "posted":
            print(f"POSTED   {r['time']} {r['id']}")
        elif problems:
            refused += is_due
            print(f"REFUSED  {r['time']} {r['id']}: " + "; ".join(problems))
        elif is_due:
            due += 1
            print(f"DUE      {r['time']} {r['id']}  platforms: {r.get('platforms', 'facebook, instagram')}")
        else:
            print(f"LATER    {r['time']} {r['id']}")
    print(f"{a.day} at {now}: {due} due, {refused} refused, {len(rows)} rows in the queue")
    if refused or due > 1:
        sys.exit("Do not publish. Resolve held or conflicting rows first.")



if __name__ == "__main__":
    main()
