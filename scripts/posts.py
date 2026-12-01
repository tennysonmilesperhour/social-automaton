#!/usr/bin/env python3
"""The posts table: one row per reel, in data/posts.jsonl.

  python3 scripts/posts.py add --report _daily/<day>/<id>.report.json --date <day> --time 09:07
  python3 scripts/posts.py set <id> --status posted --link facebook=<url> --link instagram=<url>
  python3 scripts/posts.py stat <id> --platform instagram --views 812 --follows 2 --clicks 5
  python3 scripts/posts.py list [--days 3]
  python3 scripts/posts.py summary [--days 14]      grouped by lane and by ask
  python3 scripts/posts.py export posts.csv
"""
import argparse
import csv
import datetime as dt
import json
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TABLE = ROOT / "data" / "posts.jsonl"


def load():
    if not TABLE.is_file():
        return []
    return [json.loads(l) for l in TABLE.read_text(encoding="utf-8").splitlines() if l.strip()]


def save(rows):
    TABLE.parent.mkdir(exist_ok=True)
    TABLE.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")


def recent(rows, days):
    if not days:
        return rows
    cut = (dt.date.today() - dt.timedelta(days=days)).isoformat()
    return [r for r in rows if r.get("date", "") >= cut]


def views(r):
    return sum(s.get("views", 0) for s in r.get("stats", {}).values())


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("add"); p.add_argument("--report", required=True); p.add_argument("--date", required=True); p.add_argument("--time", required=True)
    p.add_argument("--subject", default=""); p.add_argument("--hook", default="")
    p = sub.add_parser("set"); p.add_argument("id"); p.add_argument("--status"); p.add_argument("--link", action="append", default=[]); p.add_argument("--note")
    p = sub.add_parser("stat"); p.add_argument("id"); p.add_argument("--platform", required=True)
    for k in ("views", "views3s", "likes", "comments", "shares", "follows", "clicks", "visits"):
        p.add_argument("--" + k, type=int)
    p = sub.add_parser("list"); p.add_argument("--days", type=int, default=0)
    p = sub.add_parser("summary"); p.add_argument("--days", type=int, default=14)
    p = sub.add_parser("export"); p.add_argument("path")
    a = ap.parse_args()
    rows = load()
    by_id = {r["id"]: r for r in rows}

    if a.cmd == "add":
        rep = json.loads(Path(a.report).read_text(encoding="utf-8"))
        row = by_id.get(rep["id"]) or {"id": rep["id"]}
        row.update({"date": a.date, "time": a.time, "account": rep.get("account"), "lane": rep.get("lane"), "ask": rep.get("ask"),
                    "subject": a.subject or row.get("subject", ""), "hook": a.hook or row.get("hook", ""), "voice": rep.get("voice"),
                    "seconds": rep.get("seconds"), "md5": rep.get("md5"), "status": row.get("status", "built"),
                    "links": row.get("links", {}), "stats": row.get("stats", {})})
        if rep["id"] not in by_id:
            rows.append(row)
        save(rows)
        print(f"added {rep['id']} ({row['status']})")
    elif a.cmd in ("set", "stat"):
        row = by_id.get(a.id)
        if not row:
            sys.exit(f"no row with id {a.id}")
        if a.cmd == "set":
            if a.status:
                row["status"] = a.status
            for l in a.link:
                k, v = l.split("=", 1)
                row.setdefault("links", {})[k] = v
            if a.note:
                row["note"] = a.note
        else:
            s = row.setdefault("stats", {}).setdefault(a.platform, {})
            for k in ("views", "views3s", "likes", "comments", "shares", "follows", "clicks", "visits"):
                if getattr(a, k) is not None:
                    s[k] = getattr(a, k)
            s["read"] = dt.date.today().isoformat()
        save(rows)
        print(f"updated {a.id}")
    elif a.cmd == "list":
        for r in recent(rows, a.days):
            print(f"{r.get('date')} {r.get('time')}  {r['id']:<44} {r.get('status'):<7} {r.get('lane') or '':<18} views {views(r):>6}  {' '.join(r.get('links', {}))}")
    elif a.cmd == "summary":
        sel = [r for r in recent(rows, a.days) if r.get("status") == "posted"]
        for key in ("lane", "ask"):
            print(f"\nBy {key} (last {a.days} days, {len(sel)} posted)")
            print(f"{key:<24} posts  median views  follows  visits+clicks")
            groups = {}
            for r in sel:
                groups.setdefault(r.get(key) or "?", []).append(r)
            for g, rs in sorted(groups.items()):
                st = [s for r in rs for s in r.get("stats", {}).values()]
                print(f"{g:<24} {len(rs):>5}  {statistics.median([views(r) for r in rs]):>12.0f}  {sum(s.get('follows', 0) for s in st):>7}  "
                      f"{sum(s.get('visits', 0) + s.get('clicks', 0) for s in st):>13}")
        print("\nEvery pattern here is a guess. Say how many posts it rests on.")
    elif a.cmd == "export":
        with open(a.path, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["id", "date", "time", "account", "lane", "ask", "subject", "hook", "voice", "seconds", "status", "views", "links"])
            for r in rows:
                w.writerow([r.get(k, "") for k in ("id", "date", "time", "account", "lane", "ask", "subject", "hook", "voice", "seconds", "status")]
                           + [views(r), json.dumps(r.get("links", {}))])
        print(f"wrote {a.path}")


if __name__ == "__main__":
    main()
