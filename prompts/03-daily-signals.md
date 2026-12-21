# Daily signals read (10:20 AM)

Needs the owner's signed-in Chrome for the platform insights pages. Paste everything below the line as the job's prompt.

---

Daily signals read. Run plain `date`. Read `rules/measuring.md`. Run `python3 scripts/posts.py list --days 3` for the rows to look up.

For every account and platform, read the last 3 days of posts: views, 3-second views or watch time where shown, likes, comments, shares, follows from the post, link clicks. Read site visits from social by landing page and UTM campaign where our analytics show them.

Look for:

- a breakout: any post at 3 times its account's median views. Add the link comment if it is missing. Write one follow-up on the same subject shape into `_daily/<today>/carryover.md` for tonight's build. One follow-up only.
- any upload stuck at 0 after 12 hours. Re-upload once and note it on the queue row.
- any account whose views halved.
- any follow or link click.
- any account restriction or warning.

Record the numbers: `python3 scripts/posts.py stat <id> --platform <p> --views N --follows N --clicks N` for each post read. For narrated reels while a voice test is open, also record Instagram `--reach N --views3s N --shares N --avgwatch S` (average watch time in seconds). Append one dated block to `stats/stats.md`: a table of the posts read and one line per signal.

Tell the human only if there is a signal. Otherwise send "no signals today".
