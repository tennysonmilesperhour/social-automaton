# Cover rules

The cover comes first. Every plan opens with a `cover:` line, and every reel ships `<id>-cover.png`. Frame 0 of the video is the cover, with the hook words whole (no word-by-word reveal of the first line).

Translated for reels from MrBeast's 2024 production handbook and his team's talks on thumbnails:

1. **Show the most extreme true thing, real and filling the frame.** A real gecko, a real screen, a real result. Not a logo, not a stock mood.
2. **Aim for one reaction:** "How?", "What?" or "Is that real?".
3. **2 to 5 big words** that carry the number or the question.
4. **Keep everything inside y 285 to 1635** of the 1080x1920 frame. That is YouTube's home crop, and it survives the Instagram and TikTok grids.
5. **It must read when shrunk to 135 px wide.** Open `build/cover-135.png` and look.
6. **One consistent look per account**: the brand file's colours and type, same placement.

`reel-editor/scripts/cover.py` enforces 3, 4 and the type size for 5. Rules 1, 2 and 6 are yours to judge by looking.

## Per account

**Geck Inspect:** dark background, white heavy type with one phrase in light blue, small mint kicker line above. Best picture: one real gecko, sharp, close, filling the frame, with the trait the reel is about visible. Second best: the real app screen that shows the surprising number, blurred slightly if words sit over text. Until the photo library exists, covers use real screens.

## What covers are for

They fix how the profile grid looks: no stray caption words, one look. We have no measurement showing covers lift views on short video. Judge them by follows and site visits, and keep them for the grid and the brand.
