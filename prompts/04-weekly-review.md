# Weekly review (Mondays, 10:40 AM)

Paste everything below the line as the job's prompt.

---

Weekly review. Run plain `date`. Read `rules/measuring.md` and `plan/content-plan.md`. Run `python3 scripts/posts.py summary --days 14` for the table grouped by lane and by ask: posts, median views, follows, site visits. Add 3-second views from the platform pages where they are shown. While a voice test is open, run `python3 scripts/posts.py voices <account>` and report pairs done. Call no winner before all pairs are in.

Treat every pattern as a guess. For each one, say how many posts it rests on and what else could explain it (post age, one breakout, a holiday week, a re-upload).

Then decide lane counts for the coming week:

- move at most one slot per lane;
- no lane goes to zero on numbers alone;
- no lane takes more than 40% of the week;
- the "didn't know that" lane is never removed;
- about 1 slot in 5 stays with new formats;
- a new format with 3 or more editions is kept, reshaped or dropped, with the reason. Under 3, it keeps running.

Update the lane table in `plan/content-plan.md` and add one dated line of reason per change under "Lane changes". Save the week's report as `stats/weekly/<date>.md`. Send the human a short memo: the numbers table, the changes, and anything that needs them.

Once a month, on the first Monday: check the schedule's jobs still exist and re-create any that expired (`prompts/arm-schedule.md`).
