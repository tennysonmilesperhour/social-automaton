# Known traps

One line each: what went wrong, and what to do. Add a row after every reel that teaches something. Rows marked (doc) come from the system we copied; the rest happened here.

| Trap | What to do |
|---|---|
| Captions covered the row the line was about (first reel: the "Super Lilly White 25%" row sat behind the caption band). | Frame the subject above y 1200. In a recording, scroll with an `offset` that puts the row in the upper half. |
| A recording kept scrolling while the line was still being spoken, so the line ended on nothing. | Hold longer than the line needs. A clip that runs out holds its last frame, which is safe. A clip that moves on is not. |
| A number card waited for its cue word, which came at the end of the line. The card sat half empty for four seconds. | Cue a value only when its word comes early in the line. Otherwise show it at once. |
| Cover words over a screenshot: text on top of text. | Use a real photo. If it must be a screenshot, set `"blur": 5` on the cover. |
| The end card address was tiny on one line. | One path segment only. The card splits it at the slash onto two lines. |
| Playwright selectors like `text=/^CRITICAL/` or `h2:has-text(...)` timed out on a React page. | Start with plain `text=...` and check the recording's step times printed by record_site.js. |
| The placeholder voice ran slower than a real voice. | Timings are estimates until the real voice is made. Recheck every shot length after voice.py runs with a key. |
| (doc) The voice made "New Mexicans get in free" sound like "your Mexicans get in free". | Never put a nationality word next to a place name. Say "New Mexico residents". Read `build/spoken.txt` aloud in your head. |
| (doc) One slurred word flips a line: "can" and "can't", numbers next to "to" or "for". | Rewrite the line: "cannot", "between 2 and 4", "up to four dollars". |
| (doc) A generated clip said "oh my gosh it's boiling over!" under the narration. | Clip audio is always dropped by compose.py. Never add it back. |
| (doc) AI-drawn product (trading cards) came out as fakes. | Real photos, footage and screens only for the product. For this account that means real geckos and the real app. |
| (doc) "Not counting two mispriced listings" told viewers our data had errors. | A wrong number stops the reel. Hold it, tell the human the bad value, build a replacement in the same sitting. |
| (doc) A 142,000-view reel sent 0 visits: it only had a watermark. | Voice and end card say the short address, the caption has the deep link, the Page's first comment has the tagged link. |
| (doc) A 12-frame contact sheet missed real mistakes. | Read every sheet page and the strip, every line against its frames. |
| (doc) TikTok uploads sometimes sit at 0 views. | Check at 12 hours, re-upload once. |
| `with_timestamps` plus xAI's own `replace` map returns timings for the replaced text. | voice.py applies pronunciations itself before sending, and maps timings back to the written words. Do not pass `replace`. |
