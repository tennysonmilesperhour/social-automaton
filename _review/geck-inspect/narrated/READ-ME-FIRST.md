# Narrated reels: candidates for the daily run

The owner cleared narrated reels for the daily run on December 21, 2026. Claude builds and reviews them here. Codex reviews, claims a day and publishes them in its single 9:07 AM run. Nothing here is claimed or posted.

## gi-lethal-pairing (voice test reel 1 of 20, atlas)

- Watch `gi-lethal-pairing.mp4` (29 seconds) with sound, then the cover and the three sheets. Claude cannot hear audio: loudness is -16.2 LUFS, peak -1.4 dB, 2.84 words a second, measured from the file.
- Hook: "Never pair these two crested geckos." Lane: didn't know that. Ask: geckinspect.com/calculator.
- Every number was read again from the live calculator on 2026-12-21 and matches `gi-lethal-pairing/facts.md`. The screens were recorded signed out the same day.
- Voice: atlas, from `posts.py voice-next`. Real xAI voice, `ok_to_post` true, md5 in the report.
- Read in full: all 8 lines against their frames, the cover at full and grid size, the end card. No picture repeats, every on-screen number is one the voice says.
- Cover: "NEVER PAIR THESE TWO" over two real Lilly Whites from the owner's own collection (top: an iPhone photo on a cork branch; bottom: the owner's Instagram photo). Straight photos, names not shown, neither for sale. The cover does not say they were ever paired. Sources in `facts.md`.
- Current file md5 `10dc9226b5dd1c890deb7e9644a71a91` (rebuilt December 21 for the new cover).

Open points for the reviewer:
- Line 3 shows the calculator's public "guide price $300 to $900" on the Lilly White row. It is the site's own text, not an offer of an animal. Crop it if you want no price on screen.
- Captions are burned in. Turn off automatic captions at upload.

## gi-extinct-1994 (first story-card test; voice test reel, atlas)

- Watch `gi-extinct-1994.mp4` (22 seconds) with sound, then the cover and the two sheets. Claude cannot hear audio: loudness -16.1 LUFS, true peak -1.2 dBTP, 2.8 words a second, measured from the file.
- Hook: "Scientists thought crested geckos were extinct." Lane: didn't know that. Ask: follow.
- The story card is in `gi-extinct-1994/story.txt`: the species is the subject, the years are the clock (1866, 1993, 1994, today), and every line keeps one of the owner's own adults on screen.
- Facts: The Reptile Database read again on 2026-12-26 for every line; Wikipedia, Lily's Crested Geckos and the IUCN Red List on 2026-12-25. All in `gi-extinct-1994/facts.md`, with what was left out on purpose (the storm story, "128 years", "every pet crestie came from one island").
- Photos: five owner-authorized illustrative photos (12, 06, 13, 09, 18) from the app's owner-photos at revision 071eee4, SHA-256 checked. No name, morph or history is claimed for any of them. The caption says only "All five photos are our own."
- Voice: atlas, from `posts.py voice-next`. Real xAI voice, `ok_to_post` true.
- Read in full: every line against its frames, the strip, the cover at full and grid size, the end card. No picture repeats. Every on-screen year is spoken except "1994", which the voice gives as "one year later".
- A fresh agent cold-read the first build and would have swiped at line 2, when the gecko left the screen for a dark date card. That build was replaced. The changes and what is still open are at the bottom of `story.txt`. The rewrite was not cold-read again.

Open points for the reviewer:
- The 1994 shot is a pet among leaves in a vivarium, labeled only "1994: found alive". It does not claim to be the island. Swap it if you have real wild footage with a credit.
- Captions are burned in. Turn off automatic captions at upload.
- Held for the voice-test order only (Dec 26). With batch 2 in, the next two turns are eve and this reel is atlas. Once two eve narrated reels are in `data/posts.jsonl`, set this row back to `built`, dated after them: it takes slot 19, an atlas turn, and the 20 posts end at 10 and 10. Not claimed; Codex picks the day.

## Files

The video and cover are in Google Drive, **My Drive / Geck Inspect reels**: `gi-lethal-pairing.mp4` (3,626,773 bytes, md5 `10dc9226b5dd1c890deb7e9644a71a91`) and `gi-lethal-pairing-cover.png`, uploaded December 22. Check the md5 on the Mac before claiming. The upload copy is the same file.

`gi-extinct-1994.mp4` (6,588,506 bytes, md5 `64b9526b3a11aa4b91f8d1ab1d8d4ede`) and `gi-extinct-1994-cover.png` (2,327,027 bytes, md5 `6bd942084a949206a49f0123945e1075`), uploaded December 26; Drive's byte counts match. The video is a two-pass H.264 re-encode of the reviewed master (md5 `67a398ee38a8733ad8d231fa632e4386`) so the Drive connector takes it: SSIM 0.995 average and 0.992 lowest against the master, same loudness, frame 0 still the cover. It is its own upload copy. Nothing here is in Git. To rebuild on the Mac: put `XAI_API_KEY` in `.env`, then follow `.claude/skills/reel-editor/SKILL.md` with `gi-lethal-pairing/` as the reel and `--voice atlas`. A rebuild is a new file with a new md5: review it again.
