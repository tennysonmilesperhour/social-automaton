# Arming the schedule

**Geck Inspect update, December 20, 2026.** Follow [the daily reel workflow](../plan/daily-reels.md) first. Codex owns one 9:07 AM Mountain posting run, with Claude on creative review. Do not activate a second publisher or the older two-reel schedule below for this brand. Instrumental animated reels use the reviewed motion renderer. The placeholder audio draft is still blocked. The existing December 23 Instagram pilot occupies its day.

Do this only when `README.md` shows every item under "Before the schedule can run" as done. This archived schedule is disabled for Geck Inspect.

## Where the jobs run

- **Posting, signals and critique need the owner's signed-in Chrome.** They run in Claude Code on the owner's computer with the Claude in Chrome extension, in the brand's Chrome profile. They cannot run from a cloud container.
- **The nightly build and the weekly review need no browser sign-in.** They can run in the same local session, or as cloud scheduled tasks once this project is in a GitHub repo and the xAI key is saved on the cloud environment.

## Every Geck Inspect job carries the shared memory step

Owner rule, December 21, 2026: every scheduled task, routine or session job that touches Geck Inspect, on Claude or ChatGPT, says in its own stored prompt to (1) read `memory/README.md` and run `python3 scripts/memory.py digest` on fresh main before acting, and (2) end by writing new validated entries in `memory/entries/` and checking they reached main, or reporting the blocker. Pointing at a prompt file is not enough: write it into the task's prompt too. Do not create or change a schedule to add it without the owner.

## Cloud read-only jobs (armed December 21, 2026)

Two Claude scheduled tasks read numbers and post nothing. Each fire starts a fresh cloud session on main.

| Job | Schedule (Mountain) | Prompt file | Task |
|---|---|---|---|
| Daily stats read | 10:20 AM daily | `prompts/03-daily-signals.md` | `trig_016JRLCqqcJPsNP7yk9bmjmU` |
| Weekly review | Mondays 10:40 AM | `prompts/04-weekly-review.md` | `trig_01BkoKbJ86mVWYQg4GY3gUVb` |
| Chinese-model batch (research, briefs, builds with real footage; never posts) | Fridays 1:43 PM | `plan/chinese-model/README.md` | `trig_01SkErm7adcJeNoQ6rzWVSTB` |

The two stats jobs need the Supermetrics and PostHog connectors, and the Chinese-model batch needs Firecrawl and Google Drive, added on each task's page at claude.ai/code/routines. Results arrive as push notifications. They do not expire. Never add a posting job beside them while Codex is the publisher.

## Session jobs (Claude Code on the owner's computer)

In one long-lived session opened at the project root, ask Claude to create these with `CronCreate`, each with the text below the line in its prompt file:

| Job | Cron (local time) | Prompt file |
|---|---|---|
| Nightly build | `13 20 * * *` | `prompts/01-nightly-build.md` |
| Posting run | `7 6,9,12,15,18,21 * * *` | `prompts/02-posting-run.md` |
| Daily signals | `20 10 * * *` | `prompts/03-daily-signals.md` |
| Weekly review | `40 10 * * 1` | `prompts/04-weekly-review.md` |
| Critique pass | `40 14 */3 * *` | `prompts/05-critique-pass.md` |

What to know about session jobs:

- They die when the session closes. Never restart the session that holds them without creating them again.
- They expire after 30 days. The weekly review re-creates them on the first Monday of each month.
- They fire only while the session is idle, and can run a little late.
- If agent usage runs out, nothing posts until it is back. The queue keeps its rows; the next posting run spreads the overdue ones out.

## First week

Run with the human reading the end-of-day report every day. After a week with no rule broken, let it run on its own.
