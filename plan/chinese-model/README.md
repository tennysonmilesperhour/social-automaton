# Chinese-model reels: 10 a week

**Owner directive, December 23, 2026.** Every week, find the ten best-performing Chinese-language crested gecko breeder posts on the platforms we post on (Instagram, Facebook, TikTok, YouTube) and make our next ten reels from their formats, in English, in our brand colors. Ten new posts a week.

**Shared memory (mandatory):** read [memory/README.md](../../memory/README.md) and run `python3 scripts/memory.py digest` on fresh main before starting. Record the week's batch and any blocker as new validated entries.

## What "model" means here

Copy the format. Do not copy the post.

- **Keep:** the hook shape, the event shown, the length, the shot framing, the caption style, the pacing, the personified voice.
- **Their footage may be used (owner, December 24):** credit the creator on screen, tag their profile in the caption, label "Not our gecko", and add our own English text and edit. Never a bare re-upload, and never their music if it is a licensed track: use our own sound bed or the clip's natural sound.
- Real geckos only (rule 2), never generated. Never stage an event and present it as real: no fake escape, no fake hatch, no fake bite.
- Every fact gets a named source in the reel's `facts.md` (rule 1). Health topics (egg binding, tail loss) show what happened and send no care advice.
- Brand: text and stickers in `#a8d8ff` with `#9ff0c8` for the punchline word, a 3 px `#090c11` outline. End card on `#090c11` with geckinspect.com. Colors from `brands/geck-inspect.json`.

## Mix

The ten keep the owner's 70/20/10 trial: about 7 animal-first, 2 breeder workflow, 1 app demo. The app appears only as real screens and only after the animal has earned the watch.

## Weekly steps

Runs as the Claude cloud task `trig_01JTrPHLYKoRsSa8GkD48eHN`, Fridays 1:43 PM Mountain, in one continuing session (owner, December 26). It checks repository and Drive access before building, and leaves its pull request as a draft for the owner to merge. The earlier task `trig_01SkErm7adcJeNoQ6rzWVSTB` is paused, not deleted. It needs the Firecrawl and Google Drive connectors.

1. **Research.** Never stop because a tool ran out (CLAUDE.md rule 11): if Firecrawl is out of credits, use WebSearch and WebFetch, Decodo, yt-dlp, the Supermetrics Instagram profile lookup, or direct page fetches. Search TikTok and YouTube for 睫角守宮 and 睫角守宫 (Traditional and Simplified), plus the accounts in `accounts.json`. Rank crested gecko posts by views. Read exact counts where a tool gives them; mark displayed counts as displayed. Instagram and Facebook: try Instagram hashtag search for the same tags; if no tool can read counts, say so in the batch file. Never log in or use the owner's accounts to research.
2. **Pick ten.** Crested geckos only, short form (under 90 seconds) first. Skip any source already used in the last four weeks (`sources.jsonl`). If an event can't be filmed for real this week, keep the source in the table and swap in the next-ranked one.
3. **Write the batch file** `plan/chinese-model/<Mountain date>.md`: the ranked table (link, platform, views, length, date) and one brief per reel (what the source does, our hook, shot list, on-screen text, caption, lane, facts to source).
4. **Find footage** for each brief, in this order: the source post itself (credited and tagged, per `rules/truth-rules.md`), other public posts showing the same event (same terms), then the owner's clips. Log each use in `credits.md`. Download with yt-dlp. Instagram and TikTok downloads work from a cloud session; YouTube asks cloud sessions to sign in, so for a YouTube source find the same clip on the creator's Instagram, TikTok or Douyin, or hand the link to Codex to download on the Mac. Never work around a sign-in wall.
5. **Build** every reel that has footage, with the `video-script` and `reel-editor` skills. Upload each reviewed reel to My Drive / Geck Inspect reels by the Drive rules in `CLAUDE.md`, with md5 and bytes in its read-me. Add a `data/posts.jsonl` row with `lane: "cn-model"`. Reels with no usable footage stay as briefs and go on the owner's shot list.
6. **Hand off.** One memory entry for the batch: sources, which reels are built, which wait on footage. Codex posts; Claude never publishes.

## Measuring

`lane: "cn-model"` lets the weekly review compare these against our other lanes on 3-second views, average watch time, shares and saves, at matched age. This is an experiment, not a rule: keep, reshape or drop after four weeks of data.
