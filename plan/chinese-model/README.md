# Chinese-model reels: 10 a week

**Owner directive, December 23, 2026.** Every week, find the ten best-performing Chinese-language crested gecko breeder posts on the platforms we post on (Instagram, Facebook, TikTok, YouTube) and make our next ten reels from their formats, in English, in our brand colors. Ten new posts a week.

**Shared memory (mandatory):** read [memory/README.md](../../memory/README.md) and run `python3 scripts/memory.py digest` on fresh main before starting. Record the week's batch and any blocker as new validated entries.

## What "model" means here

Copy the format. Do not copy the post.

- **Keep:** the hook shape, the event shown, the length, the shot framing, the caption style, the pacing, the personified voice.
- **Never take:** their footage, their audio or music, their stickers or memes, their exact words translated line for line, their animals' names. We write our own lines that do the same job.
- Real geckos only (rule 2). Use the owner's when we have the shot. Otherwise a gecko that isn't ours is fine: label it "Not our gecko" on screen, credit it in the caption, and use a clip with a reuse license (Creative Commons, public domain, commercial stock) or the poster's written permission. Never stage an event and present it as real: no fake escape, no fake hatch, no fake bite.
- Every fact gets a named source in the reel's `facts.md` (rule 1). Health topics (egg binding, tail loss) show what happened and send no care advice.
- Brand: text and stickers in `#a8d8ff` with `#9ff0c8` for the punchline word, a 3 px `#090c11` outline. End card on `#090c11` with geckinspect.com. Colors from `brands/geck-inspect.json`.

## Mix

The ten keep the owner's 70/20/10 trial: about 7 animal-first, 2 breeder workflow, 1 app demo. The app appears only as real screens and only after the animal has earned the watch.

## Weekly steps

Runs as the Claude cloud task `trig_01SkErm7adcJeNoQ6rzWVSTB`, Fridays 1:43 PM Mountain, fresh session each time. It needs the Firecrawl and Google Drive connectors added on its page.

1. **Research.** Never stop because a tool ran out (CLAUDE.md rule 11): if Firecrawl is out of credits, use WebSearch and WebFetch, Decodo, yt-dlp, the Supermetrics Instagram profile lookup, or direct page fetches. Search TikTok and YouTube for 睫角守宮 and 睫角守宫 (Traditional and Simplified), plus the accounts in `accounts.json`. Rank crested gecko posts by views. Read exact counts where a tool gives them; mark displayed counts as displayed. Instagram and Facebook: try Instagram hashtag search for the same tags; if no tool can read counts, say so in the batch file. Never log in or use the owner's accounts to research.
2. **Pick ten.** Crested geckos only, short form (under 90 seconds) first. Skip any source already used in the last four weeks (`sources.jsonl`). If an event can't be filmed for real this week, keep the source in the table and swap in the next-ranked one.
3. **Write the batch file** `plan/chinese-model/<Mountain date>.md`: the ranked table (link, platform, views, length, date) and one brief per reel (what the source does, our hook, shot list, on-screen text, caption, lane, facts to source).
4. **Find footage** for each brief: the owner's first, then licensed clips of other geckos (Pexels, Pixabay, Wikimedia Commons, YouTube's Creative Commons filter, or a creator who gives written permission). Log each in `credits.md`. Some stock libraries, Coverr among them, mix AI clips in: use only clips marked as filmed. A generated gecko is never allowed.
5. **Build** every reel that has footage, with the `video-script` and `reel-editor` skills. Upload each reviewed reel to My Drive / Geck Inspect reels by the Drive rules in `CLAUDE.md`, with md5 and bytes in its read-me. Add a `data/posts.jsonl` row with `lane: "cn-model"`. Reels with no usable footage stay as briefs and go on the owner's shot list.
6. **Hand off.** One memory entry for the batch: sources, which reels are built, which wait on footage. Codex posts; Claude never publishes.

## Measuring

`lane: "cn-model"` lets the weekly review compare these against our other lanes on 3-second views, average watch time, shares and saves, at matched age. This is an experiment, not a rule: keep, reshape or drop after four weeks of data.
