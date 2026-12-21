# Faceless channel framework and what building a draft Short taught us

Scope: notes from 2026-12-14 to 2026-12-16. A Reddit post's faceless YouTube framework, what we kept from it, and production lessons from building a 60 second vertical Short ("Ball Python Gold Rush") in a cloud workspace.

Note on style: this repo bans dashes as punctuation.

## The framework (from a Reddit post the owner pasted)

- Claimed $41k a month, one person, no camera. **Unverified.** No proof was given; posts like it often sell a course.
- Its advice: pick a high RPM niche (finance, tech, business stories); give the AI a structure for hooks and pacing instead of asking for "a script"; one tool per job (script, voice, images, edit); win the first 5 seconds; batch production (scripts one day, voice and visuals the next, edit and schedule after); obsess over click-through on title and thumbnail.
- What we kept: batching, the hook focus, and curiosity loops in long scripts. What we doubt: the niche advice. High RPM niches are crowded with the same setup, and YouTube's "inauthentic content" policy (July 2025) removes money from mass-produced template videos. See `reports/Short video attention hooks.md` for the sources.
- Pet niches pay lower ad rates than finance. For a reptile channel, sponsors (feeder companies, enclosure makers) and our own product are the realistic income, not ads.

## Script prompt that worked for long-form mini-docs

> Write a 1,500-word YouTube mini-doc script about [subject]. Research the real numbers and timeline first and flag anything you can't verify. Open on the most surprising outcome, then rewind. Every 45 to 60 seconds, raise a question the next section answers. Write it for a voiceover, with short sentences and no corporate tone. End with a takeaway a solo builder could act on this week.

## Production lessons from the draft Short

1. **The owner rejected drawn animals.** Code-drawn snakes read as cheap. Real photos of the right species, cut out and placed large, were wanted. This matches our truth rule: nothing generated stands in for an animal.
2. **Photo layout that worked:** background removed, a white sticker border about 22 px, a soft drop shadow, filling the top half of a 1080 x 1920 frame with text below. Photos that cannot be cut out cleanly (cropped bodies) go in a rounded card with a white border instead. A small pill label under each photo names the morph, so the viewer is never told a picture is something it is not.
3. **Match the picture to the words.** The owner flagged a normal ball python shown while the voice talked about an albino. Each scene's photo must show the exact animal or morph the line is about.
4. **Species check every photo.** "Albino python" searches return mostly Burmese and carpet pythons. Check the stock site's label and the animal's look before use.
5. **Background removal:** `rembg` with the `u2net` model, downloaded from the rembg GitHub release, cut three photos in about 50 seconds on two CPU cores. Black holes inside coils can survive the cut.
6. **Count-up numbers:** centre the current string each frame, not the final width, or the number drifts.

## Image sources and the cloud workspace

- **Unsplash** worked through its connector: search, `download_asset` to record the download, then fetch from `images.unsplash.com`. Ball python photos used: banana "Venus" (Timothy Dykes), piebald and leucistic (Fidias Cervantes), normal (Mary Hinton). Unsplash has **no** albino ball python.
- **Wikimedia Commons** has one: `File:Albino_ball_python.png` by WingedWolfPsion, CC BY-SA 3.0 (needs a credit line and share-alike). `upload.wikimedia.org` answered 429 (too many requests) to the shared cloud workspace every time. Thumbnails live on `thumb.wikimedia.org`, and Firecrawl returns files on `storage.googleapis.com`; both must be on the allowed list for the workspace to fetch them.
- **Google Images is not a source.** Its results are mostly breeders' photos without permission.
- **Rule conflict to settle (OWNER):** `assets/geck-inspect/photos/credits.md` allows own photos or written permission only. Stock photos under Unsplash's license or CC BY-SA are neither. Decide whether licensed stock is allowed for non-gecko story content before any reel uses it.

## Voice

- No text-to-speech was reachable from the cloud workspace that session, and `api.x.ai` was not on the allowed list. This repo's `voice.py` uses xAI with `XAI_API_KEY` from `.env`, so voiceover runs on the machine that holds the key, not in a chat workspace.
