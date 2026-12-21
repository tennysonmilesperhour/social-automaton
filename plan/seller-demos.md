# Instagram pilot for Geck Inspect

Two organic feed images for @the.gecko.garden only. No cross-posting, paid promotion or replies. This is separate from the draft reels. All twelve original December designs are held because their species badge is obsolete. Skip the superseded drafts even if their filenames appear elsewhere.

## Posting run

Use a single persistent local checkout and one operator. Read plan/seller-demos.json for dates, captions and fingerprints. The two slots are December 21 and 23, 2026 around 6 PM in America/Denver. The scheduler may run early or late. Only post from 5 PM to 7:59 PM Mountain. No catch-up. Ready means the file and caption passed editorial review. Check current owner instructions before posting.

1. Verify the active Instagram handle in the signed-in browser. Check the profile and any scheduled posts for either the corresponding image or caption. Stop on duplicates, a conflict with an owner post, another scheduled demo in the same slot, a different handle, a pending receipt or uncertainty.
2. Check the short URL in the caption opens the editor, with the corresponding campaign in the URL. Never submit a real record.
3. Run python3 scripts/seller_queue.py --account the.gecko.garden to check the asset. Use the same command with --reserve immediately before uploading. A dry run never reserves. A nonzero exit always stops the run.
4. Use only the returned file and caption. Keep the original 4:5 layout. Check the entire image and caption in the Instagram feed preview. Confirm the handle and turn off cross-posting. If anything differs, stop. Share once within the slot and verify the post and caption on the profile.
5. Append the verified permalink and time to the local receipt as JSON fields and change its state to published. On uncertainty leave the reservation in place, report privately and never retry automatically. Never transfer the receipt store to another checkout mid-pilot.

## Readout

The December 20 review verified the product actions in the live editor. Both designs explicitly use a fictional gargoyle. Copy reply writes text for a person to paste. Download PNG produces an image to print. The short links route to the same editor with separate via and utm_campaign values. Sales and the identities of buyers cannot be inferred from those events. Compare visits to first outputs, later-day outputs and subsequent paid conversions where measurable. The two posting days are different, so judge the randomized headline separately from the Instagram traffic source.

Run python3 scripts/test_seller_queue.py before changing the queue. Tests use throwaway receipts.
