#!/usr/bin/env python3
"""Fetch available English YouTube captions without downloading video media.

Input is a UTF-8 text file with one YouTube URL or video ID per line.
Requires yt-dlp on PATH. Writes VTT captions and a CSV status ledger.
Requests are spaced to reduce load. YouTube may still rate-limit or block access.
"""

from __future__ import annotations

import argparse
import csv
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path


def video_url(value: str) -> str:
    value = value.strip()
    if re.fullmatch(r"[A-Za-z0-9_-]{11}", value):
        return f"https://www.youtube.com/watch?v={value}"
    return value


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="one YouTube URL or video ID per line")
    parser.add_argument("--out", type=Path, default=Path("transcripts"), help="output directory")
    parser.add_argument("--delay", type=float, default=2.0, help="seconds between requests (default: 2)")
    parser.add_argument("--limit", type=int, default=0, help="process only the first N entries; 0 means all")
    args = parser.parse_args()

    executable = shutil.which("yt-dlp")
    if not executable:
        print("yt-dlp is not on PATH. Install it with: brew install yt-dlp", file=sys.stderr)
        return 2
    if not args.input.is_file():
        print(f"Input file does not exist: {args.input}", file=sys.stderr)
        return 2

    urls = []
    for line in args.input.read_text(encoding="utf-8").splitlines():
        item = line.strip()
        if item and not item.startswith("#"):
            urls.append(video_url(item))
    if args.limit > 0:
        urls = urls[: args.limit]

    args.out.mkdir(parents=True, exist_ok=True)
    ledger = args.out / "transcript-fetch-status.csv"
    write_header = not ledger.exists()

    with ledger.open("a", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        if write_header:
            writer.writerow(["url", "status", "caption_files", "return_code"])
        for index, url in enumerate(urls):
            before = set(args.out.glob("*.vtt"))
            command = [
                executable,
                "--ignore-errors",
                "--no-warnings",
                "--skip-download",
                "--write-subs",
                "--write-auto-subs",
                "--sub-langs",
                "en.*,en",
                "--sub-format",
                "vtt",
                "--output",
                str(args.out / "%(id)s.%(ext)s"),
                url,
            ]
            result = subprocess.run(command, check=False)
            after = set(args.out.glob("*.vtt"))
            found = sorted(str(path) for path in after - before)
            status = "captions_saved" if found else "no_caption_file"
            writer.writerow([url, status, ";".join(found), result.returncode])
            handle.flush()
            print(f"[{index + 1}/{len(urls)}] {status}: {url}")
            if index + 1 < len(urls):
                time.sleep(max(0.0, args.delay))

    print(f"Status ledger: {ledger}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
