# Production rules

How each reel is made. The skills enforce what a script can check. The rest is read by you.

## Plan before building

- Plan every reel as a two-column table: each spoken line on the left (`script.txt`), exactly what is on screen for that line on the right (`visual.txt`). One line each.
- `visual.txt` opens with a `cover:` line.
- In the check, look for:
  - a picture that does not match its line
  - the same picture twice in one reel
  - words shown twice
  - a number on screen that differs from the voice
  - camera moves that land on nothing

## The voice

- The writer reads every script line as it will be heard. Read `build/spoken.txt`.
- Never put a nationality word next to a place name. Rewrite any line where one slurred word changes the meaning.
- No transcription check is run on the audio. Pay attention to the script.
- One voice per brand where the brand has a persona. Each reel's report records the voice used.

## Numbers

- A wrong number stops the reel. Any failed sanity check on any number anywhere in the frame holds that reel, and the human is told the bad value.
- Never ship a reel that works around bad data.
- Build a replacement in the same sitting so the account never goes a day silent.

## Every reel leads back to the site

- The voice and the end card give a short top-level address: one path segment, checked while signed out.
- The caption carries the exact deep page.
- The Page's first comment carries the link with UTM tags.
- When a post takes off, add the link comment within the hour if it is missing.

## Sound and picture

- Sound on every reel. A silent reel reads as broken.
- Generated clips' own audio is always muted.
- Lead with what the viewer gets (money, a mistake avoided, a place to go, something to make). Never company stats.
- End on the biggest moment or the ask, not a fade.
- Camera moves and scrolls happen between spoken lines, never on one, so the line that turns the story lands on its subject.
- Keep each shot's subject above y 1200. Captions sit at y 1270 to 1570 and platform buttons cover the bottom fifth.
- POV skits are told from the viewer's eyes, with "POV:" on screen from frame one. Nobody faces the camera talking.

## What may be generated

- Never the product. Real photos, real footage, real screen recordings.
- Code-drawn illustrations (charts, diagrams, a 3D scene of a real place) are illustration and are allowed.
- AI image or video models are never used for the real objects. For Geck Inspect that means no generated geckos, ever.

## Audit before it ships

Read the script once as the business and once as a viewer. Does any line knock a real business, name a source, show internal data, or claim we did something a tool predicted? Fix it. Do not only flag it.

## Quality bar

For the main brand, "fine" is not enough. Fewer posts beat filler. When views are low, change the content, do not post less often.

## Process

- Read every line of every script and every contact sheet before it posts.
- Never post a day's reels all at once. Spread them morning, midday and evening.
- Give builder agents the folder layout word for word (it is in `CLAUDE.md`).
- Before telling the human a review folder is ready, open it and check it reads at a glance.
