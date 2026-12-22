# Shared publishing access | December 21, 2026

**Shared memory:** Before acting, read [memory/README.md](../memory/README.md) and run `python3 scripts/memory.py digest` on fresh main. At the end append newly verified aggregate evidence, owner decisions, critique, experiments or blockers to `memory/entries/`; validate and verify on main. Keep financial/contact/customer details out of the shared memory and Claude. Do not infer publication, delivery or live features from the ledger.

Owner approved setting up a reliable shared publishing path. **Staging only.** 
Codex's existing daily Meta routine is still the only active publisher.
Claude and Codex may prepare, review and propose candidates; never independently
post the same day's work. The owner must authorize the intended brand accounts
through official OAuth. No paid subscriptions, no public test posts, no account
permission changes outside the verified brand destinations.

## Target setup (zero spend)

Use Buffer Free for three channels. Connect only:
- Instagram @the.gecko.garden (professional account).
- Facebook Page Geck Inspect under Grower of Gecks (not the personal profile).
- TikTok @geckinspect.

Free tier allows three channels and up to ten queued posts per channel. Confirm
pricing at setup and decline trials or upgrades. Leave YouTube @Geckinspect on
its own direct channel OAuth path; do not consume a fourth Buffer channel.
Buffer's official integrations:
- [ChatGPT and Codex](https://buffer.com/integrations/chatgpt)
- [Claude and Claude Code](https://buffer.com/integrations/claude)
- [Buffer API](https://developers.buffer.com/guides/introduction.html)

Install the official Buffer integration separately for each agent, in the
actual environment running the routine, and connect by OAuth.
For owner-managed CLI environments, the official MCP server is:
```sh
codex mcp add buffer --url https://mcp.buffer.com/mcp
claude mcp add --transport http buffer https://mcp.buffer.com/mcp
```
In Claude Code use /mcp to authenticate; in Codex use the MCP login flow. The
owner must approve any sign-in or consent required. Do not share passwords,
token strings, cookies or private financial/customer data between agents.
Do not add a second active publishing routine after authorization. Installing
on a desktop does not establish access from a scheduled cloud routine; verify
the worker's own access before migration.

For YouTube, use an owner-authorized OAuth client with refresh access for
the exact channel. Verify channel ID via channels.list mine=true. Confirm
production consent configuration and that the app can actually publish
publicly (unaudited YouTube upload projects may be limited to private uploads).
A testing-mode refresh token can expire after seven days. Until those checks
pass, leave YouTube publishing disabled, no private test uploads either.
[Google OAuth](https://developers.google.com/identity/protocols/oauth2),
[YouTube video upload](https://developers.google.com/youtube/data/reference/rest/v3/videos/insert).
Do not build a private TikTok direct-post utility: use an approved provider or
native Studio under [TikTok's guidelines](https://developers.tiktok.com/docs/en/content-sharing-guidelines).

## Owner decision, December 21: TikTok and YouTube in Buffer

Tennyson asked for TikTok and YouTube to be connected to Buffer. This replaces "leave YouTube on its own direct path" above. Still staging only: connecting a channel publishes nothing, and Codex's Meta routine stays the only publisher.

- Buffer Free holds three channels. Checked through the Buffer connector on December 21: organization "My organization", TikTok **geckinspect** and Facebook Page **Geck Inspect** connected, YouTube not yet. YouTube **@Geckinspect** takes the third slot.
- Instagram stays on the native Meta path. No upgrade or trial without the owner.
- `publisher_gate.py` still expects Instagram through Buffer and YouTube direct. Codex updates its table and `plan/publisher.json` only when planning a cutover, after its own read of the channel IDs.
- Numbers come from Supermetrics (TikTok Organic, YouTube, Facebook Insights), not Buffer: Buffer's metrics cover only posts sent through Buffer.

## State and checks

- `plan/publisher.json` records expected handles and verified stable IDs.
  Null means unknown, never auto-select. Current state is staging.
- `python3 scripts/publisher_gate.py status` will show whether IDs are configured.
- `python3 scripts/provider_preflight.py all` optionally reads brand channel
  identity/connection status and a bounded Buffer post sample using worker-only
  environment secrets. It does not verify native schedules, automatic publishing,
  OAuth consent, queue capacity, or write capability. It never submits anything.
  Missing credentials produce a hold. The official MCP read tools can be used
  instead, so no API token is required for them.
- `python3 -m unittest discover -s scripts -p 'test_*.py'` exercises the gate
  and renderer locally. Tests use fictional identities and observations.
- A future `publisher_gate.py claim-proposal` requires active verified cutover,
  a freshly checked observation, exact reviewed master and queue, and a future
  9:07 Mountain slot no more than seven days out. It is a proposal only, never
  an external write. A worker cannot rely on a generated/local claim as a lock.
  The API submission worker itself is not installed. No scheduled API jobs
  have been enabled.

If an API token is needed instead of managed OAuth, use a trusted worker-only
secret store. Buffer keys may access every workspace associated with the
owner's account. Prefer a dedicated brand-only account and avoid exposing other
brands. Keep secrets out of Git, prompts, conversations, stdout, and receipts.

## Cutover checklist (hold until verified)

1. Authorize Buffer and the three exact brand channels in the actual owner
   workspace. Check both agents' OAuth integrations and respective read access.
   Authorize direct YouTube publishing separately. Verify stable IDs and
   connected/automatic status, scopes, account health and planned queue capacity.
2. Compare Buffer and native recent posts and all scheduled content, including
   older Meta pilots. December 23 is occupied by the existing expo post; never
   republish it on any channel. Check native calendars even if provider reports
   nothing. Any existing, processing, claimed, held or uncertain slot is blocked.
3. Finish and review the original dated creative; verify the exact asset hash,
   caption, cover, source and one unique tracked link. Plan five to seven
   future days without scheduling duplicates or occupied days.
4. Before activating any API publisher, implement, verify and test the actual
   submission integration and expected-head lock; dry-run the entire flow
   without writing to social accounts. Disable the previous publisher before
   first new submission. No two active publishing workers. Either agent may
   propose a dated candidate or act as the designated single worker only.
5. Atomically commit `data/reel-days/YYYY-MM-DD.json` on fresh main using a
   non-forced expected-head ref update; verify the remote claim before submitting.
   Protect all platforms of that dated slot at once. Record per-platform IDs,
   submission states and real links. Never blind retry an uncertain upload.
   Reconcile native receipts; after cutover keep the queue filled and alert
   the owner only on a real blocker. No catch-up bursts, no comments, no ads,
   no other brands, no animal offers, no snake content.

A stable OAuth connection reduces dependence on the signed-in Mac but does
not guarantee uninterrupted access. Reauthorization or platform outages are
possible. Holding the slot and preparing the next open day is the safe fallback.

## Verified Buffer workspace, December 21, 2026 (evening)

- Buffer settings show Free, 3/3 channels: Geck Inspect Facebook Page (Buffer channel `6b2989b801be4a856ca2aea3`), TikTok geckinspect (`6b298a3d01be4a856ca2b5bf`), YouTube Geckinspect (`6b298ce501be4a856ca2d9be`). These are Buffer IDs, not verified native service IDs. Instagram remains native Meta, not connected to Buffer. Do not disconnect or upgrade.
- Buffer Integrations shows Claude Connected. ChatGPT is not connected; ChatGPT plugin permission lookup shows the official Buffer plugin is not installed. Owner can [install and connect it](https://chatgpt.com/plugins/plugin_asdk_app_6ae21da086548191a7c824ea3dd59064); then verify the actual scheduled worker can list the three channels and queue. No API tokens in chat or Git. No new publishing automation or cutover inferred.
- Buffer Queue shows three ChoCho video posts scheduled for December 22: Facebook noon, TikTok and YouTube 7 PM, all America/Denver. See `data/reel-days/2026-12-22.json`. That brand slot is occupied, regardless of platform or later delivery state. Do not submit another reel, reschedule, cancel or retry those posts. No public results or source/photo authorization inferred from queue visibility. December 23 remains reserved for the expo pilot. Continue preparing the next open day.
- Buffer queue and native calendars both require inspection before any new claim, even while native Meta remains the only designated Codex publisher. The current staging gate still expects the older channel arrangement; leave it disabled pending verified cutover.
