# Geck Inspect: notes file

Read from the live site, signed out, on 2026-12-01. Lines marked OWNER are guesses or gaps only the owner can settle.

## What it is

A web app for crested gecko keepers and breeders: records, genetics and market prices in one place. "Price right. Pair smart. Sell with proof." Built by a crested gecko breeder.

## Who follows it

- **Keepers** with one to ten geckos who want to know what they have, what it is listed for, and how to care for it.
- **New and hobby breeders** deciding what to pair, what the eggs might bring, and how to sell with a history.
- **People thinking about a first crested gecko**, drawn in by morphs and prices.

What they are glad to see: a price they did not expect, a pairing mistake they almost made, what their own gecko might be, a morph explained in one picture, a free tool that answers their question in ten seconds.

OWNER: is this right, and which group matters most?

## Words

- crested gecko, crestie, morph, trait, sire, dam, clutch, hatchling, het, proven, wild-type, pairing, lineage.
- Morph names as the site writes them: Lilly White (two Ls), Cappuccino, Sable, Luwak, Axanthic, Phantom, Harlequin, Extreme Harlequin, Pinstripe, Dalmatian, Tri-color, White Wall, Empty Back, Soft Scale, Whiteout.
- Prices: "asking price", "listed for", "median asking price", "middle half".

## Banned words and wordings

- "is worth $...". "Sold for" only with a recorded sale and a `Sale source:` line in `facts.md`; our index numbers are asking prices.
- Company stats (sign-ups, geckos tracked, pairings logged), even though the home page shows them.
- A percentage for a polygenic look.
- Anything that reads as an offer to sell or buy an animal.

Machine-read copy: `brands/geck-inspect.json`.

## Free and paid (read 2026-12-01)

**Free, no account:** genetics calculator, morph guide, care guide, genetics guide, price guide and price index page.

**Free account (up to 10 geckos, 1 active pair, no card):** records, weight and feeding tracking, lineage tree, automatic value estimates from real listings, sales and cost tracking, one AI Morph ID a month, CSV and PDF export.

**Paid:** Keeper $2.99 a month (50 geckos, 5 pairs, 3 Morph IDs a month). Breeder $5.99 a month (unlimited geckos and pairs, 6 Morph IDs a month, marketplace CSV sync, pairing waitlists). Lifetime Keeper $149, lifetime Breeder $349. Optional 7-day free trial on paid plans.

Never say "free" about more than 10 geckos, more than one Morph ID a month, or anything on the paid list.

## Pages to send people to

All checked signed out on 2026-12-01 unless marked.

| Short address (voice and end card) | What it is | Use for |
|---|---|---|
| geckinspect.com | home | follow-type reels, general |
| geckinspect.com/calculator | genetics calculator, free, no account | pairing and genetics reels |
| geckinspect.com/crested-gecko-price | price guide and price index by trait | market reels (long to say: prefer "geckinspect.com" in the voice and this in the caption) |
| geckinspect.com/MorphGuide | morph guide index | morph reels |
| geckinspect.com/Membership | plans | never the ask of a reel |

Deep pages for captions and link comments: `/MorphGuide/<morph>` (for example `/MorphGuide/lilly-white`), `/CareGuide`, `/GeneticsGuide`, `/Recognition` (Morph ID, not yet checked signed out).

## Where the numbers come from

- **Prices:** the price index table on `/crested-gecko-price` (listings, median, middle half, date checked, by market). Use rows with 100 or more listings. Read it the night of the build and copy the "checked" date into facts.md.
- **Odds:** the calculator, by typing the pairing and reading "Predicted offspring".
- **Morph facts:** the morph guide pages.
- **Care facts:** the care guide.

## Real pictures

- Screens: record the public site with `record_site.js`, signed out.
- Geckos: OWNER, we need a photo library in `assets/geck-inspect/photos/` of your own animals, with morph and name for each in `credits.md`. Until then reels use real screens and cards, and covers are weaker than they should be.
- Publicly posted photos may be used with a visible credit to the original poster and a link in `credits.md`. Photos users uploaded to Geck Inspect count as public only if the user made them public.
- The morph guide's pictures are labelled illustrations. Never shown as a real animal.

## Accounts

Owner's choice, 2026-12-21: Geck Inspect reels post from **Gecko Garden**, the account the site footer already links. Not from @the.reptile.garden, and never from a personal profile.

| Platform | Account | Status |
|---|---|---|
| Instagram | @the.gecko.garden | linked to the Page (owner, 2026-12-21) |
| Facebook Page | **Geck Inspect**, created 2026-12-21 and linked to @the.gecko.garden | linked (owner, 2026-12-21). Not yet seen in Business Suite's "Post to" by the agent |
| TikTok | **@geckinspect**, set up by the owner 2026-12-21 | set up (owner, 2026-12-21). Not yet seen in TikTok Studio by the agent |
| YouTube | **@Geckinspect** (youtube.com/@Geckinspect), given by the owner 2026-12-21 | set up (owner, 2026-12-21). OWNER: phone-verify it for custom thumbnails. Not yet seen in YouTube Studio by the agent |
| X | Gecko Garden, if it has one | OWNER to confirm |

Gecko Garden also keeps geckos and has its own followers and posts. So:

- Reels never offer, price or show availability of Gecko Garden's own animals, and never link its listings. Its animals can appear in photos as real geckos, named by morph.
- The owner's own posts on the account are theirs. The agent replies only on reels it posted, and measures only those.
- Followers there already follow a gecko account, so the "who follows it" groups above hold. OWNER: say if they skew another way.

## Voice

Not chosen. The owner picks by ear once the key is in. Draft default: `eve`. One voice for this brand once chosen.

## Limits and risks

- Platforms restrict posts that trade live animals. We post price information and tools, never offers, never links to listings. OWNER: read the current Meta and TikTok rules on animals once before the first post.
- No veterinary advice.
- The home page names a third party's genetics model as a source. That is fine on the site; reels still never name sources.

## Site problems found

Builders add a dated line here when the site shows something wrong or confusing.

- 2026-12-01: none found on the pages read. Note: the calculator page uses a green theme and the home page a blue one, so reels that mix both screens look like two products. Cards use the home page's dark blue.
