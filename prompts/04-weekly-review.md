# Weekly review (Mondays, 10:40 AM Mountain)

Runs as a cloud scheduled task since December 21, 2026, with the Supermetrics and PostHog connectors. **Read only** on every platform: the same limits as `prompts/03-daily-signals.md`. The task's prompt points here.

---


**Shared memory:** Before acting, read [memory/README.md](../memory/README.md) and run `python3 scripts/memory.py digest` on fresh main. At the end append newly verified aggregate evidence, owner decisions, critique, experiments or blockers to `memory/entries/`; validate and verify on main. Keep financial/contact/customer details out of the shared memory and Claude. Do not infer publication, delivery or live features from the ledger. All external-platform actions remain read-only; commit only authorized report/post data and new de-identified memory entries. If the memory commit is blocked, report the gap rather than claiming synchronization.

Weekly review. Run plain `date`. Read `rules/measuring.md` and `plan/content-plan.md`. Run `python3 scripts/posts.py summary --days 14` for the table grouped by lane and by ask: posts, median views, follows, site visits. Read every connected platform and the site the way `prompts/03-daily-signals.md` does, for 14 days, ours only. While a voice test is open, run `python3 scripts/posts.py voices <account>` and report pairs done. Call no winner before all pairs are in.

Treat every pattern as a guess. For each one, say how many posts it rests on and what else could explain it (post age, one breakout, a holiday week, a re-upload).

Then decide lane counts for the coming week:

- move at most one slot per lane;
- no lane goes to zero on numbers alone;
- no lane takes more than 40% of the week;
- the "didn't know that" lane is never removed;
- about 1 slot in 5 stays with new formats;
- a new format with 3 or more editions is kept, reshaped or dropped, with the reason. Under 3, it keeps running.

For Geck Inspect the mix in `plan/daily-reels.md` (Codex's file) governs. Do not edit it or `plan/content-plan.md`: write the proposed changes, with reasons, in the report for Codex and the owner.

Save the week's report as `stats/weekly/<date>-numbers.md` and commit it plus new validated memory entries the way the daily read does (branch, pull request, squash merge, never force). Report: the numbers table, the voice test pairs done, the proposed changes, and anything that needs the owner.
