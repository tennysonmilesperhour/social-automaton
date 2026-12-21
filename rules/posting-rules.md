# Posting rules

**Geck Inspect override, December 21:** [daily reel workflow](../plan/daily-reels.md) and [shared publisher staging](../plan/publishing-access.md) supersede legacy rules below. One publisher, one slot, no comments, no retries even after zero views, no catch-up, no other brands. Native scheduled or ambiguous slots are occupied.

All posting goes through the real web apps in Claude in Chrome, signed in as the business. One Chrome profile per brand group, so the wrong account can never post. Posting cannot run from a cloud container: it needs the owner's signed-in browser.

**Which account.** Geck Inspect reels post from Gecko Garden: @the.gecko.garden on Instagram and the Facebook Page linked to it, which is named **Geck Inspect**. Not @the.reptile.garden, never a personal profile. The other platforms are listed in `businesses/geck-inspect.md`; a platform marked "OWNER to confirm" gets nothing.

Before any posting run: `python3 scripts/queue_check.py --day <today>`. It lists what is due, checks each file's md5, and refuses rows that are held or built with a placeholder voice.

## Facebook and Instagram (Meta Business Suite, reels composer)

1. Check that "Post to" shows the Geck Inspect Page and @the.gecko.garden.
2. Paste the caption. Close the hashtag suggestion list before Next, or the caption does not stick.
3. Turn auto captions off.
4. Upload the cover under Thumbnail > Upload image.
5. Share now.
6. Confirm both are live with their captions and read their links.
7. Open the post in Business Suite and add the row's `link:` plus `?utm_source=facebook&utm_medium=social&utm_campaign=<row id>` as a comment from the "Comment as <Page>" box.

**Never comment from facebook.com.** The box there posts as the owner's personal profile.

**Facebook's link-post limit:** without the paid Meta plan, a Page can make only 2 photo or text posts with links a month. Reels are not affected. For photo posts after the limit, leave the URL out of the caption and put the link in a Page comment.

## TikTok (TikTok Studio)

- One post a day per account.
- Set the cover with the cover picker at upload.
- Add hashtags first, then type the sentence. Picking a hashtag suggestion can wipe text already typed.
- Turn on the AI-generated label for any realistic AI person or scene.
- Some uploads sit at 0 views with no warning. Check at 12 hours and re-upload once.

## YouTube (YouTube Studio)

- Shorts title of 100 characters or fewer. "Not made for kids". Answer the altered-content question honestly.
- Custom thumbnails and pinned comments need the channel's phone verification, a one-time human step. Until then the Shorts shelf shows its own mid-reel frame.

## X

- 280 characters or fewer, with the link in the post text.

## Comments (9 AM and 6 PM runs)

- Reply only on reels this system posted (rows in `data/posts.jsonl`), specifically: name the real options and prices from the notes file. The owner's own posts on the account are theirs.
- Questions about buying, reserving or pricing a Gecko Garden animal go to the human. The agent never answers them.
- Hide spam (it can be undone). Never delete. Leave troll comments alone.
- Hand complaints, refunds, anything legal, and partnerships to the human.
- Never comment on other people's posts.
- Log every reply in the day's `replies.md`.

## After posting

- Mark the queue row posted with its links, and update the posts table: `python3 scripts/posts.py set <id> --status posted --link facebook=<url> ...`
- If several slots are overdue, spread them out. Never post a day's reels all at once.
- At the last run of the day: write `report.md` (each video's links, then its script lines beside what was on screen), and run `python3 scripts/archive_days.py`.

## Account health

Check each account's status page during the critique pass. A restriction on one feature (messaging, for example) can arrive with no reason given. Tell the human the same day.

## One-time human steps per account

- Meta: Page and Instagram linked in Business Suite, signed in on the brand's Chrome profile.
- TikTok: a business account, signed in to TikTok Studio.
- YouTube: channel phone verification.
- X: signed in on the compose page.

