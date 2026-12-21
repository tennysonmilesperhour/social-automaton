#!/usr/bin/env python3
"""Delete the video files of reels that went out more than 24 hours ago.

Videos live on the Mac, never in Git. This frees the disk once a reel is out everywhere.

  python3 scripts/prune_videos.py              dry run: what it would delete, what it keeps and why
  python3 scripts/prune_videos.py --apply      delete
  python3 scripts/prune_videos.py --also DIR   also look in another folder (repeatable)

A reel's videos go only when all of these hold:
  - its row in data/posts.jsonl has status posted and a posted_at time with a UTC offset
  - posted_at is at least 24 hours ago
  - instagram, facebook, tiktok and youtube each have a result of posted or skipped
    (posts.py set <id> --result tiktok=posted), and no data/reel-days/<date>.json claim
    for that reel shows a platform in any other state.
Anything pending, claimed, failed, uncertain or missing keeps every file.

What counts as the reel's video: a file named exactly <id>.mp4 (.mov, .m4v), and any video
file inside a folder named exactly <id>. Searched under _daily/, _archive/, _review/ and --also.
Covers, sheets, reports, captions and plans stay. assets/ is never searched.
"""
import argparse
import datetime as dt
import json
import os
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
TABLE = ROOT / "data" / "posts.jsonl"
CLAIMS = ROOT / "data" / "reel-days"
ROOTS = ("_daily", "_archive", "_review")
VIDEO = {".mp4", ".mov", ".m4v"}
REQUIRED = ("instagram", "facebook", "tiktok", "youtube")
DONE = {"posted", "published", "skipped"}
KEEP_HOURS = 24
TZ = ZoneInfo("America/Denver")


def load():
    if not TABLE.is_file():
        return []
    return [json.loads(l) for l in TABLE.read_text(encoding="utf-8").splitlines() if l.strip()]


def save(rows):
    TABLE.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")


def why_keep(row, now):
    """None if the reel's videos may go, else the reason to keep them."""
    if row.get("status") != "posted":
        return f"status {row.get('status')}"
    if not row.get("posted_at"):
        return "no posted_at: run posts.py set <id> --posted-at <time with offset>"
    try:
        posted = dt.datetime.fromisoformat(row["posted_at"])
    except ValueError:
        return f"posted_at unreadable: {row['posted_at']}"
    if posted.tzinfo is None:
        return "posted_at has no UTC offset"
    age = now - posted
    if age < dt.timedelta(hours=KEEP_HOURS):
        return f"posted {age.total_seconds() / 3600:.1f} h ago"
    results = row.get("platforms", {})
    open_ = [f"{p} {results.get(p, 'not recorded')}" for p in REQUIRED if results.get(p) not in DONE]
    if open_:
        return ", ".join(open_)
    claim = CLAIMS / f"{row.get('date')}.json"
    if claim.is_file():
        try:
            c = json.loads(claim.read_text(encoding="utf-8"))
        except ValueError:
            return f"claim {claim.name} unreadable"
        if c.get("id") == row["id"]:
            bad = [f"{p} {v.get('status')}" for p, v in c.get("platforms", {}).items() if v.get("status") not in DONE]
            if bad:
                return f"claim {claim.name}: " + ", ".join(bad)
    return None


def find_videos(rid, dirs):
    out = []
    for base in dirs:
        if not base.is_dir():
            continue
        for d, subdirs, files in os.walk(base, followlinks=False):
            dp = Path(d)
            if dp.name == "assets" and dp.parent == ROOT:
                subdirs[:] = []
                continue
            inside = rid in dp.relative_to(base).parts
            for f in files:
                p = dp / f
                if p.suffix.lower() not in VIDEO or p.is_symlink():
                    continue
                if inside or p.stem == rid:
                    out.append(p)
    return sorted(set(out))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--apply", action="store_true", help="delete; without it nothing changes")
    ap.add_argument("--also", action="append", default=[], type=Path, help="another folder to search")
    a = ap.parse_args()
    now = dt.datetime.now(TZ)
    dirs = [ROOT / r for r in ROOTS] + [p.expanduser().resolve() for p in a.also]
    rows = load()
    changed = False
    total = 0
    for row in rows:
        rid = row.get("id", "")
        if not rid or row.get("videos_deleted_at"):
            continue
        files = find_videos(rid, dirs)
        if not files:
            continue
        reason = why_keep(row, now)
        if reason:
            print(f"keep   {rid}: {reason} ({len(files)} file{'s' * (len(files) != 1)})")
            continue
        size = sum(f.stat().st_size for f in files)
        total += size
        print(f"{'delete' if a.apply else 'would delete'} {rid}: {len(files)} file{'s' * (len(files) != 1)}, {size / 1e6:.1f} MB")
        for f in files:
            print(f"    {f}")
            if a.apply:
                f.unlink()
        if a.apply:
            row["videos_deleted_at"] = now.isoformat(timespec="minutes")
            changed = True
    if changed:
        save(rows)
    print(f"{'Freed' if a.apply else 'Would free'} {total / 1e6:.1f} MB." + ("" if a.apply else " Dry run: add --apply to delete."))


if __name__ == "__main__":
    sys.exit(main())
