---
name: reel-editor
description: Build a finished faceless 9:16 reel from a script. AI voice with word timings, real screen recordings and photos, animated cards, one-word captions, a designed cover as frame 0, sound at -16 LUFS, and contact sheets for reading every line against its frames. Use after video-script has delivered a script, whenever a reel, short or TikTok needs to be built, rebuilt or checked.
---

# reel-editor

For Geck Inspect, run the [muted first-second check](../../../research_notes/first-frame-reels.md) on the actual rendered opening and cover. Record what a viewer can see, the time the answer becomes clear and whether the review was independent or self-review. Reframe if overlays hide the clue.

**Shared memory (mandatory for Geck Inspect):** Before starting, read [memory/README.md](../../../memory/README.md) and run `python3 scripts/memory.py digest` on fresh main. At the end, record any new owner decision, critique, experiment or blocker as a new validated entry in `memory/entries/` and verify it is on main, or say plainly why it could not sync.

Turns a reel folder into `<id>.mp4`, `<id>-cover.png` and contact sheets. No talking head: footage and cards replace it. Written for this project from the description of an adapted `famous-reel-editor`; it is our own code.

Read `references/known-traps.md` before every build. Add to it after every reel that taught something.

## What you need

- ffmpeg, Python 3 with Pillow, Node with Playwright (`require('playwright')` must work).
- `XAI_API_KEY` in the environment or in a `.env` at the project root. Without it, `voice.py --placeholder` builds a draft with estimated timings. A draft is stamped on every frame and must never post.
- A brand file at `brands/<account>.json` (name, short address, logo, colours, voice, pronunciations).

## The reel folder

```
<reel>/
  script.txt    one spoken line per line
  visual.txt    first line `cover: ...`, then exactly what is on screen for each spoken line, one line each
  shots.json    the same plan in a form the scripts can run
  facts.md      every number and claim, where it was read, and when
  pron.json     optional: written phrase -> how to say it (defaults live in the brand file)
  assets/       photos, recordings, music
  build/        made by the scripts
```

`script.txt` beside `visual.txt` is the two-column table. Write both before anything is rendered.

## The steps

Run from the project root. `K=.claude/skills/reel-editor/scripts`

1. **Record real screens** (signed out, public pages only):
   `node $K/record_site.js --steps <reel>/steps.json --out <reel>/assets/name.mp4`
   It prints when each step starts. Use those times as `start` in shots.json.
2. **Check the plan**: `python3 $K/plan_check.py --reel <reel>`
   Fix every ERROR. It writes `build/plan.md`, the table to read.
3. **Voice**: `python3 $K/voice.py --script <reel>/script.txt --out <reel>/build --voice <id> --pron <reel>/pron.json`
   Then read `build/spoken.txt` line by line as it will be heard. Rewrite any line where one slurred word flips the meaning.
4. **Compose**: `python3 $K/compose.py --reel <reel> --out <day folder>`
   Builds the cover, every shot, captions, sound, the upload copy, the report and the sheets.
5. **Read every sheet.** `<id>-sheet-N.jpg` puts three frames from each spoken line beside the words and the planned visual. `<id>-strip.jpg` shows two frames a second. Also open `<id>-cover.png` and `build/cover-135.png`. Look for:
   - a picture that does not match its line
   - the same picture twice
   - words shown twice
   - a number on screen that differs from the voice
   - a camera move or scroll that lands on nothing
   - captions sitting on top of the thing the line is about
   - anything cut off, overlapping, or outside the safe area
6. Fix and rerun compose until a full read finds nothing. A 12-frame glance is not a read.

You cannot hear the audio. `report.json` gives measured loudness and words per second; say that limit plainly when you report.

## shots.json

```json
{
  "id": "gi-20261202-0900-lethal-pairing",
  "account": "geck-inspect",
  "lane": "didnt-know-that",
  "ask": "site:/calculator",
  "voice": "eve",
  "music": null,
  "tail": 1.2,
  "cover": { "words": "NEVER PAIR *THESE TWO*", "bg": "assets/photo.jpg", "focus": [50, 35], "kicker": "optional", "blur": 0 },
  "shots": [
    { "lines": [1], "type": "cover" },
    { "lines": [2], "type": "clip", "src": "assets/calculator.mp4", "start": 0.4 },
    { "lines": [3], "type": "card", "template": "number", "data": { "label": "...", "value": "$300", "sub": "..." }, "cues": ["$300"] },
    { "lines": [4], "type": "card", "template": "photo", "data": { "src": "assets/gecko.jpg", "move": "push-in", "focus": [48, 40], "credit": "Photo: name" } },
    { "lines": [5], "type": "card", "template": "end", "captions": false, "data": { "ask": "...", "address": "site.com/page", "sub": "..." } }
  ]
}
```

- `lines`: the spoken lines this shot covers. All lines, once each, in order.
- Shot 1 is `{"type": "cover"}`: the cover held with a slow push while the hook is spoken, hook words whole, no captions.
- `type: clip`: a video file from `start` seconds, filling the frame, sound dropped. `"credit": "Video: @handle · Not our gecko"` prints the creator's handle near the top for the whole shot (required for anyone else's footage; `"own_footage": true` for the owner's clips and our screen recordings). `"crop": [x, y, w, h]` (fractions of the source frame) cuts away burned-in text or dead space before scaling. `"blur": [[x, y, w, h]]` (fractions of the finished frame) blurs burned-in subtitles that can't be cropped away without losing the subject. A cover over someone else's frame takes the same `credit` in `cover`. To keep the animal bright above low cover words, set `"scrim": "low", "top": 1060, "bottom": 1610, "size": 170` in `cover`. `"box": "bottom"` puts it in the lower part with an `"overlay": {"template": "panel", "data": {...}}` card on top (split layout; captions move to the seam).
- `type: card`: an animated card. Templates and their data:

| template | data |
|---|---|
| `hook`, `text` | `words` or `text`, `sub`, `kicker` |
| `number` | `label`, `value`, `sub`, `foot` |
| `rows` | `title`, `rows: [{label, value, note, tone: up/down}]`, `foot` |
| `versus` | `a: {title, sub}`, `b: {title, sub}`, `op`, `result: {title, sub, tone: good/bad}` |
| `bars` | `title`, `bars: [{label, pct, value, tone}]`, `foot` |
| `photo` | `src`, `move` (push-in, pull-out, pan-left/right/up/down), `focus` [x%, y%], `label`, `credit` |
| `end` | `ask`, `address`, `sub` |
| `panel` | `title`, `value`, `sub` (overlay for the split layout) |

- `*word*` in card text takes the accent colour.
- `cues`: when card parts come in. A number is seconds after the shot starts; a string is a spoken word to wait for (`"cues": ["$300"]` brings the value in as the voice says it).
- `captions: false` turns one-word captions off for a shot (end cards, or a card that already shows the line).
- `unvoiced_numbers`: on-screen numbers the voice does not say, each one true and in facts.md.
- A photo needs `credit`, or `"own_photo": true` on the shot if the business owns it.
- Footage from another account (any public social post) shows "Video: @handle" on screen while it plays and "Not our gecko" when the gecko isn't the owner's; the caption tags the profile; the use is logged in `credits.md` (`rules/truth-rules.md`).

## Hand off

Once the reel is reviewed and `ok_to_post` is true, put `<id>.mp4` and `<id>-cover.png` in the shared Drive folder (`CLAUDE.md`, "Shared video folder") with the Google Drive connector:

- `search_files` for `title = 'Geck Inspect reels' and mimeType = 'application/vnd.google-apps.folder' and parentId = 'root'`. Exactly one hit, or stop.
- `create_file` with that `parentId`, the file name as `title`, `contentMimeType` `video/mp4` or `image/png`, `disableConversionToGoogleType` true, and `base64Content` set to the file reference `sha256:<sha256sum>:<absolute path>`. Never type base64 out.
- Drive's `fileSize` must equal the local byte count. Write the md5 and byte count in the read-me.
- Never upload a reel with a placeholder voice. No Drive connector in this session: say so and stop there.

## Rules the scripts enforce

- Cover: 2 to 5 big words, inside y 285 to 1635, type that reads at 135 px wide. Frame 0 of the video is the cover.
- No picture twice, no sentence shown twice, no card repeating the spoken line under captions.
- Every on-screen number is one the voice says, and every number is in facts.md.
- Addresses in the voice and on screen have one path segment at most.
- Photos carry a credit and a focus point.
- Voice and music are normalised to -16 LUFS. Clip audio is always dropped.
- A placeholder voice stamps DRAFT on every frame and sets `ok_to_post: false` in the report.

## Rules that are yours

- The product is only ever shown as real photos, real footage and real screens. Never generate it.
- Camera moves and scrolls happen between spoken lines, and land on the subject of the next line.
- Keep the subject of a shot above y 1200: captions sit at y 1270 to 1570, and the platform's own buttons cover the bottom fifth.
- Lead with what the viewer gets. End on the biggest moment or the ask, never a fade.
- Sound on every reel. Music is only tracks the owner made or licensed, in `assets/<account>/music/`.

## Cost

About 1 cent of voice per reel. Generated clips (`imagine.py`, optional, untested until a key is set) are billed per second. Most reels use none.
