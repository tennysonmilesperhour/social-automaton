# Daily animated reels for Geck Inspect

**Shared memory:** Before acting, read [memory/README.md](../memory/README.md) and run `python3 scripts/memory.py digest` on fresh main. At the end append newly verified aggregate evidence, owner decisions, critique, experiments or blockers to `memory/entries/`; validate and verify on main. Keep financial/contact/customer details out of the shared memory and Claude. Do not infer publication, delivery or live features from the ledger.

**One daily publisher.** Tennyson requested daily posts with Claude on December 20, 2026. The active Codex job starts at 9:07 AM America/Denver. It owns the combined Instagram and Facebook submission. This replaces the draft two-post plan for this account. Do not arm additional publishers from Claude, cron, the old posting prompt or the seller queue. December 23 is already covered by the scheduled expo post. Leave both pilot slots untouched.

## Owner request, December 21, 2026: add TikTok and YouTube

Tennyson asked in the Claude discussion for the daily run to also post to TikTok and YouTube Shorts. Codex owns how. Until these steps are part of Delivery below, keep posting to Meta only.

- Accounts: TikTok **@geckinspect** in TikTok Studio and YouTube **@Geckinspect** in YouTube Studio. The owner set both up on December 21. No agent has seen either signed in yet. Check the signed-in identity in each studio before every upload, and stop on any other account.
- Same reel, same day, after the Meta pair is verified. Upload the original file to each platform. Never upload a file downloaded from another platform: a visible watermark blocks Instagram recommendations, and copies count as unoriginal.
- TikTok: one post a day. Set the cover with the picker at upload. Add hashtags first, then type the sentence. Original music only.
- YouTube Shorts: a title of 100 characters or fewer, "not made for kids", and the altered-content question answered honestly. Custom thumbnails and pinned comments need the channel's phone verification, which the owner has not confirmed.
- Record each platform as its own result in the day's claim and in the posts table, using pending if uncertain. A Meta success does not mark TikTok or YouTube done. A failure on one platform never triggers a resubmit on another.
- X is not set up. Post nothing there.

## Owner request, December 21, 2026: atlas vs eve voice test

Tennyson wants to alternate the xAI voices atlas and eve over 20 narrated posts, then keep the one that holds viewers noticeably better if the voice explains it.

**Owner decision, December 21: narrated reels join the daily run.** Still one reel a day and one publisher. Narrated and instrumental reels take turns on open days, starting with the first open day after December 25. Claude prepares each narrated candidate with the real voice, checks every fact that day, reads every sheet and leaves it in `_review/geck-inspect/narrated/` with a read-me. Codex reviews it like any reel, claims the day and publishes. A candidate Codex holds goes back to Claude with the reason. The first candidate is `gi-lethal-pairing` (atlas).

- Each narrated reel uses the voice `python3 scripts/posts.py voice-next geck-inspect` prints. Add the row with `posts.py add` as soon as it is built so the next pick sees it.
- Only the voice differs between the two. Same speed, script style, music level, captions, and "AI voiceover" at the end of the caption. No placeholder voice ever posts.
- Building narrated reels on the Mac needs `XAI_API_KEY` in its own `.env`. Cloud sessions already have it through the network proxy. Video files stay out of Git, so a Mac rebuild is a new file: review it again before claiming.
- Narrated reels have burned-in captions. Turn off automatic captions at upload, as for instrumental reels.
- Record Instagram reach, 3-second views, shares and average watch time per reel (`posts.py stat --reach --views3s --shares --avgwatch`). `posts.py voices` gives the readout. The rule of thumb is in `brands/geck-inspect.json` and `rules/measuring.md`.

## Owner request, December 21, 2026: videos live on the Mac, deleted 24 hours after posting

Tennyson wants finished videos stored on the Mac and deleted once they have been posted for 24 hours. On December 22 he chose a Google Drive folder as the handoff: **My Drive / Geck Inspect reels**, synced to the Mac with Google Drive for desktop.

- Claude uploads each narrated candidate and its cover to the Drive folder as `<id>.mp4` and `<id>-cover.png`, byte for byte, and puts the md5 in the reel's read-me. Codex checks that md5 on the Mac before claiming. A different md5 means a different file: hold it.
- On the Mac, set the folder to mirror (not stream) in Google Drive for desktop so the files sit on disk. Codex's own masters stay in `_daily/` as now.
- Never put video in Git or Buffer's library beyond the upload itself. The Drive folder stays private: never share it or make a link.
- Record results per platform as the run goes: `posts.py set <id> --status posted --link instagram=<url> --link facebook=<url>`, then `--result tiktok=posted|pending|failed|skipped` and the same for youtube. Setting posted stamps `posted_at` in Mountain time; pass `--posted-at` with a UTC offset if the stamp would be wrong.
- After each run, `python3 scripts/prune_videos.py` (dry run), then `--apply`. It deletes a reel's video files only when the row is posted, `posted_at` is 24 hours old, and instagram, facebook, tiktok and youtube are each posted or skipped, with no claim in `data/reel-days/` saying otherwise. Anything pending, failed or unrecorded keeps every file. Add `--also <path of the synced Geck Inspect reels folder>` so the Drive copies go too, and `--also` the private Library copy if that holds the reviewed master. Deleting a synced file moves the Drive copy to Drive's trash, which empties after 30 days.
- Deleted means gone: a platform added later cannot get that reel. Record `skipped` only on purpose.
- Covers, sheets, reports and plans stay. Shared footage in `assets/` is never touched.
- Narrated candidates Claude builds in the cloud reach the Mac only through the Drive folder. If one is missing there, ask Claude to upload it, or rebuild on the Mac and review the new file again.

## Responsibilities

Claude confirmed there were no jobs on its side in the [social-automaton discussion](https://claude.ai/code/session_01PBDEiGHucTyZ2cNFgAswSF). Use that conversation to challenge each new hook, answer one question and keep the strongest version. Claude provides creative input only. Codex checks claims, produces and reviews the media, publishes once and records the result. No purchases, boosts, new social accounts, comments or direct messages. Geckos only.

The opening experiment pairs an adult crested gecko photo with a practical question. Claude proposed opening with an actual rack and a missing tub label. A real photo is available now, so use the photo and name example first. Compare early viewing to an actual screen opening when a permission-cleared recording exists. Do not depict a tub search or saved identification that the app cannot perform. Review the morph suggestion before saving. Measure first saves and later activity separately from reach.

## Creative direction (owner feedback, December 21)

For new briefs, use the [first-frame experiment](../research_notes/first-frame-reels.md). Give the viewer a visible clue before narration starts. Review the actual opening muted at phone size and record the payoff time. Keep authorized queues and existing reviewed masters intact.

Make content a gecko enthusiast would watch even without the app. Lead with a real animal, remarkable visible contrast, a genuine question about a morph, a verified lineage reveal, or a breeder's consequential workflow. Do not teach obvious generic UI actions (search by partial name, check a photo, navigate, tap a button) as standalone value. Teach something specific to geckos, show a genuine result, or entertain first. The app appears after the payoff as an optional next step. No manufactured rarity, inferred genetics, fake footage, borrowed creator clips, scripts or music. A one-time ID viewer is not necessarily a breeder prospect.

The owner pointed to the TikisGeckos collection countdown. Use its general curiosity/reveal format, never its assets or exact wording. Start with a 70/20/10 editorial mix across successive open slots: animal-first education/showcases, substantive breeder workflow stories, and direct app demos. Treat this as an initial test mix, not a measured optimum. Count early viewing, completion, saves/shares and attributable product actions independently. Increase the strongest lane only with sufficient evidence. Do not sacrifice qualified first records and repeat use for views alone.

New multi-photo format: `format: showcase`, `photo` is the first ID and `scene_photos` contains four distinct IDs in display order. All four must have manifest-matched hashes and credits, and cannot recur in another brief. Run Pillow on either macOS or Linux for this format. Keep the existing Swift single-photo renderer unchanged. For render on macOS install Pillow in the existing Python environment; the fallback uses the system Arial/Courier fonts when DejaVu is absent. Use real photographs only, no generated geckos or inferred lineage. Review every cut and the optional app bridge.

Retired by owner feedback: `gi-half-a-name` (Dec 24), including the earlier preview with "Check the photo". Never publish it, even if an old reviewed master exists. If any existing local Dec 24 file is that version, preserve it in a retired folder only after confirming no claims/receipts; do not overwrite. The replacement `gi-four-looks` is the sole new candidate. If there is a platform receipt or an ambiguous attempt, stop rather than replacing or duplicating the slot. Dec 23 stays reserved.

## Local setup

Run from the social-automaton root on macOS with Xcode Command Line Tools (Swift and AppKit), Python 3.10+ and FFmpeg with libx264 and AAC. If the Mac is unavailable, preparation can continue on Linux with Pillow, DejaVu Sans/Mono fonts (fonts-dejavu-core), Python 3.10+ and FFmpeg with libx264 and AAC. The same build, review, queue, hash and claim checks apply; Linux selects scripts/motion_portable.py, while macOS retains Swift. Retrieve current main and the hash-matched owner image. Keep the reviewed recovery video in private Library storage or the authorized working copy, never in Git. A fallback render is a different binary: do not replace a claimed or existing reviewed master, and verify the exact file and destination before any upload. Use ffmpeg on PATH or install a local binary on Apple Silicon. The current Mac already has the local binary.

```sh
npm install --ignore-scripts --no-audit --no-fund --prefix motion/tools @ffmpeg-installer/darwin-arm64@4.1.5
chmod +x motion/tools/node_modules/@ffmpeg-installer/darwin-arm64/ffmpeg
python3 scripts/test_motion.py
```

Keep the local motion directory, compiled files and rendered media out of Git. For each new cleared image beyond the numbered library, give the WebP a fresh numeric ID, add its SHA-256 to the catalog and document its source and permission in the credits. Check the content against past visuals even if a file has a different hash.

## Preparation

1. Use current private main. Check the last 14 days of briefs, data/reel-days, posts and Meta receipts. Pick a single useful action tied to the weekly review. Rotate visually compelling real gecko showcases, verified gecko-specific education, meaningful first records, lineage stories, and repeat-use workflows. Follow the creative direction above. Test a different opening or visual each time. No transactions involving animals, false certainty, internal metrics or medical claims.
2. Add one new, unique dated brief to plan/motion.json following the existing four-scene format. Give captions a real destination. Six fields per scene are the kicker, two headline lines, the short label and two supporting lines. Allow three seconds per scene. Each photo must be unique across the catalog, including all four images in a showcase. Fetch and verify each listed photo. Never recycle a finished video.
3. For a numbered source n, get public/demo/geckos/owner-photos/owner-photo-NN.webp at the source revision in that file from the private geck-inspect repo. Use GitHub fetch_file with base64 encoding and decode to motion/n.webp. The renderer verifies the image against the app manifest. Record the credit. The founder’s photographs are illustrative. Example names, parentage and weights are fictional. Never attribute them to a real animal. When the initial library runs out, extend it using cleared original photos or fresh real app captures. Never generate animals.
4. Build with `python3 scripts/motion.py build YYYY-MM-DD`. A build starts held. Read the caption, all four shots, the cover, audio and source notes. Check for clipped labels, private fields, fake app UI, missing sound or unverifiable claims. Use only reviewed frames. Original music with kinetic type is a complete format without voiceover. The old draft with placeholder audio remains prohibited.
5. Once reviewed, run `python3 scripts/motion.py review YYYY-MM-DD --reviewed`, then `python3 scripts/motion.py check YYYY-MM-DD`. The script checks the upload copy, cover, brief, caption and original video. Preserve the local day, media and logs. Keep videos out of Git. Save new briefs and credit lines to main without overwriting concurrent changes.

## Delivery

- Check the [Buffer queue](https://publish.buffer.com/schedule) on every run before reserving a slot. Any already scheduled/claimed/processing/ambiguous brand slot on **any** destination is occupied. December 22 is already occupied by existing Buffer Facebook, TikTok, and YouTube posts; preserve them and skip new publication. December 23 remains reserved. Check the receipts read-only; prepare the next open day. Do not treat Buffer connection as permission to turn on a second publisher.

- Read [Planner](https://business.facebook.com/latest/content_calendar?business_id=1178683587743095&asset_id=1475454022324582), Instagram scheduled content and both live feeds. Search under Grower of Gecks. Require the exact pair **Geck Inspect** and **@the.gecko.garden** in Post to. Never trust the default business. Stop on any competing post, scheduled content, ambiguous attempt or wrong identity. No catch-up bursts.
- Use the date in America/Denver. Run `python3 scripts/motion.py claim YYYY-MM-DD` only in the posting window after checking the destinations. Before uploading, reserve data/reel-days/YYYY-MM-DD.json with date, id, SHA-256 and status claimed on current main. Use a non-forced expected-head update and check the remote row. If anything conflicts, reread and stop if occupied. A local claim without a remote row requires reconciliation before release. No claiming on a future date.
- Use one Meta reel submission to both destinations. Check upload preview, exact caption and cover. Disable automatic speech captions for instrumental reels. Never enable boosts. Mark published only after verifying both public links. Record each platform separately, using pending if uncertain. Amend the same private claim with results, include permalinks and Mountain timestamp and update scripts/posts.py. Never resubmit a pending or partial delivery.
- On a blocked or reserved day still prepare the next free brief; when Mac access is blocked, use the Linux preparation fallback. Do not assume this grants signed-in publishing access. Share only verified links and unresolved issues with Tennyson. Review the first three seconds watched, saves and qualified product activity with the weekly review. Never infer account conversions from unlinked views.
