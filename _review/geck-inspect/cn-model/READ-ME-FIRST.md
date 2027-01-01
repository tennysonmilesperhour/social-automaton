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

## Batch 2: built December 25, rebuilt and in Drive December 26

The weekly cloud task on December 25 built and reviewed these six but had no Google Drive tools and no push access, so its files were lost. A Claude session rebuilt them on December 26 from that run's saved commit: same scripts, shot lists, captions, credits and voices, footage downloaded again from the credited posts, a new voice take, every sheet read again. **All six videos and covers are in My Drive / Geck Inspect reels, uploaded December 26.** Drive's byte counts match the files below. Check the md5 on the Mac before claiming.

| Reel | Voice | Seconds | Tag in caption | Video bytes | Video md5 | Cover bytes | Cover md5 |
|---|---|---|---|---|---|---|---|
| gi-cn-avocado | atlas | 16.67 | @mi_and_geckos (TikTok) | 6,312,312 | 84722bffd00e03f53e9752564691b319 | 1,769,576 | 410a3a34fdb63325bb2bcaaa134e8fd9 |
| gi-cn-one-cricket | atlas | 17.63 | @mi_and_geckos (TikTok) | 6,366,928 | 40e2157a311ec43548e07968e7771a88 | 1,215,553 | 1caf0a044635fdc847ac44ff1a89f30f |
| gi-cn-upside-down | eve | 17.93 | @mi_and_geckos (TikTok) | 6,258,315 | 4dc781af57889fa4636a9e168afbff96 | 1,752,650 | 065f312ba3a54b541b6848a2b94b07c4 |
| gi-cn-bark-nap | eve | 15.7 | @diodio0918 (TikTok) | 6,242,046 | 7fa32db1f9ab1f6dd3772e69f9b10cd7 | 1,834,762 | e3eea3f5fa312a1d94db886db1e92273 |
| gi-cn-little-lilly | atlas | 17.3 | @diodio0918 (TikTok) | 6,302,149 | f79ff7012c3e3796866811e4d87c44c5 | 1,399,334 | d0b7547b7567a371f3a70180ffcb527c |
| gi-cn-pick-one | atlas | 23.7 | @evollove_c, breeder @jack_gecko1994 (Instagram) | 6,206,582 | a06932833b736cd5c482b300f7ecefc7 | 1,848,194 | 84f4811bac9429316ba86a5a66b83fbb |

Each video is a two-pass H.264 re-encode of its reviewed master, as for batch 1, so the Drive connector takes it: SSIM 0.993 to 0.997 average and 0.987 lowest against the masters, -16.0 to -16.1 LUFS, frame 0 still the cover. Master md5s are in each `.report.json`. The md5s the December 25 session wrote describe files nobody holds; this table replaces them.

What changed from December 25:
- Cover stills: that session did not record which frames it used, except pick-one. These are frames at 3.7 s (avocado), 12.7 s (one-cricket), 11.8 s (upside-down), 19.9 s (bark-nap) and 46.1 s (little-lilly) of the source clips. The pick-one cover is the 69.0 s frame and came out byte for byte the same as December 25's.
- gi-cn-pick-one stills: frames at 24.0, 63.5, 80.0, 99.0 and 105.5 seconds of the source reel. The creator's subtitles are blurred through a soft-edged mask instead of a hard box. The 24.0 s still (line 2, "how it holds its tail") is cropped below the subtitle, so it shows the tail and hand and no blur.
- Facts re-read December 26: the ReptiFiles lines and the five TikTok captions and dates are unchanged. Views were not re-read.

Checked on December 26: every line read against its frames on the contact sheets; the cricket is eaten on "So it eats the one", no countdown in upside-down, the gecko faces the lens on "looks straight at the camera", every clip carries its "Video: @handle · Not our gecko" credit. Claude cannot hear audio.

Known limits, unchanged from December 25: on gi-cn-pick-one the credit under each still is small (the photo card prints it low and light), and no person's face is shown. On gi-cn-little-lilly and gi-cn-bark-nap the cover words sit over most of the gecko. The proposed dates (January 3 to 8, 9:07 AM) are not claims, and the open slot question in the ledger still stands.

Voice test: the six take slots 11 to 16 and match the alternation. gi-extinct-1994 (atlas, in `../narrated/`) is held out of the order until two eve reels fill slots 17 and 18, then released for slot 19.

## Batch 3: built January 1, in Drive

Nine new reels from the week of January 1 ([plan](../../../plan/chinese-model/2027-01-01.md)). The tenth, gi-cn-tail-sound, is a brief only: the first poster of its source is unknown. Nothing here is claimed or posted. Codex is the only publisher.

### Proposed slots (Mountain time)

| Date | Time | Reel | Voice | Seconds | Ask | Tag in caption |
|---|---|---|---|---|---|---|
| Sat Jan 9 | 9:07 AM | gi-cn-never-blinked | eve | 16.67 | follow | @yangeckoo (Instagram) |
| Sun Jan 10 | 9:07 AM | gi-cn-egg-tap | eve | 19.87 | follow | @yangeckoo (Facebook) |
| Tue Jan 12 | 9:07 AM | gi-cn-both-genes | eve | 19.53 | site:/calculator | @yangeckoo (Instagram) |
| Wed Jan 13 | 9:07 AM | gi-cn-trust-this-face | eve | 13.79 | follow | @diodio0918 (TikTok) |
| Thu Jan 14 | 9:07 AM | gi-cn-ember | eve | 19.53 | follow | @yangeckoo (Instagram) |
| Fri Jan 15 | 9:07 AM | gi-cn-monday-faces | eve | 15.07 | follow | @alice_ko_depp (Instagram) |
| Sat Jan 16 | 9:07 AM | gi-cn-sable-before-after | eve | 17.63 | follow | @yangeckoo (Instagram) |
| Sun Jan 17 | 9:07 AM | gi-cn-three-asks | eve | 15.39 | follow | @mi_and_geckos (TikTok) |
| Mon Jan 18 | 9:07 AM | gi-cn-all-white | eve | 17.3 | follow | @yangeckoo (Instagram) |

January 11 stays with gi-extinct-1994. If earlier slots slipped, move the whole run back in the same order. The dates are proposals.

### Files

All eighteen files are in **My Drive / Geck Inspect reels**, uploaded January 1, and Drive's byte counts match these. Check the md5 on the Mac before claiming. A mismatch is a different file: hold it.

| Reel | Video bytes | Video md5 | Cover bytes | Cover md5 |
|---|---|---|---|---|
| gi-cn-never-blinked | 6,415,110 | 9592728109764c8ed32ba6c6176390a5 | 1,102,077 | 32d5804afd3c4969d04170c92d4f6d68 |
| gi-cn-egg-tap | 6,427,239 | e2b8786227b59021f5db1a1b2ccdce0a | 1,485,935 | d16eaed0a3a8b9e2a33fb944a07858ac |
| gi-cn-both-genes | 4,259,921 | c463e352efed59d08b38f0dae5ec0774 | 1,185,089 | 897b406e892e7ae24668b1733ec69e44 |
| gi-cn-trust-this-face | 6,363,006 | f785c489c669123fe8162ab3f345891e | 2,021,748 | 7e417ca20037ce39878e21438c266a43 |
| gi-cn-ember | 6,304,684 | 9d137d12d9d7bd6cd9dc2fb2785d588c | 1,688,809 | 29f686972886631de8eb451f6d7a04fe |
| gi-cn-monday-faces | 6,249,274 | 9e65127c6b0e433dbdf512d6452966a0 | 1,406,898 | 7689e82a6db5dcb27410b6c222a12a28 |
| gi-cn-sable-before-after | 6,377,420 | 142a1dfafbd894ae58f2835f405ca4e9 | 1,514,557 | 4e310f64f1f63b0c489f3193b8f0b525 |
| gi-cn-three-asks | 6,387,114 | b820958ed4a00e4fc33072c1a49fbb4a | 1,629,849 | 6511876fd19d0a744f31b693ca6482b2 |
| gi-cn-all-white | 6,425,224 | 148b8c238d65044d11df4e102374370b | 1,543,911 | 69c38359138608772ac0ebb780c59a32 |

Eight are two-pass H.264 re-encodes of the reviewed masters so the Drive connector takes them: same length to 0.02 s, frame 0 still the cover, about -16 LUFS, SSIM 0.994 to 0.998 average and 0.990 lowest against the masters. gi-cn-both-genes is small enough to be the master itself. Master md5s are in each `.report.json`.

### What was checked

- Every line was read against its frames on the contact sheets. Every clip and cover carries "Video: @handle · Not our gecko".
- First-frame check, by Claude, muted: the first draft covers were dark and the words sat on the gecko's face. They were remade with the words low and the upper half bright (new `"scrim": "low"` cover option). On all nine the gecko now reads first. This is a self-review: Codex has not critiqued them.
- Scripts scored 91 to 96 and passed. The plan check gave 0 errors on all nine.
- gi-cn-both-genes: the calculator recording is the public page, signed out. It shows 50% for each gene. The 1 in 4 is half times half, worked out in `facts.md`.
- Claude cannot hear audio. Listen once before claiming.

### Known limits

- gi-cn-three-asks is the softest picture: the source clip is 576 px wide and dark, and was brightened.
- gi-cn-never-blinked slows the tongue shot to 2.5 times its length. gi-cn-sable-before-after slows the Before picture, which barely moves, to 1.8 times.
- gi-cn-sable-before-after: the creator's own "Before" label shows above our credit.
- gi-cn-egg-tap shows a breeder tapping an egg. The reel repeats the breeder's words that it isn't needed. If that feels like advice, hold it.
- Six of the nine use clips by @yangeckoo. Message that breeder before the first one posts.

Voice test: gi-cn-never-blinked and gi-cn-egg-tap take slots 17 and 18 (eve), then gi-extinct-1994 takes slot 19 (atlas) and gi-cn-both-genes takes slot 20 (eve). That completes the 20. The rest use eve, the brand default, and are outside the test.
