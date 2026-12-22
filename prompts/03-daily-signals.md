# Daily signals read (10:20 AM Mountain)

Runs as a cloud scheduled task since December 21, 2026, with the Supermetrics and PostHog connectors. **Read only.** The task's prompt points here.

---


**Shared memory:** Before acting, read [memory/README.md](../memory/README.md) and run `python3 scripts/memory.py digest` on fresh main. At the end append newly verified aggregate evidence, owner decisions, critique, experiments or blockers to `memory/entries/`; validate and verify on main. Keep financial/contact/customer details out of the shared memory and Claude. Do not infer publication, delivery or live features from the ledger. All external-platform actions remain read-only; commit only authorized report/post data and new de-identified memory entries. If the memory commit is blocked, report the gap rather than claiming synchronization.

Daily signals read. Run `TZ=America/Denver date`. Read `rules/measuring.md`.

**Read only.** Never post, comment, reply, re-upload, message, boost, schedule or change anything on Instagram, Facebook, TikTok, YouTube, Buffer, Supermetrics or PostHog. Codex is the only publisher. Write only to this repo.

## Which posts

Ours are the rows in `data/posts.jsonl` (`python3 scripts/posts.py list --days 3`) plus any `data/reel-days/*.json` with a permalink. @the.gecko.garden also carries the owner's own posts: leave every other post out of medians and signals.

## Read

- **Instagram @the.gecko.garden** through Supermetrics: `data_query` on `IGI`, account `17841476167212700`, `settings {"report_type": "AccountMediaVideo"}`, `date_range_type last_30_days_inc`, timezone America/Denver, fields `media_id,media_permalink,timestamp,media_product_type,media_views,media_reach,media_reel_avg_watch_time,media_reels_skip_rate,media_shares,media_follows`. Match rows to ours by permalink. Supermetrics labels average watch time in minutes: convert to seconds, and if it comes out longer than the reel, the unit is wrong, so record nothing and say so.
- **Site visits** through PostHog (project with app URL geckinspect.com): `$pageview` in the last 3 days with `utm_source` of instagram or facebook, by `utm_campaign` and landing path. Confirm the event and properties with `read-data-schema` first.
- **TikTok @geckinspect** through Supermetrics `TIKBA`. Run `data_source_discovery(ds_id="TIKBA")` first; if it says not authenticated, write "TikTok not connected" and move on. Otherwise `accounts_discovery`, use only the account named geckinspect (stop on any other), `settings {"report_type": "videos"}`, `last_30_days_inc`, fields `videos__video_id,videos__share_url,videos__create_datetime,videos__video_duration_sec,videos__video_views,videos__reach,videos__shares,videos__average_view_time,videos__video_completion_rate`. Average view time is already in seconds. Never read comment text.
- **YouTube @Geckinspect** through Supermetrics `YT2`, same first check. Use only the channel named Geckinspect, `settings {"report_type": "LatestVideos"}`, `last_30_days_inc`, fields `video,video_url,video_published_at,creatorContentType,video_length,views,engaged_views,shares,subscribersGained,averageViewDuration_seconds,averageViewPercentage`. Record `subscribersGained` as follows.
- **Facebook Page Geck Inspect** through Supermetrics `FB`, same first check. Find the reel fields with `field_discovery(ds_id="FB")` before querying. Instagram reel views already include crossposted Facebook views, so never add the two.
- Match TikTok and YouTube rows to ours by the link in `data/posts.jsonl`, else by posting date and caption. Leave any row you cannot match out. Do not open a browser or sign in anywhere.

## Record

For each of our posted reels with numbers: `python3 scripts/posts.py stat <id> --platform instagram --views N --reach N --shares N --follows N --avgwatch S --skiprate P`, and `--visits N` from PostHog. The same with `--platform tiktok`, `youtube` or `facebook` for those reads. Leave out any value that came back empty.

Append one dated block to `stats/stats.md`: a table of the posts read, then one line per signal.

## Signals

- **Breakout:** one of ours at 3 times our median views. Write one follow-up idea on the same subject shape in the block, marked "idea to try". Do not add a link comment.
- **Stuck:** one of ours at 0 views 12 hours after posting. Note it for Codex. Do not re-upload.
- **Drop:** our median views halved against the 3 days before.
- **Any follow or site visit** from one of our reels is worth a line.
- **Voice test:** while `voice_test` is open in `brands/geck-inspect.json`, say how many test reels have numbers. Call no winner.
- **Connector trouble:** a source that fails or asks to sign in again. Say which.

## Save

Commit `stats/stats.md`, `data/posts.jsonl` and any new validated `memory/entries/` files only, on a branch `claude/stats-<date>`. Open a pull request to main and squash merge it with `gh api` (REST only). If the merge is refused or main moved under you, leave the pull request open and say so. Never force push.

## Report

One line if there is no signal and nothing failed: "No signals today (N reels read)." Otherwise the specifics, short.
