# YouTube transcript retrieval without Firecrawl

Use the local yt-dlp workflow for public videos on YouTube. It asks YouTube for available caption tracks directly and does not download video files. It can request creator-provided English captions and YouTube-generated English captions.

## Setup and use

The Mac already has yt-dlp at /opt/homebrew/bin/yt-dlp. From the social-automaton repo:

1. Put one YouTube video URL or 11-character video ID per line in a text file, for example research_notes/greg-isenberg-transcript-queue.txt.
2. Run:

```bash
python3 scripts/fetch_transcripts.py research_notes/greg-isenberg-transcript-queue.txt --out research_notes/transcripts --delay 2
```

The script writes available VTT caption files and appends a CSV status ledger. It spaces requests by two seconds by default. Start with a small batch and confirm YouTube is returning captions before processing a large queue.

## Limits

This avoids Firecrawl's per-request credits. It is not an unlimited or guaranteed service. YouTube can change its endpoints, omit captions, throttle repeated requests, or block an IP. Keep the delay, resume later after temporary blocks, and do not present this as a quota-free guarantee. The script records missing captions separately from successful downloads.

The official YouTube Data API is not a public-transcript workaround. YouTube's captions.download requires OAuth permission to edit that video's captions, which an ordinary viewer does not have:
https://developers.google.com/youtube/data/reference/rest/v3/captions/download

## Verification status

yt-dlp is installed on the user's Mac, but a direct test from this hosted Codex workspace failed because this environment could not resolve www.youtube.com. Therefore the workflow is implemented but must be run in a network-enabled environment before calling it verified end to end.

## Sources

- yt-dlp project and subtitle options: https://github.com/yt-dlp/yt-dlp
- YouTube captions.download authorization requirement: https://developers.google.com/youtube/data/reference/rest/v3/captions/download
