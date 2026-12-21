#!/usr/bin/env python3
"""Score a short-video script. One spoken line per line of the file.

  python score.py --script script.txt [--facts facts.md] [--brand brands/<account>.json] [--pov] [--json]

Passes at 90 or more with no hard fails. Exit code 0 on a pass, 1 otherwise.
The score is a set of plain checks, not a judge of whether the idea is any good.
A script can pass and still be dull: the follower test in SKILL.md comes first.
"""
import argparse
import json
import re
import statistics
import sys
from pathlib import Path

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

DOMAIN = re.compile(r"\b[a-z0-9-]+\.(?:com|org|net|app|io|co)(?:/[^\s,;!?\"']*)?", re.I)
NUM = re.compile(r"\d[\d,]*(?:\.\d+)?")
AI_TELLS = ["delve", "unlock", "elevate", "dive in", "deep dive", "journey", "landscape", "testament", "tapestry", "game changer",
            "game-changer", "it's not just", "it is not just", "not only", "here's the thing", "the truth is", "let's face it",
            "in today's", "whether you're", "look no further", "say goodbye to", "level up", "seamless", "revolutionize", "—", " - "]
HYPE = ["amazing", "incredible", "insane", "best ever", "crazy", "unbelievable", "literally", "mind-blowing", "mind blowing", "epic", "awesome"]
FADES = ["thanks for watching", "that's it", "that is it", "so yeah", "hope this helps", "let me know", "see you next time", "stay tuned"]
GREETINGS = ["hey guys", "hi guys", "hello", "welcome", "what's up", "in this video", "today we", "today i", "hey everyone"]
HEALTH = ["cure", "cures", "heal", "heals", "treats", "weight loss", "lose weight", "detox", "boosts immunity", "anti-aging"]
CERTAIN = ["guaranteed", "guarantee", "always profit", "can't lose", "cannot lose", "risk free", "risk-free", "will sell for", "you will make"]
DEMONYMS = ["mexicans", "americans", "canadians", "texans", "californians", "germans", "italians", "africans", "indians", "chinese",
            "japanese", "koreans", "russians", "australians", "brazilians", "europeans", "asians"]
TURNS = ["but", "until", "except", "turns out", "instead", "yet", "actually", "then", "wrong"]
ASKS = {
    "follow": [r"\bfollow\b", r"\bsubscribe\b"],
    "comment": [r"\bcomment\b", r"\btell us\b", r"\bdrop a\b"],
    "site": [r"\bgo to\b", r"\bvisit\b", r"\blink in\b", DOMAIN.pattern],
    "app": [r"\bdownload\b", r"\bget the app\b", r"\bin the app\b"],
    "book": [r"\bget the book\b", r"\bbuy the book\b", r"\bgrab the book\b"],
    "account": [r"\bsign up\b", r"\bcreate (?:a |an |your )?(?:free )?account\b"],
}


def syllables(word):
    w = re.sub(r"[^a-z]", "", word.lower())
    if not w:
        return 1
    n = len(re.findall(r"[aeiouy]+", w))
    if w.endswith("e") and not w.endswith(("le", "ee")) and n > 1:
        n -= 1
    return max(n, 1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--script", required=True)
    ap.add_argument("--facts")
    ap.add_argument("--brand")
    ap.add_argument("--pov", action="store_true", help="a POV skit: first person is allowed, and it must say POV on screen")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    lines = [l.strip() for l in Path(a.script).read_text(encoding="utf-8-sig").splitlines() if l.strip() and not l.strip().startswith("#")]
    if not lines:
        print("script is empty")
        sys.exit(1)
    brand = json.loads(Path(a.brand).read_text(encoding="utf-8")) if a.brand else {}
    facts = Path(a.facts).read_text(encoding="utf-8") if a.facts else None
    text = " ".join(lines)
    low = text.lower()
    no_addr = [DOMAIN.sub(" ", l) for l in lines]
    words = [w for l in no_addr for w in re.findall(r"[A-Za-z0-9$%'][\w$%',.]*", l)]
    counts = [len(l.split()) for l in lines]
    est = sum(counts) / 2.8 + 0.25 * len(lines)

    hard, checks = [], []

    def fail(msg):
        hard.append(msg)

    def check(section, pts, got, name, note=""):
        checks.append({"section": section, "max": pts, "got": got, "name": name, "note": note})

    # ---------- hard fails ----------
    for w in brand.get("banned_words", []) + brand.get("competitors", []) + brand.get("data_sources", []):
        if re.search(r"\b" + re.escape(w.lower()) + r"\b", low):
            fail(f"banned word: {w!r} (listed in the brand file)")
    for bp in brand.get("banned_patterns", []):
        m = re.search(bp["pattern"], text, re.I)
        allowed = bp.get("unless_facts_contains")
        if m and allowed and facts is not None and allowed.lower() in facts.lower():
            continue
        if m:
            fail(f"{m.group(0)!r}: {bp['why']}")
    if facts is not None:
        fact_nums = {n.replace(",", "") for n in NUM.findall(facts)}
        for i, l in enumerate(no_addr, 1):
            for n in NUM.findall(l):
                if n.replace(",", "") not in fact_nums:
                    fail(f"line {i}: the number {n} is not in the facts sheet")
    if not a.pov:
        for i, l in enumerate(lines, 1):
            if re.search(r"\b(i|i'm|i've|my|me|mine)\b", l, re.I):
                fail(f"line {i}: first person. An AI voice never says or implies the product worked for it. (Use --pov only for a skit that shows POV on screen.)")
    for w in HEALTH:
        if re.search(r"\b" + re.escape(w) + r"\b", low):
            fail(f"health claim wording: {w!r}")
    for w in CERTAIN:
        if w in low:
            fail(f"promise about money or results: {w!r}")
    paid = [p.lower() for p in brand.get("paid_terms", [])]
    for i, l in enumerate(lines, 1):
        ll = l.lower()
        if "free" in ll and any(re.search(r"\b" + re.escape(p) + r"\b", ll) for p in paid):
            fail(f"line {i}: says free on the same line as a paid feature. Never call a paid feature free.")
        if re.search(r"\bcan't\b|\bcant\b", ll):
            fail(f"line {i}: \"can't\" can be heard as \"can\". Say \"cannot\" or turn the line around.")
        if re.search(r"\b\d[\d,.]*\s+(?:to|for)\b|\b(?:to|for)\s+\$?\d", ll):
            fail(f"line {i}: a number sits next to \"to\" or \"for\" and can be misheard. Say \"between 2 and 4\", \"from 2 up to 4\", or move the number.")
        ws = re.findall(r"[a-z']+", ll)
        for k, w in enumerate(ws):
            if w in DEMONYMS and k and ws[k - 1] in ("new", "north", "south", "west", "east"):
                fail(f"line {i}: a nationality word next to a place name ({ws[k - 1]} {w}) can be misheard. Say \"residents\".")
        for m in DOMAIN.finditer(l):
            path = m.group(0).split("/", 1)[1] if "/" in m.group(0) else ""
            if path.strip("/").count("/") >= 1:
                fail(f"line {i}: {m.group(0)!r} is too long to say. One path segment at most.")
    kinds = sorted(k for k, pats in ASKS.items() if any(re.search(p, low, re.I) for p in pats))
    if len(kinds) > 1:
        fail(f"more than one ask ({', '.join(kinds)}). One ask per reel.")
    if sum(counts) > 150 or est > 58:
        fail(f"too long: {sum(counts)} words, about {est:.0f} seconds")

    # ---------- hook: 25 ----------
    first = lines[0]
    fl = first.lower()
    fw = len(first.split())
    check("hook", 6, 6 if fw <= 10 else 3 if fw <= 13 else 0, "first line is short", f"{fw} words")
    check("hook", 5, 0 if any(g in fl for g in GREETINGS) else 5, "no greeting or intro")
    devices = [bool(NUM.search(first)), "?" in first, bool(re.search(r"\byou(r)?\b", fl)),
               bool(re.search(r"\b(never|stop|don't|do not|nobody|wrong|mistake|secret|guess|why|how|what)\b", fl))]
    check("hook", 8, 8 if any(devices) else 0, "hook has a pull: a number, a question, you, or a warning")
    lead = brand.get("name", "\0").lower() in fl or re.search(r"\b(we|our)\b", fl)
    check("hook", 6, 0 if lead else 6, "leads with the viewer, not the company")

    # ---------- retention: 20 ----------
    over = sum(c > 16 for c in counts)
    check("retention", 6, 6 if over == 0 else 3 if over == 1 else 0, "no line over 16 words", f"{over} over")
    avg = statistics.mean(counts)
    check("retention", 4, 4 if 5 <= avg <= 12 else 0, "lines average 5 to 12 words", f"{avg:.1f}")
    turn = any(re.search(r"\b" + t + r"\b", l.lower()) for l in lines[1:4] for t in TURNS)
    check("retention", 5, 5 if turn else 0, "a turn in lines 2 to 4 (but, until, except, instead, turns out)")
    sd = statistics.pstdev(counts) if len(counts) > 1 else 0
    check("retention", 3, 3 if sd >= 1.5 else 0, "line lengths vary", f"spread {sd:.1f}")
    check("retention", 2, 2 if 8 <= est <= 40 else 0, "8 to 40 seconds", f"about {est:.0f}s")

    # ---------- said aloud: 20 ----------
    sym = [c for l in no_addr for c in re.findall(r"[%&/#@+=()\[\];]", l)]
    check("aloud", 6, 0 if sym else 6, "no symbols the voice trips on (write percent, and, per)", " ".join(sorted(set(sym))))
    longw = [w for w in words if len(re.sub(r"[^A-Za-z]", "", w)) > 14]
    check("aloud", 3, 0 if longw else 3, "no word over 14 letters", ", ".join(longw[:3]))
    twist = False
    for l in no_addr:
        ini = [w[0].lower() for w in re.findall(r"[A-Za-z]+", l) if len(w) > 2]
        twist |= any(ini[k] == ini[k + 1] == ini[k + 2] and ini[k] not in "aeiou" for k in range(len(ini) - 2))
    check("aloud", 3, 0 if twist else 3, "no three words in a row starting with the same sound")
    syl = statistics.mean(syllables(w) for w in words) if words else 1
    check("aloud", 4, 4 if syl <= 1.6 else 2 if syl <= 1.75 else 0, "plain short words", f"{syl:.2f} syllables a word")
    dense = sum(len(NUM.findall(l)) > 2 for l in no_addr)
    check("aloud", 4, 0 if dense else 4, "no more than two numbers in a line", f"{dense} dense lines")

    # ---------- payoff: 15 ----------
    last = lines[-1].lower()
    has_ask = any(re.search(p, last, re.I) for pats in ASKS.values() for p in pats)
    check("payoff", 8, 8 if has_ask else 0, "the last line is the one ask")
    check("payoff", 4, 4 if DOMAIN.search(last) or re.search(r"\bfollow\b", last) else 0, "the ask is exact: a short address, or follow")
    check("payoff", 3, 0 if any(f in low for f in FADES) else 3, "no fade-out line")

    # ---------- specifics: 10 ----------
    check("specifics", 4, 4 if NUM.search(" ".join(no_addr)) else 0, "at least one real number")
    proper = [w for l in no_addr for w in l.split()[1:] if re.match(r"[A-Z][a-z]", w)]
    check("specifics", 3, 3 if proper else 0, "names a specific thing")
    hype = [h for h in HYPE if h in low]
    check("specifics", 3, 0 if hype else 3, "no hype words", ", ".join(hype))

    # ---------- plain writing: 10 ----------
    tells = [t.strip() for t in AI_TELLS if t in low]
    check("plain", 6, 0 if tells else 6, "none of the stock AI phrases or dashes", ", ".join(tells))
    ly = [w for w in words if re.fullmatch(r"[a-z]{4,}ly[.,!?]?", w.lower()) and w.lower().strip(".,!?") not in ("lilly", "only", "family", "early", "likely")]
    check("plain", 2, 2 if len(ly) <= 2 else 0, "two -ly words at most", ", ".join(ly))
    filler = [f for f in ("quietly", "simply", "truly", "really", "very", "just") if re.search(r"\b" + f + r"\b", low)]
    check("plain", 2, 0 if len(filler) > 1 else 2, "little filler (quietly, simply, truly, really, very, just)", ", ".join(filler))

    score = sum(c["got"] for c in checks)
    passed = score >= 90 and not hard
    result = {"score": score, "pass": passed, "hard_fails": hard, "words": sum(counts), "lines": len(lines),
              "seconds_estimate": round(est, 1), "ask": kinds, "checks": checks}
    if a.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        for sec in ("hook", "retention", "aloud", "payoff", "specifics", "plain"):
            cs = [c for c in checks if c["section"] == sec]
            print(f"{sec.upper():<10} {sum(c['got'] for c in cs):>2}/{sum(c['max'] for c in cs)}")
            for c in cs:
                if c["got"] < c["max"]:
                    print(f"   -{c['max'] - c['got']}  {c['name']}" + (f"  [{c['note']}]" if c["note"] else ""))
        for h in hard:
            print("HARD FAIL  " + h)
        print(f"\nSCORE {score}/100   {'PASS' if passed else 'REWRITE'}   {sum(counts)} words, about {est:.0f}s, ask: {', '.join(kinds) or 'none'}")
    sys.exit(0 if passed else 1)


if __name__ == "__main__":
    main()
