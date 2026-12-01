#!/usr/bin/env python3
"""Optional: one generated illustration clip from xAI Grok Imagine. Most reels use none.

  python imagine.py --prompt "slow push through a misty rainforest at night" --seconds 5 --out assets/forest.mp4

UNTESTED until an XAI_API_KEY is set: written from the xAI docs (POST /v1/videos/generations,
then poll GET /v1/videos/{request_id}). Costs money per second; the cheapest model is the default.

Rules that apply to every generated clip:
  - Never the real product. Geckos, the app, cards, places: real photos and real screens only.
  - No real people, brands, logos or copyrighted characters.
  - Its own audio is always dropped by compose.py.
  - A realistic generated person or scene means the platform's AI label goes on at upload.
"""
import argparse
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import load_env, die  # noqa: E402

API = "https://api.x.ai/v1/videos"


def call(url, key, body=None):
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None, method="POST" if body else "GET",
                                 headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read().decode("utf-8"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prompt", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--seconds", type=int, default=5)
    ap.add_argument("--model", default="grok-imagine-video-1.5-lite")
    ap.add_argument("--resolution", default="720p")
    a = ap.parse_args()
    load_env()
    key = os.environ.get("XAI_API_KEY", "").strip()
    if not key:
        die("XAI_API_KEY is not set")
    rid = call(API + "/generations", key, {"model": a.model, "prompt": a.prompt, "duration": a.seconds,
                                           "aspect_ratio": "9:16", "resolution": a.resolution})["request_id"]
    for _ in range(180):
        time.sleep(5)
        data = call(f"{API}/{rid}", key)
        if data.get("status") == "done":
            urllib.request.urlretrieve(data["video"]["url"], a.out)
            Path(a.out + ".prompt.txt").write_text(a.prompt + "\n", encoding="utf-8")
            print(f"{a.out}: {a.seconds}s from {a.model}. Prompt saved beside it.")
            return
        if data.get("status") == "failed":
            die("generation failed: " + json.dumps(data)[:400])
    die("timed out waiting for the clip")


if __name__ == "__main__":
    main()
