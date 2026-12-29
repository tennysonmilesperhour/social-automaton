# Measuring

Judge a reel by site visits, follows and watch time, not by views alone. A reel with 142,000 views and only a watermark sent 0 visits.

## Daily signals read (10:20 AM)

@the.gecko.garden carries the owner's own posts too. Count only the reels in `data/posts.jsonl`; medians and breakouts use those alone. Read the last 3 days for every account on every platform, plus site visits from social by landing page (UTM campaign = the row id).

- **Breakout:** any post at 3 times its account's median views. Propose one follow-up on the same subject shape. One follow-up, not a flood.
- **Stuck:** any upload at 0 views after 12 hours. Note it for the publisher.

While Codex is the only publisher, the reads never comment, re-upload or post. They run in the cloud through Supermetrics (Instagram) and PostHog (site visits): `prompts/03-daily-signals.md`.
- **Drop:** any account whose views halved.
- **Any follow or link click** is worth a line.

Append one dated block of numbers to `stats/stats.md`. Tell the human only if there is a signal. Otherwise: "no signals today".

TikTok, YouTube and the Facebook Page are read through Supermetrics once the owner connects them; until then the read says "not connected". Instagram's reel views include Facebook views of reels shared to both (`media_crossposted_views`).

## Weekly review (Mondays)

For Geck Inspect, supplement the weekly table with the [20-post comparison](../research_notes/first-frame-reels.md) when comparable snapshots exist. Keep each platform and posting age separate. Compare the first frame and payoff of an outlier with a typical and weak post. Keep discovery and attributable first records separate. The existing one-follow-up limit applies.

Group 14 days by lane and by ask: posts, median views, 3-second views, follows, site visits.

- Treat every pattern as a guess. Say how many posts it rests on and what else could explain it (post age, one breakout, a holiday week).
- Move at most one slot per lane. No lane goes to zero on numbers alone. No lane takes more than 40% of the week. The "didn't know that" lane is never removed.
- New formats get at least 3 editions before they are kept, reshaped or dropped.
- Update the lane counts in `plan/content-plan.md` with one line of reason each, save the report in `stats/weekly/<date>.md`, and send the human a short memo with the numbers table.

## Critique pass (every 3 days)

Watch our own posts as a viewer sees them on each platform: the grid tile, the first two seconds, the whole reel, the end card, and where the platform's buttons cover the picture.

- Write Keep, Weak, and at most three Changes, each with the reel it came from.
- If something is good, leave it alone.
- The agent cannot hear audio. It measures loudness and voice pace from the files and says that limit plainly.
- Write each change where the next build reads it: the account's notes file or `rules/`, and tomorrow's `carryover.md`.
- Do not rebuild queued reels unless something in them is wrong.
- Check each account's status page.

## Voice test (atlas vs eve)

The owner wants to know if one narrator holds viewers better. The test lives in `brands/geck-inspect.json` under `voice_test`: 20 narrated reels, 10 each, picked by `python3 scripts/posts.py voice-next`. Instrumental reels are not in it.

- Only the voice changes. Same speed, script style, music level and captions. Keep a pair in the same lane where the plan allows.
- Judge each pair on Instagram share of the reel watched (average watch time over length), then skip rate and sends per reach. Not raw views: each voice changes the reel's length, and one breakout can swamp everything.
- `python3 scripts/posts.py voices` prints the pairs and the bar. A voice that clears it is a candidate, not a winner: say whether the gap shows in the first 3 seconds (skip rate), whether the wins are spread across lanes, and what else could explain it. The owner decides.
- When the owner decides, set `voice` to the pick and remove `voice_test`.

## What the numbers are for

They tune the plan one slot at a time. They do not choose subjects. Almost every breakout in the system we copied came from trying something different, not from the regular lanes, which is why 1 slot in 5 is kept for new formats.
