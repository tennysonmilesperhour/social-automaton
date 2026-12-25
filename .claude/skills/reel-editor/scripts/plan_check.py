#!/usr/bin/env python3
"""Check a reel's plan before anything is rendered.

  python plan_check.py --reel path/to/reel

Reads script.txt, visual.txt, shots.json and facts.md. Writes build/plan.md (the
script beside the visual, one row per spoken line). Exits 1 if any ERROR is found.

What a machine can check is checked here. What it cannot (does the picture match the
line, does a camera move land on its subject) is still yours to read, row by row.
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reel import Reel, shot_texts, numbers, plain  # noqa: E402

URLISH = re.compile(r"\b[a-z0-9-]+\.(?:com|org|net|app|io|co)(/[^\s,;!?\"']*)?", re.I)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--reel", required=True)
    a = ap.parse_args()
    r = Reel(a.reel)
    errors, warns = [], []
    E, Wn = errors.append, warns.append
    n = len(r.script)

    # 1. the table lines up
    if not n:
        E("script.txt is missing or empty")
    if not r.cover_line:
        E("visual.txt must open with a `cover:` line")
    if len(r.visual) != n:
        E(f"visual.txt has {len(r.visual)} lines after the cover line but script.txt has {n}; one visual line per spoken line")
    covered = [i for s in r.shots for i in r.lines_of(s)]
    if covered != list(range(1, n + 1)):
        E(f"shots.json must cover spoken lines 1..{n} once each and in order; it covers {covered}")

    # 2. cover
    cover = r.cfg.get("cover") or {}
    cw = plain(cover.get("words", "")).split()
    if not 2 <= len(cw) <= 5:
        E(f"cover words must be 2 to 5 big words; got {len(cw)}: {cover.get('words', '')!r}")
    if not cover.get("bg"):
        Wn("cover has no picture (bg). The rule is the most extreme true thing, real and filling the frame.")
    if r.shots and r.shots[0].get("type") != "cover":
        Wn("shot 1 is not the cover; compose will still hold the cover for the first half second")

    facts_path = r.dir / "facts.md"
    facts = facts_path.read_text(encoding="utf-8") if facts_path.is_file() else ""
    if not facts:
        E("facts.md is missing: every number needs its source and when it was read")
    fact_nums = set(numbers(facts))

    # 3. per shot
    seen_assets, seen_text = {}, {}
    for k, s in enumerate(r.shots, 1):
        t = s.get("type")
        where = f"shot {k} (lines {r.lines_of(s)})"
        spoken = r.spoken(s)
        if t == "card":
            d = s.get("data", {})
            asset = ("photo", d.get("src")) if s.get("template") == "photo" else ("card", s.get("template"), json.dumps(d, sort_keys=True))
            if s.get("template") == "photo":
                if not d.get("src") or not (r.dir / d["src"]).is_file():
                    E(f"{where}: photo not found: {d.get('src')}")
                if not d.get("focus"):
                    E(f"{where}: a photo needs `focus` [x%, y%]: the point the camera move lands on")
                if not d.get("credit") and not s.get("own_photo"):
                    E(f"{where}: photo needs a `credit`, or `own_photo: true` if the business owns it")
        elif t == "clip":
            src = s.get("src")
            if not src or not (r.dir / src).is_file():
                E(f"{where}: clip not found: {src}")
            asset = ("clip", src, round(float(s.get("start", 0)), 1))
            if not s.get("credit") and not s.get("own_footage"):
                Wn(f"{where}: clip has no `credit`. Someone else's footage needs \"Video: @handle\" (and \"Not our gecko\" when it isn't ours); "
                   "set `own_footage: true` for the owner's clips and our own screen recordings")
            elif s.get("credit") and "@" not in s["credit"]:
                E(f"{where}: credit {s['credit']!r} must name the creator's handle, e.g. \"Video: @handle · Not our gecko\"")
            for box in s.get("blur") or []:
                if len(box) != 4 or not all(0 <= v <= 1 for v in box) or box[0] + box[2] > 1 or box[1] + box[3] > 1:
                    E(f"{where}: blur box {box!r} must be [x, y, w, h] as fractions inside the frame")
        elif t == "cover":
            asset = ("cover",)
        else:
            E(f"{where}: unknown type {t!r}")
            continue
        if asset in seen_assets:
            E(f"{where}: same picture as shot {seen_assets[asset]}; no picture is used twice in one reel")
        seen_assets[asset] = k

        on_screen = shot_texts(s)
        for txt in on_screen:
            p = plain(txt)
            if len(p.split()) >= 4:
                if p in seen_text and seen_text[p] != k:
                    E(f"{where}: the words {txt!r} were already shown in shot {seen_text[p]}")
                seen_text[p] = k
        if s.get("captions", True) and t != "cover":
            sp = set(plain(spoken).split())
            for txt in on_screen:
                w = plain(txt).split()
                if len(w) >= 4 and sum(x in sp for x in w) / len(w) >= 0.8:
                    E(f"{where}: the card repeats the spoken line ({txt!r}) while captions also show it. "
                      "Change the card or set \"captions\": false on this shot.")
        # numbers on screen must be the numbers in the voice, and must be in facts.md
        voiced = set(numbers(spoken))
        allowed = {str(x) for x in s.get("unvoiced_numbers", [])}
        for txt in on_screen:
            for num in numbers(txt):
                if num not in voiced and num not in allowed:
                    E(f"{where}: {num} is on screen ({txt!r}) but the voice does not say it. "
                      "Fix the mismatch, or list it in \"unvoiced_numbers\" if it is a true extra detail.")
                if facts and num not in fact_nums:
                    E(f"{where}: {num} on screen ({txt!r}) is not in facts.md")
        for txt in on_screen + [spoken]:
            for m in URLISH.finditer(txt):
                if m.group(1) and m.group(1).strip("/").count("/") >= 1:
                    E(f"{where}: {m.group(0)!r} is not a short address; one path segment at most in the voice and on screen")

    for i, line in enumerate(r.script, 1):
        for num in numbers(line):
            if facts and num not in fact_nums:
                E(f"line {i}: the number {num} is not in facts.md")

    # 4. the table, for reading
    r.build.mkdir(exist_ok=True)
    rows = ["| # | Voice | On screen |", "|---|---|---|", f"| cover | | {(r.cover_line or '').replace('|', '/')} |"]
    for i, line in enumerate(r.script, 1):
        vis = r.visual[i - 1] if i <= len(r.visual) else "MISSING"
        rows.append(f"| {i} | {line.replace('|', '/')} | {vis.replace('|', '/')} |")
    (r.build / "plan.md").write_text(f"# {r.id}\n\n" + "\n".join(rows) + "\n", encoding="utf-8")

    for w in warns:
        print("WARN  " + w)
    for e in errors:
        print("ERROR " + e)
    print(f"{r.id}: {n} lines, {len(r.shots)} shots, {len(errors)} errors, {len(warns)} warnings. Table: {r.build / 'plan.md'}")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
