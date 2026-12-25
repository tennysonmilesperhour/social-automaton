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

Covers are in **My Drive / Geck Inspect reels**, uploaded December 24 (sizes checked against Drive). **The videos are not.** The Drive connector refuses any file over about 7 MB, and every master is 8 to 22 MB. Hold each reel until its `<id>.mp4` is in the folder and its md5 matches the row below and in `data/posts.jsonl`.

| Reel | Video bytes | Video md5 | Upload copy bytes | Upload copy md5 | Cover bytes | Cover md5 |
|---|---|---|---|---|---|---|
| gi-cn-frog-butt | 9,411,094 | 02234834d4704c2eb9995cce5ff0ea96 | same file | same | 1,519,585 | c1fceac479dc288939c58d08ae85a093 |
| gi-cn-pistachio | 8,134,145 | c36673373d40ad62073b9fde07086339 | same file | same | 2,020,013 | 0a37c3034917ac87d80c97c828536c00 |
| gi-cn-tiny-angry | 11,711,345 | 03426eab536dc0e57197acf62101d865 | 7,082,656 | 85adbe967ceec3a6f78265e7690e1dc5 | 1,492,759 | 221b4f15f69280bb0bcea0d54845a013 |
| gi-cn-meet-the-crestie | 22,419,420 | ff8fda13fcd5e2eb141fb226568a81dd | 8,097,563 | 7fef5b9d1295d5cda5c726a0d80590ce | 1,387,084 | 6e53d64a576a4a96233056ccd208ada6 |
| gi-cn-egg-to-gecko | 13,459,422 | 099b0ea5b52ac54b50db73b266d74e3f | 8,194,889 | e9f8d9b20a783d36f13da62f6ef62790 | 2,043,376 | 13cf00c13b2ad9ad6846b8716e9c7645 |
| gi-cn-dinner | 12,005,453 | 0dd686b57514b154af376b1d10205f2c | 8,279,509 | b295ebec598d6fd9f1edd67b0562cd2e | 2,065,639 | 99d81b8c7325882cd9f6529a665f7ab8 |
| gi-cn-diva | 10,384,325 | 6bcb097d6000b93ed0ab7410a9173445 | 8,024,909 | 1e29bad595a93f7af138471d9e98e984 | 1,897,361 | ccc23019dd3679e181d36631564ba1ad |
| gi-cn-hothead | 18,147,396 | fe9f7f48a6ffc999407d2111d7fb6276 | 7,906,606 | 2354ff64569a3ce515681543ba6b52ba | 2,172,816 | 4224dad2b12c38034fee3d882805a8e3 |
| gi-cn-escape | 12,582,457 | 32d2ff84a96cb5cb746472e81639c498 | 7,644,287 | 78174b0af7e023ec4362f00f86cde365 | 1,554,749 | 880c55a5a72bbf9a69bc31be23796460 |
| gi-cn-hatch-day | 9,442,286 | 402bd49e5d64605e69c127385c3be5b5 | 8,171,145 | 0473229b97a457de275e55ca882ea6ad | 1,244,568 | 4264219180929db74fc59c9ad5fdaca9 |

If the owner chooses smaller masters to fit the connector, they are new files: this table, `data/posts.jsonl` and the memory entry get the new md5s before anything is claimed.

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
