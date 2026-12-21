# Content plan

**Geck Inspect update, December 20, 2026.** Follow [the daily reel workflow](../plan/daily-reels.md) first. Codex owns one 9:07 AM Mountain posting run, with Claude on creative review. Do not activate a second publisher or the older two-reel schedule below for this brand. Instrumental animated reels use the reviewed motion renderer. The placeholder audio draft is still blocked. The existing December 23 Instagram pilot occupies its day.

The source for subjects. The nightly build fills tomorrow's slots from here.

## How subjects are chosen

1. **Start from the follower.** For each slot, ask what someone who follows this account would be glad to see today.
2. **Fill each account's lanes for the week.** Every account keeps a "didn't know that" lane: something the follower never thought of. Numbers can never remove that lane.
3. **Numbers tune, they don't steer.** Once a week a lane can gain or lose one slot. No lane goes to zero on numbers alone, and no lane takes more than 40% of the week.
4. **Variety guards.** The same subject at most twice in 7 days. The same hook shape at most twice in a row. A breakout gets one follow-up, not a flood.
5. **One ask per reel:** follow, one exact site page, or the free account. The ask rotates inside each lane so asks can be compared.
6. **About 1 slot in 5 is for new formats,** tried without asking. Each runs at least 3 editions, then the weekly review keeps, reshapes or drops it.

Everything below the lane table is an idea to try, not a rule.

---

## Geck Inspect

**December 20 priority for the next creative review.** Start with [the first-record demo and its measured baseline](first-record.md). Show how to keep a photo and suggested morph under a name the owner can find again. The [two seller demo slots](seller-demos.md) remain closed. This priority changes no publishing permissions or schedules.

**Draft. The owner sets the count and the hours.** Starting point: 2 reels a day, 14 a week, at the 9:07 AM and 6:07 PM posting runs. This is the main brand, so the bar is above "fine": fewer good reels beat filler.

Account: @the.gecko.garden on Instagram and the Geck Inspect Facebook Page linked to it. Platforms: Facebook and Instagram together for every reel. TikTok 1 a day (the morning reel). YouTube Shorts and X once those accounts are confirmed.

### Lanes (14 a week; cap per lane is 5)

| Lane | Slots a week | What it is | Where the facts come from |
|---|---|---|---|
| Market | 4 | What a trait is listed for right now: a median, a spread, a drop, the most and least expensive. Drops are never skipped for being negative. | price index on /crested-gecko-price |
| Didn't know that | 3 | A genetics or morph fact the follower has not thought of: lethal pairings, why two versions of one gene cannot make a super, why a polygenic look gets no percentage. Protected lane. | calculator, morph guide, genetics guide |
| What is yours listed for? | 2 | One kind of gecko, and what moves its asking price: sex, age, quality, proven or not. | price guide tiers and index |
| Use the tool | 3 | One real question answered on the real screen in under 20 seconds: a pairing typed into the calculator, a morph looked up. | the live tools, recorded signed out |
| New formats | 2 | Something we have not tried. See ideas below. | varies |

### Asks, rotating inside each lane

`follow` / `site: geckinspect.com/calculator` / `site: geckinspect.com` (caption deep-links the page) / `site: geckinspect.com/MorphGuide` / `account: free for up to 10 geckos`.

### Ideas to try (each names its first test)

- **Twist price hook.** "Guess what a White Wall is listed for." First test: the Market reel on the first Tuesday.
- **8 to 12 second loop: "what morph is this?"** One real photo, one beat, the answer, loop. First test: needs the photo library; first New formats slot after it exists.
- **Pairing of the day.** A pairing typed into the real calculator, the odds read out. First test: first Use the tool slot.
- **Price drop of the week.** The trait whose median fell most since last week's reading. First test: needs two weekly readings saved in `stats/`; run in week 2.
- **"Never pair these two."** The lethal-pairing warning. First test: built as the first reel in `_review/geck-inspect/first-reel/`.
- **Same gecko, two prices.** Why one Harlequin is listed at $80 and another at $800. First test: a What is yours listed for? slot in week 1.
- **POV skit.** "POV: your first clutch just hatched." Fiction, first person, "POV:" on screen. First test: a New formats slot in week 2, only with real footage or cards, never a generated gecko.

### Subject log

The nightly build appends one line per reel so the variety guards can be checked: date, id, lane, subject, hook shape, ask.

| Date | Id | Lane | Subject | Hook shape | Ask |
|---|---|---|---|---|---|
| (draft, not posted) | gi-first-reel-lethal-pairing | Didn't know that | Lilly White x Lilly White | Warning | site: /calculator |

### Lane changes

The weekly review writes one dated line per change here, with its reason and how many posts it rests on.
