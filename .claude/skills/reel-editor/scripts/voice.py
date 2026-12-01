#!/usr/bin/env python3
"""Voice a script and write word timings.

  python voice.py --script script.txt --out build/ --voice eve [--pron pron.json] [--speed 1.0]
  python voice.py --script script.txt --out build/ --placeholder

Reads one spoken line per line of script.txt. Writes into --out:
  voice.mp3 (or voice.wav for the placeholder)
  voice.json   line and word timings, the exact text that was sent, voice id, placeholder flag
  spoken.txt   the text as the voice hears it. READ THIS before building.

Real voice: xAI text to speech (POST https://api.x.ai/v1/tts, with_timestamps).
XAI_API_KEY comes from the environment or the nearest .env above this script.
Placeholder: no key needed. A silent track with a soft tick on each word and estimated
timings, so the rest of the pipeline can be built and checked. Never post a placeholder.
"""
import argparse
import base64
import json
import math
import os
import re
import struct
import sys
import time
import urllib.error
import urllib.request
import wave
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import load_env, read_lines, read_json, write_json, die  # noqa: E402

API = "https://api.x.ai/v1/tts"


def norm(w):
    return re.sub(r"[^a-z0-9']+", "", w.lower())


def build_segments(line, pron):
    """Split a line into segments of (original words, spoken words).
    A pronunciation entry may replace one or several words with one or several."""
    words = line.split()
    keys = sorted(((k.lower().split(), v) for k, v in pron.items()), key=lambda kv: -len(kv[0]))
    segs, i = [], 0
    while i < len(words):
        hit = None
        for kw, val in keys:
            n = len(kw)
            if n and [norm(x) for x in words[i:i + n]] == [norm(x) for x in kw]:
                hit = (n, val)
                break
        if hit:
            n, val = hit
            tail = re.search(r"[^\w']+$", words[i + n - 1])  # keep trailing punctuation for pacing
            spoken = val.split()
            if tail:
                spoken[-1] += tail.group(0)
            segs.append((words[i:i + n], spoken))
            i += n
        else:
            segs.append(([words[i]], [words[i]]))
            i += 1
    return segs


def call_xai(text, voice, speed, key):
    body = {
        "text": text,
        "voice_id": voice,
        "language": "en",
        "speed": speed,
        "with_timestamps": True,
        "text_normalization": True,
        "output_format": {"codec": "mp3", "sample_rate": 44100, "bit_rate": 192000},
    }
    data = json.dumps(body).encode("utf-8")
    last = None
    for attempt in range(5):
        req = urllib.request.Request(API, data=data, method="POST", headers={
            "Authorization": "Bearer " + key, "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            last = f"HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:400]}"
            if e.code in (429, 500, 502, 503):
                time.sleep(2 ** attempt)
                continue
            break
        except urllib.error.URLError as e:
            last = str(e)
            time.sleep(2 ** attempt)
    die("xAI text to speech failed: " + str(last))


def spans_from_chars(spoken_words, chars, times):
    """Give each spoken word a (start, end) from per-character timings.
    Walks the non-space characters in order, as the xAI docs advise."""
    stream = [(c, t) for c, t in zip(chars, times) if not c.isspace()]
    need = sum(len(w) for w in spoken_words)
    if len(stream) != need:
        return None
    out, k = [], 0
    for w in spoken_words:
        part = stream[k:k + len(w)]
        k += len(w)
        out.append((part[0][1][0], part[-1][1][1]))
    return out


ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "x x twenty thirty forty fifty sixty seventy eighty ninety".split()


def say_number(n):
    if n < 20:
        return ONES[n]
    if n < 100:
        return TENS[n // 10] + ("" if n % 10 == 0 else " " + ONES[n % 10])
    if n < 1000:
        return ONES[n // 100] + " hundred" + ("" if n % 100 == 0 else " " + say_number(n % 100))
    if n < 1_000_000:
        return say_number(n // 1000) + " thousand" + ("" if n % 1000 == 0 else " " + say_number(n % 1000))
    return say_number(n // 1_000_000) + " million" + ("" if n % 1_000_000 == 0 else " " + say_number(n % 1_000_000))


def heard(word):
    """Rough spoken form of a written token, used to estimate length and to preview."""
    w = word
    m = re.fullmatch(r"\$([\d,]+)(?:\.(\d\d))?([^\w]*)", w)
    if m:
        s = say_number(int(m.group(1).replace(",", ""))) + " dollars"
        if m.group(2):
            s += " and " + say_number(int(m.group(2))) + " cents"
        return s + m.group(3)
    m = re.fullmatch(r"([\d,]+)(?:\.(\d+))?(%?)([^\w]*)", w)
    if m and m.group(1).replace(",", ""):
        s = say_number(int(m.group(1).replace(",", "")))
        if m.group(2):
            s += " point " + " ".join(ONES[int(d)] for d in m.group(2))
        if m.group(3):
            s += " percent"
        return s + m.group(4)
    return w


def estimate(spoken_words, speed):
    """Estimated (start, end) per spoken word at a natural reading pace."""
    t, out = 0.0, []
    for w in spoken_words:
        letters = len(re.sub(r"[^a-z]", "", heard(w).lower()))
        d = (0.09 + 0.05 * max(letters, 1)) / speed
        out.append((t, t + d))
        t += d
        if re.search(r"[.?!]['\")]*$", w):
            t += 0.28 / speed
        elif re.search(r"[,;:]$", w):
            t += 0.12 / speed
        else:
            t += 0.02
    return out, t


def write_ticks(path, starts, total, rate=44100):
    """Mono wav: silence with a short soft tick at each word start."""
    n = int(total * rate) + 1
    buf = [0.0] * n
    for s in starts:
        a = int(s * rate)
        for i in range(int(0.03 * rate)):
            if a + i < n:
                env = math.exp(-i / (0.006 * rate))
                buf[a + i] += 0.25 * env * math.sin(2 * math.pi * 880 * i / rate)
    with wave.open(str(path), "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(rate)
        f.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, v)) * 32767)) for v in buf))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--script", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--voice", default="eve")
    ap.add_argument("--speed", type=float, default=1.0)
    ap.add_argument("--pron", help="JSON map: written phrase -> how to say it")
    ap.add_argument("--placeholder", action="store_true")
    a = ap.parse_args()

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    lines = read_lines(a.script)
    if not lines:
        die("script is empty")
    pron = read_json(a.pron) if a.pron else {}

    per_line = [build_segments(l, pron) for l in lines]
    spoken_lines = [" ".join(w for _, sp in segs for w in sp) for segs in per_line]
    spoken_text = "\n".join(spoken_lines)
    spoken_words = [w for segs in per_line for _, sp in segs for w in sp]
    (out / "spoken.txt").write_text(
        "\n".join(" ".join(heard(w) for w in sl.split()) for sl in spoken_lines) + "\n", encoding="utf-8")

    load_env()
    key = os.environ.get("XAI_API_KEY", "").strip()
    placeholder = a.placeholder
    if not placeholder and not key:
        die("XAI_API_KEY is not set. Set it, or pass --placeholder to build a draft with estimated timings.")

    if placeholder:
        spans, total = estimate(spoken_words, a.speed)
        total += 0.25
        audio = out / "voice.wav"
        write_ticks(audio, [s for s, _ in spans], total)
        note = "PLACEHOLDER: estimated timings, tick track. Not for posting."
    else:
        payload = call_xai(spoken_text, a.voice, a.speed, key)
        audio = out / "voice.mp3"
        audio.write_bytes(base64.b64decode(payload["audio"]))
        total = float(payload["duration"])
        ts = payload.get("audio_timestamps") or {}
        spans = spans_from_chars(spoken_words, ts.get("graph_chars", []), ts.get("graph_times", []))
        note = "xAI text to speech"
        if spans is None:
            est, est_total = estimate(spoken_words, a.speed)
            k = total / est_total if est_total else 1.0
            spans = [(s * k, e * k) for s, e in est]
            note += " (WARNING: character timings did not line up; word timings are estimated)"
            sys.stderr.write("WARNING: timings from the API did not match the text; using estimates.\n")

    # Map spoken-word spans back onto the original script words.
    result, k = [], 0
    for i, (line, segs) in enumerate(zip(lines, per_line), 1):
        words = []
        for orig, sp in segs:
            s, e = spans[k][0], spans[k + len(sp) - 1][1]
            k += len(sp)
            weights = [max(len(norm(w)), 1) for w in orig]
            acc, tot = 0, sum(weights)
            for w, wt in zip(orig, weights):
                ws = s + (e - s) * acc / tot
                acc += wt
                words.append({"w": w, "start": round(ws, 3), "end": round(s + (e - s) * acc / tot, 3)})
        result.append({"i": i, "text": line, "spoken": spoken_lines[i - 1],
                       "start": words[0]["start"], "end": words[-1]["end"], "words": words})

    write_json(out / "voice.json", {
        "placeholder": placeholder, "voice": None if placeholder else a.voice, "speed": a.speed,
        "audio": audio.name, "duration": round(total, 3), "chars": len(spoken_text),
        "note": note, "lines": result})
    wps = len(spoken_words) / total if total else 0
    print(f"{audio.name}: {total:.1f}s, {len(lines)} lines, {len(spoken_words)} words, {wps:.2f} words/s. {note}")
    print(f"Read {out / 'spoken.txt'} line by line as it will be heard.")


if __name__ == "__main__":
    main()
