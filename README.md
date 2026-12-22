# Social automaton: setup state

**Shared learning memory (required for every Geck Inspect task):** Read [memory/README.md](memory/README.md) and run `python3 scripts/memory.py digest` on fresh main before acting. Record consequential evidence, owner feedback, decisions, experiments and Claude replies/blocked handoffs as new validated entries on main. Never share financial, contact or customer data with Claude. Current source briefs, native receipts, the one-publisher gate and owner directives still govern.

**Shared publishing access, December 21, 2026:** [current access and staging plan](plan/publishing-access.md). Buffer's three channels were verified: Facebook Geck Inspect, TikTok and YouTube; Claude is connected in Buffer, ChatGPT's connector is not verified. Instagram remains native Meta. Existing Dec 22 and 23 slots are occupied. Both agents prepare and review; only Codex's current Meta routine may publish. No second publisher, comments, retries or catch-up posting. Connection does not authorize cutover. Archived instructions below do not override the current gate.

**Geck Inspect update, December 20, 2026.** Follow [the daily reel workflow](plan/daily-reels.md) first. Codex owns one 9:07 AM Mountain posting run, with Claude on creative review. Do not activate a second publisher or the older two-reel schedule below for this brand. Instrumental animated reels use the reviewed motion renderer. The placeholder audio draft is still blocked. The existing December 23 Instagram pilot occupies its day.

Built 2026-12-01 from the "Short-video social media system" write-up, for one account: Geck Inspect. `CLAUDE.md` is the map for agents. This file is for the owner.

## What exists and was run

| Part | State |
|---|---|
| `video-script` skill (rules, hook and shape guides, scorer) | Written here from the write-up's description. Scorer tested on a good and a bad script. |
| `reel-editor` skill (voice, screen recording, cards, captions, cover, compose, contact sheets, plan check) | Written here. Run end to end on one reel with a placeholder voice. |
| Rules, content plan, Geck Inspect notes file, brand file | Written. The plan and notes are drafts with OWNER questions in them. |
| Five standing prompts | Written for this layout. Not scheduled. |
| Day scripts (`new_day`, `queue_check`, `posts`, `archive_days`) | Tested with a rehearsal day. The queue check refuses a placeholder voice, a held row and a file changed after checking. |
| First reel, `_review/geck-inspect/first-reel/` | A draft. Real calculator screens, real numbers read 2026-12-01. Placeholder voice (ticks, estimated timing). Not for posting. |

## What is not verified

- **The real voice.** `voice.py` was written from xAI's current docs and tested against a simulated reply and a rejected key. It has not run with a valid key. Shot lengths will shift when it does.
- **`imagine.py`** (optional generated clips). Untested. Most reels do not need it.
- **The two skills are our own builds**, not the original zips. If you get the zips, compare their "Known traps" and scorer with ours.
- **Posting.** The Geck Inspect Page and @the.gecko.garden were verified together in Business Suite on December 20. The daily automation must check both before every submission.
- **Whether any of this gets views.** The lanes are a reasoned first guess for a crested gecko audience.

## Archived voiceover and two-post setup (disabled for Geck Inspect)

1. **Pick a home for this project.** A private GitHub repo, or a folder on the computer that will run it. This build lived in a temporary cloud container.
2. **xAI key.** Put `XAI_API_KEY=...` in `.env` at the project root (see `.env.example`), or in the environment. Then rebuild the first reel's voice and listen to it.
3. **Choose the voice by ear.** Make the first reel's script in a few voices (`voice.py --voice <id>`), listen, set `"voice"` in `brands/geck-inspect.json`.
4. **Answer the OWNER lines** in `businesses/geck-inspect.md` (followers, accounts, limits) and `plan/content-plan.md` (reels a day, hours).
5. **Photo library.** Put your own gecko photos in `assets/geck-inspect/photos/` and list each in `credits.md` (file, gecko, morph, whose photo). Covers need them.
6. **Accounts.** Reels post from Gecko Garden (@the.gecko.garden). The Facebook Page, named Geck Inspect, is created and linked (2026-12-21). TikTok is set up as @geckinspect (2026-12-21). YouTube is @Geckinspect (2026-12-21); phone-verify it if not done. Still to say: whether there is an X account. Fill the table in `businesses/geck-inspect.md`.
7. **Browser.** On the computer that will post: one Chrome profile for Gecko Garden, signed in to Meta Business Suite, TikTok Studio, YouTube Studio and X, with the Claude in Chrome extension.
8. **Read the platforms' rules on live animals once**, so price content is never taken for selling.
9. **Watch the first real reel** with sound before anything is queued.
10. Leave the original posting prompts disabled for Geck Inspect.

## Install on a new machine

```bash
python3 -m pip install Pillow
```

```bash
npm install -g playwright
```

```bash
npx playwright install chromium
```

ffmpeg must be on the path. Then, from the project root:

```bash
python3 .claude/skills/reel-editor/scripts/plan_check.py --reel _review/geck-inspect/first-reel/work
```

## Rebuild the first reel with a real voice

```bash
python3 .claude/skills/reel-editor/scripts/voice.py --script _review/geck-inspect/first-reel/work/script.txt --out _review/geck-inspect/first-reel/work/build --voice eve --pron _review/geck-inspect/first-reel/work/pron.json
```

```bash
python3 .claude/skills/reel-editor/scripts/compose.py --reel _review/geck-inspect/first-reel/work --out _review/geck-inspect/first-reel
```

## Costs

About 1 cent of voice per reel at the write-up's rates. The real cost is agent usage: when it runs out, nothing posts until it is back.

