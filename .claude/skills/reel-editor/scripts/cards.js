#!/usr/bin/env node
/* Render an animated HTML card to video, frame by frame, with Playwright.

   node cards.js --spec card.json --out seg.mp4            video, exact length
   node cards.js --spec card.json --out card.png --still   one frame (default: the last)
   node cards.js --spec card.json --out over.mov --alpha   transparent overlay (qtrle)

   card.json: { template, data, brand, duration, cues, captions, base, draft }
   Every frame is a screenshot at an exact animation time, so the result does not
   depend on how fast this machine is. Once all animations have ended the last
   frame is held instead of re-shot. */
const { chromium } = require('playwright');
const fs = require('fs');
const os = require('os');
const path = require('path');
const { spawnSync } = require('child_process');

const arg = (name, dflt) => { const i = process.argv.indexOf('--' + name); return i < 0 ? dflt : (process.argv[i + 1] && !process.argv[i + 1].startsWith('--') ? process.argv[i + 1] : true); };
const specPath = arg('spec'); const out = arg('out');
if (!specPath || !out) { console.error('usage: cards.js --spec card.json --out file [--still] [--alpha] [--at seconds] [--report file.json]'); process.exit(2); }
const FPS = +arg('fps', 30), W = 1080, H = 1920;
const spec = JSON.parse(fs.readFileSync(specPath, 'utf8'));
const still = !!arg('still'), alpha = !!arg('alpha');
const duration = +(spec.duration || 4);
if (!spec.base) spec.base = 'file://' + path.resolve(path.dirname(specPath)) + '/';
if (alpha) spec.alpha = true;

(async () => {
  const browser = await chromium.launch(process.env.CHROME_PATH ? { executablePath: process.env.CHROME_PATH } : {});
  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
  await page.addInitScript(s => { window.CARD = s; }, spec);
  const errors = [];
  page.on('pageerror', e => errors.push(String(e)));
  page.on('requestfailed', r => errors.push('could not load ' + r.url()));
  await page.goto('file://' + path.resolve(__dirname, '..', 'templates', 'card.html'));
  await page.evaluate(() => window.__ready);
  // wait for background images
  await page.evaluate(() => Promise.all([...document.querySelectorAll('.photo')].map(n => new Promise(res => {
    const m = /url\("?([^")]+)"?\)/.exec(n.style.backgroundImage); if (!m) return res();
    const i = new Image(); i.onload = i.onerror = res; i.src = m[1]; }))));
  await page.evaluate(() => Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; }))));
  if (errors.length) { console.error('card errors:\n  ' + errors.join('\n  ')); process.exit(1); }
  if (await page.evaluate(() => window.__overflow)) console.error('WARNING: card text does not fit its area even after shrinking: ' + specPath);

  const animEnd = await page.evaluate(() => { const as = document.getAnimations(); as.forEach(a => a.pause());
    return Math.max(0, ...as.map(a => a.effect.getComputedTiming().endTime)); });
  const seek = t => page.evaluate(ms => document.getAnimations().forEach(a => { a.currentTime = ms; }), t * 1000);
  const shot = file => page.screenshot({ path: file, type: alpha || still ? 'png' : 'jpeg', ...(alpha || still ? {} : { quality: 93 }), omitBackground: alpha });

  if (arg('report')) fs.writeFileSync(arg('report'), JSON.stringify(await page.evaluate(() => window.__report()), null, 2));

  if (still) {
    await seek(arg('at') !== undefined ? +arg('at') : Math.min(duration, isFinite(animEnd) ? animEnd / 1000 + 0.01 : duration));
    await shot(out);
    await browser.close();
    return;
  }

  const total = Math.max(1, Math.round(duration * FPS));
  const moving = Math.min(total, isFinite(animEnd) ? Math.ceil(animEnd / 1000 * FPS) + 1 : total);
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'card-'));
  const ext = alpha ? 'png' : 'jpg';
  for (let f = 0; f < moving; f++) {
    await seek(f / FPS);
    await shot(path.join(tmp, String(f).padStart(5, '0') + '.' + ext));
  }
  await browser.close();
  const hold = (total - moving) / FPS;
  const vf = `tpad=stop_mode=clone:stop_duration=${(hold + 0.5).toFixed(3)},fps=${FPS}`;
  const codec = alpha ? ['-c:v', 'qtrle', '-pix_fmt', 'argb'] : ['-c:v', 'libx264', '-preset', 'fast', '-crf', '14', '-pix_fmt', 'yuv420p'];
  const r = spawnSync('ffmpeg', ['-hide_banner', '-loglevel', 'error', '-y', '-framerate', String(FPS), '-i', path.join(tmp, '%05d.' + ext),
    '-vf', vf, '-frames:v', String(total), ...codec, out], { encoding: 'utf8' });
  fs.rmSync(tmp, { recursive: true, force: true });
  if (r.status !== 0) { console.error(r.stderr); process.exit(1); }
  console.log(`${path.basename(out)}: ${total} frames (${moving} drawn, rest held)`);
})().catch(e => { console.error(e); process.exit(1); });
