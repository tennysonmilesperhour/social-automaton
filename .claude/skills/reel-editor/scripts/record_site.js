#!/usr/bin/env node
/* Record a real, public web page as a 1080x1920 clip with scripted steps.

   node record_site.js --steps steps.json --out rec.mp4

   steps.json:
   { "url": "https://example.com/page",
     "viewport": [360, 640],          optional. 360x640 at 3x = 1080x1920; text reads big.
     "hide": [".cookie-banner"],      optional CSS selectors to hide
     "steps": [
       { "do": "hold", "s": 1.2 },                         still page for s seconds
       { "do": "scroll", "to": 900, "s": 2.0 },            eased scroll to a y position
       { "do": "scroll", "to": "#prices", "s": 2.0, "offset": -80 },   or to an element
       { "do": "tap", "selector": "text=Open the calculator", "s": 0.8 }, shows a tap ring, clicks, records s
       { "do": "select", "selector": "select >> nth=0", "value": "Het", "s": 0.8 },
       { "do": "type", "selector": "input", "text": "lilly", "s": 1.0 },
       { "do": "live", "s": 2.0 },                         record the page as it moves by itself
       { "do": "goto", "url": "https://example.com/other" },
       { "do": "wait", "ms": 800 }                         wait without recording
     ] }

   Signed out only: this shows what a new visitor sees. Never record a signed-in
   screen that holds private or internal data. */
const { chromium } = require('playwright');
const fs = require('fs');
const os = require('os');
const path = require('path');
const { spawnSync } = require('child_process');

const arg = (name, dflt) => { const i = process.argv.indexOf('--' + name); return i < 0 ? dflt : process.argv[i + 1]; };
const stepsPath = arg('steps'), out = arg('out');
if (!stepsPath || !out) { console.error('usage: record_site.js --steps steps.json --out rec.mp4'); process.exit(2); }
const cfg = JSON.parse(fs.readFileSync(stepsPath, 'utf8'));
const FPS = 30;
const [vw, vh] = cfg.viewport || [360, 640];
const scale = 1080 / vw;
if (Math.abs(vh * scale - 1920) > 2) { console.error('viewport must be 9:16 (for example 360x640 or 432x768)'); process.exit(2); }

(async () => {
  const browser = await chromium.launch(process.env.CHROME_PATH ? { executablePath: process.env.CHROME_PATH } : {});
  const ctx = await browser.newContext({ viewport: { width: vw, height: vh }, deviceScaleFactor: scale, isMobile: true, hasTouch: true,
    userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1' });
  const page = await ctx.newPage();
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'rec-'));
  let n = 0;
  const frame = async () => { await page.screenshot({ path: path.join(tmp, String(n++).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 92 }); };
  const repeat = k => { const last = path.join(tmp, String(n - 1).padStart(5, '0') + '.jpg'); for (let i = 0; i < k; i++) fs.copyFileSync(last, path.join(tmp, String(n++).padStart(5, '0') + '.jpg')); };
  const prep = async () => {
    await page.addStyleTag({ content: `html{scroll-behavior:auto!important} ::-webkit-scrollbar{display:none} ${(cfg.hide || []).map(s => s + '{display:none!important}').join(' ')}
      #__tap{position:fixed;width:56px;height:56px;margin:-28px 0 0 -28px;border-radius:50%;background:rgba(255,255,255,.35);border:3px solid rgba(255,255,255,.9);box-shadow:0 0 0 2px rgba(0,0,0,.25);z-index:2147483647;pointer-events:none;display:none}` });
    await page.evaluate(() => { if (!document.getElementById('__tap')) { const d = document.createElement('div'); d.id = '__tap'; document.body.appendChild(d); } });
  };
  const go = async url => { await page.goto(url, { waitUntil: 'networkidle', timeout: 60000 }).catch(() => {}); await page.waitForTimeout(1200); await prep(); };
  const ease = x => x < .5 ? 2 * x * x : 1 - Math.pow(-2 * x + 2, 2) / 2;

  await go(cfg.url);
  for (const s of cfg.steps || []) {
    const frames = Math.max(1, Math.round((s.s || 0) * FPS));
    if (s.do !== 'wait' && s.do !== 'goto') console.log(`  ${(n / FPS).toFixed(2)}s  ${s.do} ${s.selector || s.to || ''}`.trimEnd());
    if (s.do === 'goto') await go(s.url);
    else if (s.do === 'wait') await page.waitForTimeout(s.ms || 500);
    else if (s.do === 'hold') { await frame(); repeat(frames - 1); }
    else if (s.do === 'live') { const t0 = Date.now(); const shots = []; while (Date.now() - t0 < s.s * 1000) { await frame(); shots.push(Date.now() - t0); }
      // retime the irregular live shots onto an even 30 fps grid
      const base = n - shots.length; const files = shots.map((_, i) => fs.readFileSync(path.join(tmp, String(base + i).padStart(5, '0') + '.jpg')));
      n = base; for (let f = 0; f < frames; f++) { const t = f / FPS * 1000; let k = 0; while (k + 1 < shots.length && shots[k + 1] <= t) k++; fs.writeFileSync(path.join(tmp, String(n++).padStart(5, '0') + '.jpg'), files[k]); } }
    else if (s.do === 'scroll') {
      const from = await page.evaluate(() => window.scrollY);
      let to = s.to;
      if (typeof to === 'string') { const loc = page.locator(to).first(); await loc.waitFor({ timeout: 10000 }); to = from + (await loc.boundingBox()).y + (s.offset || -60); }
      const max = await page.evaluate(() => document.documentElement.scrollHeight - innerHeight);
      to = Math.max(0, Math.min(max, to));
      for (let f = 1; f <= frames; f++) { await page.evaluate(y => window.scrollTo(0, y), from + (to - from) * ease(f / frames)); await frame(); }
    } else if (s.do === 'tap' || s.do === 'select' || s.do === 'type') {
      const loc = page.locator(s.selector).first();
      await loc.waitFor({ timeout: 10000 });
      await loc.scrollIntoViewIfNeeded();
      const b = await loc.boundingBox();
      await page.evaluate(([x, y]) => { const d = document.getElementById('__tap'); d.style.left = x + 'px'; d.style.top = y + 'px'; d.style.display = 'block'; }, [b.x + b.width / 2, b.y + b.height / 2]);
      await frame(); repeat(5);
      await page.evaluate(() => { document.getElementById('__tap').style.display = 'none'; });
      if (s.do === 'tap') { await loc.click(); await page.waitForTimeout(s.settle || 500); await prep().catch(() => {}); await frame(); repeat(Math.max(0, frames - 7)); }
      else if (s.do === 'select') { await loc.selectOption(s.value !== undefined ? s.value : { label: s.label }); await page.waitForTimeout(s.settle || 400); await frame(); repeat(Math.max(0, frames - 7)); }
      else { await loc.click(); const per = Math.max(1, (frames - 6) / Math.max(1, s.text.length)); let due = 0; for (const ch of s.text) { await page.keyboard.type(ch); due += per; const k = Math.max(1, Math.round(due)); due -= k; await frame(); repeat(k - 1); } }
    } else { console.error('unknown step: ' + JSON.stringify(s)); process.exit(2); }
  }
  await browser.close();
  if (!n) { console.error('nothing was recorded: add a hold, scroll or live step'); process.exit(1); }
  const r = spawnSync('ffmpeg', ['-hide_banner', '-loglevel', 'error', '-y', '-framerate', String(FPS), '-i', path.join(tmp, '%05d.jpg'),
    '-vf', 'scale=1080:1920:flags=lanczos', '-c:v', 'libx264', '-preset', 'fast', '-crf', '14', '-pix_fmt', 'yuv420p', out], { encoding: 'utf8' });
  fs.rmSync(tmp, { recursive: true, force: true });
  if (r.status !== 0) { console.error(r.stderr); process.exit(1); }
  console.log(`${path.basename(out)}: ${(n / FPS).toFixed(2)}s from ${cfg.url}`);
})().catch(e => { console.error(e); process.exit(1); });
