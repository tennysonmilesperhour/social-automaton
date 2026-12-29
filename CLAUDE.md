# Social automaton

**Geck Inspect creative review for Claude, Claude Duet and Codex.** Use the [one-second visual test](research_notes/first-frame-reels.md) on new briefs. Start with the strongest real gecko detail, review it muted and show the answer before the app. Record an independent critique in shared memory when available.

**Shared learning memory (required for every Geck Inspect task):** Read [memory/README.md](memory/README.md) and run `python3 scripts/memory.py digest` on fresh main before acting. Record consequential evidence, owner feedback, decisions, experiments and Claude replies/blocked handoffs as new validated entries on main. Never share financial, contact or customer data with Claude. Current source briefs, native receipts, the one-publisher gate and owner directives still govern.

**Shared publishing access, December 21, 2026:** [current access and staging plan](plan/publishing-access.md). Buffer's three channels were verified: Facebook Geck Inspect, TikTok and YouTube; Claude is connected in Buffer, ChatGPT's connector is not verified. Instagram remains native Meta. Existing Dec 22 and 23 slots are occupied. Both agents prepare and review; only Codex's current Meta routine may publish. No second publisher, comments, retries or catch-up posting. Connection does not authorize cutover. Archived instructions below do not override the current gate.

**Geck Inspect update, December 20, 2026.** Follow [the daily reel workflow](plan/daily-reels.md) first. Codex owns one 9:07 AM Mountain posting run, with Claude on creative review. Do not activate a second publisher or the older two-reel schedule below for this brand. Instrumental animated reels use the reviewed motion renderer. Narrated reels with the real xAI voice are cleared (owner, Dec 21) to alternate with instrumental reels: see the voice test section of the daily reel workflow. The existing December 23 Instagram pilot occupies its day.

**Ten a week, December 23, 2026.** Owner directive: ten new reels a week modeled on the top Chinese-language crested gecko breeder posts, in English and our colors. Method and briefs: [plan/chinese-model](plan/chinese-model/README.md). Their footage may be used with an on-screen credit and their profile tagged in the caption (owner, Dec 24); add our own English text and edit, never a bare re-upload. Real geckos only, labeled "Not our gecko" when not ours. Codex still publishes.

**Shared video folder, December 22, 2026.** Finished reels move between agents and machines through one private Google Drive folder: **My Drive / Geck Inspect reels**. This holds for every Claude session (Claude Code, cloud tasks, chats) and every ChatGPT or Codex session.
- Find it by name in My Drive. If you find none or more than one, stop and tell the owner. Never create another.
- It holds only reviewed `<id>.mp4` and `<id>-cover.png`, byte for byte. The md5 and byte count go in the reel's read-me or queue entry. Never share the folder or make a link to it.
- Before posting, check the md5 of the file in hand against that record. A mismatch is a different file: hold it.
- The Mac reaches it through Google Drive for desktop, set to mirror. Delete only through `scripts/prune_videos.py --also <synced folder>`, 24 hours after every platform is done.
- A session without Drive access says so and leaves the file where it is. It never emails, re-hosts or uploads the video anywhere else to get it across.

One agent makes and posts short vertical videos for our accounts, on a schedule, with no human approval step once the trial week is over. Right now there is one brand: **Geck Inspect** (geckinspect.com), posted from Instagram **@the.gecko.garden** and the **Geck Inspect** Facebook Page linked to it.

This file is the map. The rules live in `rules/`. Read the rule files named for a job before doing that job. For format research, AI use, viral-content hypotheses, and reach-versus-depth choices, also read [the outlier-led content and AI playbook](research_notes/outlier-content-ai-playbook.md) and the [Greg Isenberg full-channel screening](research_notes/greg-isenberg-full-channel-screen.md). The channel upload listing has been fully screened; transcript coverage is still incomplete; finish it with the fallbacks in `research_notes/transcript-retrieval.md` rather than waiting for credits. For how a reel tells a story (one subject, a feeling map, turns, facts that push the story), read [the storytelling playbook](research_notes/storytelling-playbook.md); the script skill's `references/story.md` is its working version. Treat these files as experiment guidance, not permission to change publishing gates or override the truth and production rules.

## Status (update this when it changes)

- Built and tested here: both skills, the folder layout, the rules, the plan, the five standing prompts, one draft reel.
- Voice test open: atlas vs eve over the next 20 narrated reels (`voice_test` in `brands/geck-inspect.json`). First candidate `gi-lethal-pairing` (atlas) is in `_review/geck-inspect/narrated/`, waiting on Codex's review.
- Stats reads armed as cloud scheduled tasks (`prompts/arm-schedule.md`): Instagram and site now, TikTok, YouTube and the Facebook Page once connected in Supermetrics.
- Videos go to the Drive folder Geck Inspect reels, synced to the Mac, and are deleted 24 hours after every platform is done (`scripts/prune_videos.py`, see the daily reel workflow).
- Original narrator workflow remains in draft. The linked Meta pair was verified in Business Suite. The seller pilots and motion series use separate ledgers.

## The daily loop

| When (local time) | Job | Prompt |
|---|---|---|
| 8:13 PM | Nightly build of tomorrow's reels | `prompts/01-nightly-build.md` |
| every 3 hours at :07 | Posting run. Comment replies at the 9 AM and 6 PM runs | `prompts/02-posting-run.md` |
| 10:20 AM | Daily signals read | `prompts/03-daily-signals.md` |
| Mondays 10:40 AM | Weekly review | `prompts/04-weekly-review.md` |
| every 3 days, 2:40 PM | Critique pass | `prompts/05-critique-pass.md` |

`prompts/arm-schedule.md` says how to create these jobs and what to do when they expire.

## Where things are

```
CLAUDE.md                     this map
README.md                     setup state and what the human still has to do
rules/                        truth, cover, production, posting, measuring. Every builder reads these.
research_notes/               source-grounded ideas, experiments, and channel transcript scans
plan/content-plan.md          who follows each account, its lanes, slots per lane per week
businesses/<account>.md       notes file: followers, words, free and paid, pages, limits, site problems
brands/<account>.json         name, short address, colours, voice, pronunciations, banned words (machine-read)
prompts/                      the five standing prompts and how to arm them
scripts/                      new_day.py, queue_check.py, posts.py, archive_days.py
data/posts.jsonl              the posts table: one row per reel, status and links
stats/stats.md                dated blocks from the daily signals read
stats/weekly/                 weekly review reports
assets/<account>/             photos (with credits.md), music the owner made, reusable recordings
_daily/<YYYY-MM-DD>/          one posting day (layout below)
_review/<account>/            things the human must watch. Keep it readable at a glance.
_archive/                     old days, moved here nightly
.claude/skills/video-script/  writes the script
.claude/skills/reel-editor/   builds the reel
```

A posting day, word for word (give builder agents this block):

```
_daily/<YYYY-MM-DD>/
  brief.md          the day's rules and reel list, written by the nightly build
  queue.md          one block per reel: time, id, file, md5, cover, caption, link, platform texts, status
  replies.md        every comment reply made that day
  carryover.md      notes for tomorrow's build (from the critique pass or a held reel)
  report.md         end-of-day report
  <id>.mp4          finished reels
  <id>-cover.png    their covers
  <id>-sheet-N.jpg  contact sheets
  <id>-strip.jpg
  <id>.report.json
  upload/<id>.mp4   copies under 9 MB
  plans/<id>.md     script beside visual, copied from each reel's build/plan.md
  reels/<id>/       the working folder: script.txt, visual.txt, shots.json, facts.md, caption.txt, assets/, build/
```

## Rules that hold everywhere

1. Every number comes from our own data or a named source, read that day, and is written in the reel's `facts.md`. A number that fails a sanity check stops the reel: hold it, tell the human the bad value, build a replacement in the same sitting.
2. The product is shown only as real photos, real footage and real screens. Nothing generated ever stands in for a gecko or the app. Anything already posted publicly on social media may be used with an on-screen credit and the creator's profile tagged in the caption, labeled "Not our gecko" when it isn't ours (`rules/truth-rules.md`).
3. Other businesses, marketplaces and data sources may be named. Every claim about them is sourced in `facts.md`, and we never knock them. Never put internal business data in a post.
4. An AI voice never says or implies the product worked for it. Captions end with "AI voiceover".
5. One ask per reel. The voice and end card give a short address; the caption has the deep link; the Page's first comment has the tagged link.
6. Read every script line as it will be heard, and every contact sheet, before a reel goes in the queue.
7. Start from the follower, not from yesterday's numbers. Numbers tune the plan; they do not steer it.
8. Ideas are experiments. Write "idea to try" and name the first test. Do not turn an idea into a rule.
9. Never post from the wrong account. One browser profile per brand group; check "Post to" every time.
10. Never read or print secrets. Keys stay in the environment or `.env`.
11. A tool running out never stops research. If Firecrawl is out of credits or fails, switch to another way of searching and reading the web: WebSearch and WebFetch, Decodo, yt-dlp, direct page fetches, the fallbacks in `research_notes/transcript-retrieval.md`. Say which method gave each number.

Full text: `rules/truth-rules.md`, `rules/cover-rules.md`, `rules/production-rules.md`, `rules/posting-rules.md`, `rules/measuring.md`.

## Building a reel

`video-script` writes `script.txt`, `visual.txt`, `facts.md`, `caption.txt`. `reel-editor` records screens, checks the plan, makes the voice, composes, and writes contact sheets. Both SKILL.md files have the exact commands. The first reel is in `_review/geck-inspect/first-reel/` as a worked example.

## Writing in this repo

Plain words. Short sentences. No dashes used as punctuation. Say what was checked and what was not. When reporting to the human: one line if nothing needs them, the specifics if something does.

