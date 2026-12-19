// 捲動錄影：逐步捲動並截圖，之後用 ffmpeg 合成。node rec.mjs <url> <outdir> <from> <to> <step> [w] [h]
import { spawn } from 'node:child_process';
import fs from 'node:fs';
const [url, outdir, from, to, step, W = 1440, H = 900] = process.argv.slice(2);
const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', PORT = 9334;
const chrome = spawn(CHROME, ['--headless=new', `--remote-debugging-port=${PORT}`, '--hide-scrollbars', '--force-device-scale-factor=1', '--user-data-dir=/private/tmp/claude-501/s/012959542033/scratchpad/v3/chrome-profile2', 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
for (let i = 0; i < 50; i++) { try { await (await fetch(`http://127.0.0.1:${PORT}/json/version`)).json(); break; } catch { await sleep(200); } }
const tab = await (await fetch(`http://127.0.0.1:${PORT}/json/new?about:blank`, { method: 'PUT' })).json();
const ws = new WebSocket(tab.webSocketDebuggerUrl); await new Promise(r => ws.addEventListener('open', r));
let id = 0; const pending = new Map(); const errs = [];
ws.addEventListener('message', e => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } else if (m.method === 'Runtime.exceptionThrown') errs.push(m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text); });
const send = (method, params = {}) => new Promise(r => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async x => (await send('Runtime.evaluate', { expression: x, awaitPromise: true, returnByValue: true })).result?.result?.value;
await send('Page.enable'); await send('Runtime.enable');
await send('Emulation.setDeviceMetricsOverride', { width: +W, height: +H, deviceScaleFactor: 1, mobile: +W < 768 });
await send('Page.navigate', { url });
for (let i = 0; i < 100; i++) { await sleep(100); if ((await ev('document.readyState')) === 'complete') break; }
await sleep(1500);
fs.mkdirSync(outdir, { recursive: true });
let n = 0;
for (let y = +from; y <= +to; y += +step) {
  await ev(`scrollTo(0, ${y})`); await sleep(55);
  const s = await send('Page.captureScreenshot', { format: 'jpeg', quality: 80 });
  fs.writeFileSync(`${outdir}/${String(n++).padStart(4, '0')}.jpg`, Buffer.from(s.result.data, 'base64'));
}
console.log(JSON.stringify({ frames: n, errs, H: await ev('document.documentElement.scrollHeight') }));
ws.close(); chrome.kill();
