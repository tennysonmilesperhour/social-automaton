---
name: video-script
description: Write the script for one short vertical video (reel, short, TikTok) for one of our accounts. Facts sheet first, then hooks, drafts, a scored check and rewrites until it passes. Delivers script.txt, visual.txt, facts.md, a caption and spare hooks, ready for reel-editor. Use whenever a reel needs a script or an existing script needs fixing.
---

# video-script

For Geck Inspect, apply the [first-frame experiment](../../../research_notes/first-frame-reels.md). Among the five hooks, sketch two different opening images. In the brief name the repeatable premise, fresh proof and payoff. Make the idea work before the app appears.

**Shared memory (mandatory for Geck Inspect):** Before starting, read [memory/README.md](../../../memory/README.md) and run `python3 scripts/memory.py digest` on fresh main. At the end, record any new owner decision, critique, experiment or blocker as a new validated entry in `memory/entries/` and verify it is on main, or say plainly why it could not sync.

Writes one reel's script and its script-beside-visual table. Our own skill, written from the description of an adapted `viral-video-writing`; the scorer in `scripts/score.py` is our own set of checks.

Before writing, read: the account's notes file (`businesses/<account>.md`), `rules/truth-rules.md`, `rules/production-rules.md`, and the slot's row in `plan/content-plan.md` (lane and ask).

## The loop

1. **Facts sheet.** Read tonight's real numbers from our own public pages or a named source. Write `facts.md`: each claim, its value, where it was read, when. No fact, no line. If a number fails a sanity check (a price ten times its neighbours, a count of 0), stop: hold the reel, tell the human the bad value, pick another subject from the plan.
2. **Follower test.** One sentence: why would someone who follows this account be glad to see this today? If you cannot write it, change the subject.
3. **Pick the shape.** See `references/shapes.md`. Story (something happens, a turn, a payoff) or lesson (a surprising fact, why, what to do).
3a. **Story card** (Story shape, and any lesson that can be told through one subject). See `references/story.md`. Write `story.txt`: who, wants, against, feelings, change, then the beat chain tagged setup, but, so, payoff. The hooks come from this card, not before it. An idea to try from the Dec 25 storytelling playbook; its first test is in `research_notes/storytelling-playbook.md`.
4. **Five hooks.** See `references/hooks.md`. Different shapes, not five rewordings. Check the last two hook shapes this account ran: the same shape runs at most twice in a row.
5. **Three drafts** from the three best hooks. One spoken line per line. 8 to 40 seconds. Shorter wins.
6. **Check and score** each draft:
   `python3 .claude/skills/video-script/scripts/score.py --script script.txt --facts facts.md --brand brands/<account>.json`
7. **Rewrite** the best one until it scores 90 or more with no hard fails. Then read it once more against `references/writing-rules.md`, as it will be heard, and once as the business: does any line knock a real business, name a source, or claim we did something a tool predicted? Fix it, do not only flag it.
8. **Deliver** into the reel folder:
   - `script.txt`: the spoken lines
   - `visual.txt`: first line `cover: <2 to 5 big words> over <the real picture>`, then one line per spoken line saying exactly what is on screen
   - `facts.md`
   - `story.txt`: the story card and tagged beats, when step 3a applied. The four checks at its bottom are filled after reel-editor builds.
   - `caption.txt`: the caption with the exact deep page link, hashtags, and "AI voiceover" as the last words
   - `hooks.txt`: two spare hooks, for a follow-up or a re-cut
   - a first `shots.json` for reel-editor (see its SKILL.md)

## Hard rules (the scorer fails these)

- Every number is in the facts sheet.
- Other businesses, marketplaces and data sources may be named, with every claim about them in the facts sheet. Never knock them. Words still banned are in `brands/<account>.json`.
- "Sold for" only for a recorded sale, with a `Sale source:` line in the facts sheet.
- No first person. An AI voice never says or implies the product worked for it. First person is only for POV skits, which show "POV:" on screen from frame one and are plainly fiction.
- No health claims. No promises about money or results.
- Never "free" on the same line as a paid feature.
- One ask per reel: follow, one exact site page, the app, or the book.
- The spoken address is short: one path segment at most, and it opens signed out.
- Heard-aloud traps: no "can't", no number next to "to" or "for", no nationality word next to a place name.

## What the scorer cannot see

- Whether the idea is worth anyone's time. The follower test decides that.
- Whether a number is the right number. It only checks the digits appear in facts.md.
- Whether the picture matches the line. That is read on the contact sheets.

A pass is the floor. Say plainly in your hand-off what you checked by reading and what only the scorer checked.
