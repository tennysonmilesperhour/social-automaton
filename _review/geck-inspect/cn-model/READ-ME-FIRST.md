# Chinese-model batch 1: ten credited reels, scheduled

The owner asked for ten new reels a week modeled on the top Chinese-language crested gecko posts (December 23), allowed credited, tagged reposts of public social posts (December 24), and on December 24 said "Do them all and get them scheduled." Claude built and reviewed all ten here. Codex is still the only publisher and claims each slot in its own run. Nothing here is claimed or posted.

## Schedule (Mountain time)

| Date | Time | Reel | Voice | Seconds | Ask | Tag in caption |
|---|---|---|---|---|---|---|
| Sun Dec 27 | 9:07 AM | gi-cn-frog-butt | eve | 16.4 | follow | @smug_bugs |
| Mon Dec 28 | 9:07 AM | gi-cn-pistachio | eve | 14.4 | follow | @emzoticofficial |
| Mon Dec 28 | 6:07 PM | gi-cn-tiny-angry | atlas | 16.0 | follow | @emzoticofficial |
| Tue Dec 29 | 9:07 AM | gi-cn-meet-the-crestie | atlas | 28.8 | follow | @alice_ko_depp, @kuzon.the.crestie |
| Wed Dec 30 | 9:07 AM | gi-cn-egg-to-gecko | eve | 20.2 | follow | @emzoticofficial |
| Wed Dec 30 | 6:07 PM | gi-cn-dinner | eve | 16.0 | follow | @4daexotic, @the_urban_reptile |
| Thu Dec 31 | 9:07 AM | gi-cn-diva | atlas | 20.8 | follow | @kuzon.the.crestie |
| Fri Jan 1 | 9:07 AM | gi-cn-hothead | atlas | 16.7 | comment | @sergioasaldana13, @alice_ko_depp |
| Fri Jan 1 | 6:07 PM | gi-cn-escape | eve | 18.9 | follow | @emzoticofficial |
| Sat Jan 2 | 9:07 AM | gi-cn-hatch-day | eve | 17.6 | follow | @smug_bugs |

Ten in seven days needs three evening slots. They follow the owner's ten-a-week directive and the December 24 "get them scheduled". If Codex's routine can't run at 6:07 PM, move that reel to the next open 9:07 AM slot. A reel Codex already reviewed and claimed for a day keeps that day; the cn-model reel moves to the next free slot. Never two posts in one slot. gi-lethal-pairing stays on Dec 26.

Voices follow `posts.py voice-next` order after gi-lethal-pairing (eve, eve, atlas, atlas, eve, eve, atlas, atlas, eve, eve). If a reel moves, its voice stays: the voice test counts by reel, not by date.

## Files

All twenty files are in **My Drive / Geck Inspect reels**: covers uploaded December 24, videos December 25, and every size in Drive matches the local file. Check the md5 on the Mac before claiming. A mismatch is a different file: hold it.

The Drive connector refuses files over about 7 MB, so on December 25 the owner chose smaller videos. Each reviewed master was re-encoded once (two-pass H.264, 1080x1920, 30 fps, AAC 128k) to 6.2 to 6.4 MB and checked against its master: same length to 0.01 s, frame 0 still the cover, loudness unchanged at about -16 LUFS, and SSIM 0.985 to 0.995 on average with no frame below 0.959. The contact sheets for meet-the-crestie, the lowest bitrate, were read again by eye. These files are under 9 MB, so each is also its own upload copy.

| Reel | Video bytes | Video md5 | Cover bytes | Cover md5 |
|---|---|---|---|---|
| gi-cn-frog-butt | 6,219,583 | 9780d7bc9d5560b4d8861fcbc52f6b8d | 1,519,585 | c1fceac479dc288939c58d08ae85a093 |
| gi-cn-pistachio | 6,196,538 | 099b6a10ae74ece27c0279a71bfced23 | 2,020,013 | 0a37c3034917ac87d80c97c828536c00 |
| gi-cn-tiny-angry | 6,294,494 | aa9aa6b3fd086e821a5ff44a596f4371 | 1,492,759 | 221b4f15f69280bb0bcea0d54845a013 |
| gi-cn-meet-the-crestie | 6,320,573 | a99e8d0c48c5b25714ee427c8611202e | 1,387,084 | 6e53d64a576a4a96233056ccd208ada6 |
| gi-cn-egg-to-gecko | 6,365,149 | fea79fba15461f018be720640b28a597 | 2,043,376 | 13cf00c13b2ad9ad6846b8716e9c7645 |
| gi-cn-dinner | 6,211,577 | 4af913d2f63593790b41cf8fd441d2ff | 2,065,639 | 99d81b8c7325882cd9f6529a665f7ab8 |
| gi-cn-diva | 6,248,168 | aa660b726797d3437e1f73d72de4ea5f | 1,897,361 | ccc23019dd3679e181d36631564ba1ad |
| gi-cn-hothead | 6,301,459 | e49e6b709eeb2c9569141822f515dd68 | 2,172,816 | 4224dad2b12c38034fee3d882805a8e3 |
| gi-cn-escape | 6,293,682 | 1920723a52e13628233f3fdaa70084b0 | 1,554,749 | 880c55a5a72bbf9a69bc31be23796460 |
| gi-cn-hatch-day | 6,276,010 | e5e0bd64a86f20105c9ca60e9a1e069c | 1,244,568 | 4264219180929db74fc59c9ad5fdaca9 |

The earlier, larger masters (md5 in each `<id>.report.json` as `master_md5`) are not in Drive and must not be posted in place of these.

Videos, covers, sheets and the creators' source clips are kept out of Git (the repo is public). Each reel folder under `reels/` holds the script, visual plan, shots, facts, caption and pronunciations. Rebuilding needs the source clips (shortcodes in each `shots.json`, credits in `assets/geck-inspect/photos/credits.md`) and `XAI_API_KEY`; a rebuild has a new md5 and needs a new review.

## What was checked

- Every line read against its frames on the contact sheets after the last rebuild, for all ten. Fixes on the way: creator subtitles cropped or blurred where they collided with ours, the cover sticker on hatch-day cropped off, egg-to-gecko reordered so the hatchling appears on "hello", and shots re-timed where a frame showed an empty table, an empty enclosure or the wrong gecko.
- Every clip carries "Video: @handle · Not our gecko" at the top, cover included. Every caption names the creators, says "Not our gecko(s)" and ends with "AI voiceover".
- Real xAI voice on all ten, `ok_to_post` true, frame 0 is the cover, loudness about -16 LUFS. Claude can't hear audio: listen once before claiming.
- Facts (egg-to-hatch time, tails don't regrow, licking to eat, infertile eggs, the 1994 rediscovery, bites) read December 24 from ReptiFiles, Reptiles Magazine and the creators' own captions. Each reel's `facts.md` has the source and wording.

## For the publisher

- Captions are burned in. Turn off automatic captions at upload.
- Tag the creators named in the caption. `rules/truth-rules.md` recommends a short message to each creator before or when it posts; that is the owner's or Codex's call. If a creator asks, the reel comes down the same day.
- gi-cn-hothead asks for a comment ("hothead or pancake?"). Whether anyone replies follows the current publishing gate, which allows no comments today.
- No reel offers, prices or shows availability of any animal.
