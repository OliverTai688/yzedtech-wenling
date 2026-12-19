// 極簡 CDP 工具：啟動 headless Chrome，逐頁量測文字密度、截圖（整頁或指定高度）
// node cdp.mjs <jobs.json>
//   jobs: [{url, out?, width, height?, full?, measure?, wait?, scrollTo?}]
import { spawn } from 'node:child_process';
import fs from 'node:fs';

const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const PORT = 9333;
const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const chrome = spawn(CHROME, ['--headless=new', `--remote-debugging-port=${PORT}`, '--hide-scrollbars', '--force-device-scale-factor=1',
  '--user-data-dir=/private/tmp/claude-501/s/012959542033/scratchpad/v3/chrome-profile', 'about:blank'], { stdio: 'ignore' });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
let ver;
for (let i = 0; i < 50; i++) { try { ver = await (await fetch(`http://127.0.0.1:${PORT}/json/version`)).json(); break; } catch { await sleep(200); } }
const tab = await (await fetch(`http://127.0.0.1:${PORT}/json/new?about:blank`, { method: 'PUT' })).json();
const ws = new WebSocket(tab.webSocketDebuggerUrl);
await new Promise((r) => ws.addEventListener('open', r));
let id = 0; const pending = new Map(); const events = [];
ws.addEventListener('message', (e) => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } else events.push(m); });
const send = (method, params = {}) => new Promise((r) => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
const evalJs = async (expr) => (await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true })).result?.result?.value;
await send('Page.enable'); await send('Runtime.enable');

const MEASURE = `(() => {
  const vh = innerHeight, H = document.documentElement.scrollHeight;
  const main = document.querySelector('main') || document.body;
  // 可見文字節點（排除 display:none、收合內容）
  const walker = document.createTreeWalker(main, NodeFilter.SHOW_TEXT);
  const buckets = new Array(Math.ceil(H / vh) + 1).fill(0);
  let total = 0, longParas = 0;
  while (walker.nextNode()) {
    const n = walker.currentNode; const t = n.textContent.replace(/\\s+/g, '');
    if (!t) continue;
    const el = n.parentElement; if (!el || !el.checkVisibility || !el.checkVisibility({ checkOpacity: false, checkVisibilityCSS: true })) continue;
    const r = el.getBoundingClientRect(); if (r.width === 0 || r.height === 0) continue;
    total += t.length; const y = r.top + scrollY; buckets[Math.min(buckets.length - 1, Math.max(0, Math.floor(y / vh)))] += t.length;
  }
  main.querySelectorAll('p, li, dd, blockquote').forEach((p) => { const t = p.innerText.replace(/\\s+/g, ''); if (t.length >= 80 && p.checkVisibility()) longParas++; });
  const hidden = [...main.querySelectorAll('details:not([open]), [hidden], [aria-hidden=true]')].reduce((a, e) => a + e.textContent.replace(/\\s+/g, '').length, 0);
  return { screens: +(H / vh).toFixed(1), visibleChars: total, maxPerScreen: Math.max(...buckets), longParas, hiddenChars: hidden,
           h1: (document.querySelector('h1')?.innerText || '').slice(0, 40), sections: main.querySelectorAll('section').length };
})()`;

const results = [];
for (const j of jobs) {
  const width = j.width || 1440, height = j.height || 900;
  await send('Emulation.setDeviceMetricsOverride', { width, height, deviceScaleFactor: 1, mobile: width < 768 });
  if (j.reducedMotion) await send('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-reduced-motion', value: 'reduce' }] });
  await send('Page.navigate', { url: j.url });
  for (let i = 0; i < 100; i++) { await sleep(100); if ((await evalJs('document.readyState')) === 'complete') break; }
  await sleep(j.wait ?? 1200);
  // 讓 lazy／進場動畫觸發：慢慢捲到底再回頂端
  if (j.full || j.measure) {
    const H = await evalJs('document.documentElement.scrollHeight');
    for (let y = 0; y < H; y += Math.round(height * 0.8)) { await evalJs(`scrollTo(0, ${y})`); await sleep(120); }
    await evalJs('scrollTo(0, 0)'); await sleep(500);
  }
  if (j.eval) { await evalJs(j.eval); await sleep(800); }
  if (j.scrollTo != null) { await evalJs(`scrollTo(0, ${j.scrollTo})`); await sleep(j.settle ?? 900); }
  const r = { url: j.url, width };
  if (j.measure) Object.assign(r, await evalJs(MEASURE));
  if (j.find) r.find = await evalJs(`(() => { const t = ${JSON.stringify(j.find)}; const w = document.createTreeWalker(document.querySelector('main') || document.body, NodeFilter.SHOW_TEXT); let el = null; while (w.nextNode()) { const n = w.currentNode; if (n.nodeValue.includes(t) && n.parentElement.checkVisibility() && n.parentElement.getBoundingClientRect().height > 0) { el = n.parentElement; break; } } return el ? +((el.getBoundingClientRect().top + scrollY) / innerHeight).toFixed(2) : null; })()`);
  if (j.slices) {
    const H = Math.min(await evalJs('document.documentElement.scrollHeight'), j.maxHeight || 16000);
    await send('Emulation.setDeviceMetricsOverride', { width, height: H, deviceScaleFactor: 1, mobile: width < 768 });
    await sleep(700);
    r.parts = [];
    const n = Math.min(j.maxSlices || 99, Math.ceil(H / j.slices));
    for (let i = 0; i < n; i++) {
      const y = i * j.slices, h = Math.min(j.slices, H - y);
      if (h < 120) break;
      const shot = await send('Page.captureScreenshot', { format: 'jpeg', quality: 84, clip: { x: 0, y, width, height: h, scale: 1 }, captureBeyondViewport: true });
      const f = j.slicesOut.replace('%d', i); fs.writeFileSync(f, Buffer.from(shot.result.data, 'base64')); r.parts.push([f, width, h]);
    }
  }
  if (j.out) {
    let clip;
    if (j.full) {
      const H = Math.min(await evalJs('document.documentElement.scrollHeight'), j.maxHeight || 16000);
      await send('Emulation.setDeviceMetricsOverride', { width, height: H, deviceScaleFactor: 1, mobile: width < 768 });
      await sleep(600);
      clip = { x: 0, y: 0, width, height: H, scale: 1 };
    }
    const shot = await send('Page.captureScreenshot', { format: j.out.endsWith('.png') ? 'png' : 'jpeg', quality: 82, ...(clip ? { clip, captureBeyondViewport: true } : {}) });
    fs.writeFileSync(j.out, Buffer.from(shot.result.data, 'base64'));
    r.out = j.out;
  }
  results.push(r); console.log(JSON.stringify(r));
}
fs.writeFileSync(process.argv[3] || '/dev/null', JSON.stringify(results, null, 1));
ws.close(); chrome.kill();
