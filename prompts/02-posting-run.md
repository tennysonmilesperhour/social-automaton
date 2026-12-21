# Posting run (every 3 hours at :07)

Needs the owner's signed-in Chrome (Claude in Chrome), on the brand's profile. Paste everything below the line as the job's prompt.

---

Reel posting run. Run plain `date`. Read `rules/posting-rules.md`. Run `python3 scripts/queue_check.py --day <today>`: it lists every row whose time has come and is not posted yet, checks each file's md5 against the queue, and names rows it refuses (a `held:` line, a placeholder voice, a bad md5). Post only the rows it lists as due. If several slots are overdue, post one now and leave the rest for the next runs.

Post Facebook and Instagram together through Business Suite's reels composer, using `upload/<id>.mp4`:

- "Post to" shows the Gecko Garden Page and @the.gecko.garden;
- close the hashtag list before Next;
- auto captions off;
- upload the cover file;
- Share now.

Confirm both are live with their captions and read their links. Add the row's `link:` with `?utm_source=facebook&utm_medium=social&utm_campaign=<row id>` as a first comment from the Page, in Business Suite, never on facebook.com.

Post the rows marked for TikTok, YouTube Shorts and X in the right Chrome profile, setting the cover at upload. TikTok: hashtags first, then the sentence. YouTube: the row's `youtube_title`, not made for kids, the altered-content question answered honestly. X: the row's `x_text`.

Mark each row posted in `queue.md` (`- status: posted` and a `- posted:` line with each platform's link) and run `python3 scripts/posts.py set <id> --status posted --link facebook=<url> --link instagram=<url> ...`.

At the 9 AM and 6 PM runs, also reply to comments on our own posts, as the rules say, and log every reply in `_daily/<today>/replies.md`.

Send the human the links, the reply count and anything handed to them.

At the last run of the day: write an end-of-day report (each video's links, then its script lines beside what was on screen, from `plans/<id>.md`), save it as `_daily/<today>/report.md`, and run `python3 scripts/archive_days.py`.

If the browser is signed out, shows a checkpoint, or "Post to" shows the wrong account: stop, post nothing, tell the human.
