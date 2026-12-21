# Nightly build (8:13 PM)

**Geck Inspect update, December 20, 2026.** Follow [the daily reel workflow](../plan/daily-reels.md) first. Codex owns one 9:07 AM Mountain posting run, with Claude on creative review. Do not activate a second publisher or the older two-reel schedule below for this brand. Instrumental animated reels use the reviewed motion renderer. The placeholder audio draft is still blocked. The existing December 23 Instagram pilot occupies its day.

Paste everything below the line as the job's prompt.

---

STOP for Geck Inspect. The daily job in plan/daily-reels.md owns this account. Exit without building, scheduling or publishing for it.

Nightly reel build for TOMORROW. Get the date from plain `date` in local time. Run `python3 scripts/new_day.py --date <tomorrow>`; tomorrow's files all go in `_daily/<tomorrow>/` (brief.md, queue.md, the finished videos and their contact sheets, `upload/` for copies under 9 MB, `plans/`, `reels/<id>/` for working folders).

Read first: `CLAUDE.md`, `plan/content-plan.md` (the source for subjects: lanes and counts per account, one ask per reel, and the subject log), today's `_daily/<today>/carryover.md` if there is one, `rules/cover-rules.md`, `rules/truth-rules.md`, `rules/production-rules.md`, `businesses/geck-inspect.md`, and the latest critique entry in `stats/`.

Counts: Geck Inspect: 2 a day, at 09:07 and 18:07.

Pick tomorrow's subjects from the content plan. Start from the follower. Skip any subject used twice in the last 7 days and any hook shape used in the last two reels. Write `brief.md` by copying the newest brief's general rules, changing the date and paths, then the new reel list (id, time, lane, subject, hook shape, ask, where the facts will be read). The brief must carry these rules:

- every reel is designed as a script-beside-visual table before it is built, and every plan opens with a `cover:` line;
- every reel ships `<id>-cover.png` built to the cover rules;
- no picture used twice, no words shown twice, on-screen numbers match the voice;
- short addresses only in the voice and on screen;
- a reel that names a place to find or buy something needs a source from people who do that there now;
- the folder layout from `CLAUDE.md`, word for word.

Spawn 1 build agent per business group, in parallel (one today: Geck Inspect). Give each: the brief, the two skills (`video-script`, then `reel-editor`), the quality rules, the brand's voice (while `brands/<account>.json` has a `voice_test` with turns left, the voice is whatever `python3 scripts/posts.py voice-next <account>` prints, never a pick by taste), "every claim about a named business or source is in facts.md", real numbers read tonight from the pages listed in the notes file, contact sheets and a facts file for every reel. Builders do not install, commit or post, and never read secrets. A reel whose number does not hold up is replaced in the same sitting.

When the builders finish, read every script, every visual table, every cover (full size and `build/cover-135.png`) and every contact sheet yourself, line against frame, and check each fact against its saved source in `facts.md`. Send back any reel where a picture does not match its line, a cover breaks the rules, or a claim outruns its source. Check every `<id>.report.json`: `ok_to_post` must be true. A reel with a placeholder voice is never queued.

Then write `queue.md`, one block per reel:

```
## 09:07 <id>
- file: <id>.mp4
- md5: <from report.json>
- cover: <id>-cover.png
- lane: <lane>
- ask: <ask>
- platforms: facebook, instagram, tiktok
- caption: <one line; the deep link; hashtags; ends with AI voiceover>
- link: <the deep page for the first comment>
- youtube_title: <100 characters or fewer>
- x_text: <280 characters or fewer, link included>
- status: built
```

Mark the one TikTok row for the day by listing `tiktok` only on that row. Copy each reel's `build/plan.md` to `_daily/<tomorrow>/plans/<id>.md`. Record each row in the posts table: `python3 scripts/posts.py add --report _daily/<tomorrow>/<id>.report.json --time <HH:MM> --date <tomorrow>`. Add each narrated reel as soon as it is built, so the next `voice-next` sees it. Append each reel to the subject log in `plan/content-plan.md`. Write site problems the builders found into `businesses/geck-inspect.md`.

Send the human one line: "tomorrow is built, N reels". If a reel was held, add its id and the bad value.
