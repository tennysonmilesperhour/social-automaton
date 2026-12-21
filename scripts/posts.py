#!/usr/bin/env python3
"""The posts table: one row per reel, in data/posts.jsonl.

  python3 scripts/posts.py add --report _daily/<day>/<id>.report.json --date <day> --time 09:07
  python3 scripts/posts.py set <id> --status posted --link facebook=<url> --link instagram=<url>
  python3 scripts/posts.py set <id> --result tiktok=pending --result youtube=skipped
  python3 scripts/posts.py stat <id> --platform instagram --views 812 --follows 2 --clicks 5
  python3 scripts/posts.py list [--days 3]
  python3 scripts/posts.py summary [--days 14]      grouped by lane and by ask
  python3 scripts/posts.py export posts.csv
  python3 scripts/posts.py voice-next [geck-inspect]  which voice the next narrated reel uses while a voice test is open
  python3 scripts/posts.py voices [geck-inspect]      the voice test readout, pair by pair
"""
import argparse
import csv
import datetime as dt
import json
import statistics
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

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


INT_STATS = ("views", "views3s", "reach", "likes", "comments", "shares", "follows", "clicks", "visits")
SKIP_STATUS = {"held", "dropped", "failed", "skipped"}
RESULTS = {"posted", "pending", "failed", "skipped"}


def voice_test(account):
    f = ROOT / "brands" / f"{account}.json"
    if not f.is_file():
        sys.exit(f"no brand file {f}")
    return json.loads(f.read_text(encoding="utf-8")).get("voice_test")


def test_rows(rows, vt):
    """Narrated reels in the test, oldest first. Held or dropped reels do not take a turn."""
    sel = [r for r in rows if r.get("voice") in vt["voices"] and r.get("date", "") >= vt["started"]
           and r.get("status") not in SKIP_STATUS]
    return sorted(sel, key=lambda r: (r.get("date", ""), r.get("time", "")))


def turn(i, voices):
    """Pairs flip who goes first: A B, B A, A B ... so account growth does not favour one voice."""
    first = voices[(i // 2) % 2]
    return first if i % 2 == 0 else voices[1 - voices.index(first)]


def ratio(a, b):
    return a / b if a is not None and b else None


def pct(x):
    return "-" if x is None else f"{100 * x:5.1f}%"


def med(xs):
    xs = [x for x in xs if x is not None]
    return statistics.median(xs) if xs else None


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("add"); p.add_argument("--report", required=True); p.add_argument("--date", required=True); p.add_argument("--time", required=True)
    p.add_argument("--subject", default=""); p.add_argument("--hook", default="")
    p = sub.add_parser("set"); p.add_argument("id"); p.add_argument("--status"); p.add_argument("--link", action="append", default=[]); p.add_argument("--note")
    p.add_argument("--result", action="append", default=[], metavar="PLATFORM=RESULT", help="posted, pending, failed or skipped, one per platform")
    p.add_argument("--posted-at", help="time with UTC offset; set to now (Mountain) the first time --status posted is given")
    p = sub.add_parser("stat"); p.add_argument("id"); p.add_argument("--platform", required=True)
    for k in INT_STATS:
        p.add_argument("--" + k, type=int)
    p.add_argument("--avgwatch", type=float, help="average watch time in seconds")
    p.add_argument("--skiprate", type=float, help="skip rate in percent, as Instagram reports it")
    p = sub.add_parser("list"); p.add_argument("--days", type=int, default=0)
    p = sub.add_parser("summary"); p.add_argument("--days", type=int, default=14)
    p = sub.add_parser("export"); p.add_argument("path")
    p = sub.add_parser("voice-next"); p.add_argument("account", nargs="?", default="geck-inspect")
    p = sub.add_parser("voices"); p.add_argument("account", nargs="?", default="geck-inspect"); p.add_argument("--platform", default="instagram")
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
                if a.status == "posted" and not row.get("posted_at") and not a.posted_at:
                    row["posted_at"] = dt.datetime.now(ZoneInfo("America/Denver")).isoformat(timespec="minutes")
            if a.posted_at:
                t = dt.datetime.fromisoformat(a.posted_at)
                if t.tzinfo is None:
                    sys.exit("--posted-at needs a UTC offset, e.g. 2026-12-26T09:12-07:00")
                row["posted_at"] = t.isoformat(timespec="minutes")
            given = {}
            for r in a.result:
                k, v = r.split("=", 1)
                if v not in RESULTS:
                    sys.exit(f"--result {k}={v}: use one of {', '.join(sorted(RESULTS))}")
                given[k] = v
            for l in a.link:
                k, v = l.split("=", 1)
                row.setdefault("links", {})[k] = v
                given.setdefault(k, "posted")  # a live link means that platform is out
            if given:
                row.setdefault("platforms", {}).update(given)
            if a.note:
                row["note"] = a.note
        else:
            s = row.setdefault("stats", {}).setdefault(a.platform, {})
            for k in INT_STATS + ("avgwatch", "skiprate"):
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
    elif a.cmd == "voice-next":
        vt = voice_test(a.account)
        if not vt:
            sys.exit(f"no voice test open for {a.account}; use the brand's voice")
        n = len(test_rows(rows, vt))
        if n >= vt["posts"]:
            sys.exit(f"voice test done ({n} of {vt['posts']} posted or queued). Run: python3 scripts/posts.py voices {a.account}")
        print(turn(n, vt["voices"]))
    elif a.cmd == "voices":
        vt = voice_test(a.account)
        if not vt:
            sys.exit(f"no voice test for {a.account}")
        sel = [r for r in test_rows(rows, vt) if r.get("status") == "posted"]
        print(f"Voice test {' vs '.join(vt['voices'])}, {a.platform}: {len(sel)} of {vt['posts']} posted. Numbers as last read.")
        print(f"{'pair':<5}{'date':<12}{'voice':<8}{'lane':<18}{'watched':>8}{'skip':>8}{'sends/reach':>12}{'follows':>8}")
        wins = {v: 0 for v in vt["voices"]}
        per = {v: [] for v in vt["voices"]}
        for i in range(0, len(sel) - len(sel) % 2, 2):
            pair = sel[i:i + 2]
            scores = []
            for r in pair:
                st = r.get("stats", {}).get(a.platform, {})
                watched = ratio(st.get("avgwatch"), r.get("seconds"))
                if st.get("skiprate") is not None:
                    skip = st["skiprate"] / 100
                else:
                    skip = None if not st.get("views") or st.get("views3s") is None else 1 - st["views3s"] / st["views"]
                sends = ratio(st.get("shares"), st.get("reach"))
                per[r["voice"]].append((watched, skip, sends))
                scores.append(watched)
                print(f"{i // 2 + 1:<5}{r.get('date', ''):<12}{r['voice']:<8}{(r.get('lane') or '')[:17]:<18}{pct(watched):>8}{pct(skip):>8}"
                      f"{pct(sends):>12}{st.get('follows', 0):>8}")
            if None not in scores and scores[0] != scores[1]:
                wins[pair[scores.index(max(scores))]["voice"]] += 1
        print("\nPair wins on share of the reel watched: " + ", ".join(f"{v} {n}" for v, n in wins.items()))
        for v, xs in per.items():
            print(f"{v:<8} median watched {pct(med([x[0] for x in xs]))}, skip {pct(med([x[1] for x in xs]))}, "
                  f"sends/reach {pct(med([x[2] for x in xs]))}")
        print(f"\nBar to switch: {vt['bar']}")
        print("Every pattern here is a guess. Say how many pairs it rests on and what else could explain it.")


if __name__ == "__main__":
    main()
