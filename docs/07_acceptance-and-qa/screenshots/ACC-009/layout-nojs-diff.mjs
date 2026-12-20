import { spawn } from 'node:child_process';
const url = process.argv[2];
const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', PORT = 9336;
const chrome = spawn(CHROME, ['--headless=new', `--remote-debugging-port=${PORT}`, '--user-data-dir=/tmp/acc009-chrome', 'about:blank'], { stdio: 'ignore' });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
for (let i = 0; i < 50; i++) { try { await fetch(`http://127.0.0.1:${PORT}/json/version`); break; } catch { await sleep(200); } }
const tab = await (await fetch(`http://127.0.0.1:${PORT}/json/new?about:blank`, { method: 'PUT' })).json();
const ws = new WebSocket(tab.webSocketDebuggerUrl); await new Promise((r) => ws.addEventListener('open', r));
let id = 0; const pending = new Map();
ws.addEventListener('message', (e) => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } });
const send = (method, params = {}) => new Promise((r) => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async (x) => (await send('Runtime.evaluate', { expression: x, returnByValue: true })).result?.result?.value;
await send('Page.enable'); await send('Runtime.enable');
await send('Emulation.setDeviceMetricsOverride', { width: 390, height: 844, deviceScaleFactor: 1, mobile: true });
const SNAP = `(() => { const out = []; const root = document.querySelector('.e-cover') || document.querySelector('.dir-e');
  const walk = (el, d) => { if (d > 3) return; for (const c of el.children) { const r = c.getBoundingClientRect(); const cs = getComputedStyle(c); out.push('  '.repeat(d) + c.tagName.toLowerCase() + '.' + (c.className||'').toString().replace(/\\s+/g,'.').slice(0,40) + ' y' + Math.round(r.top+scrollY) + ' h' + Math.round(r.height) + (cs.display==='none'?' NONE':'') + (c.hidden?' HIDDEN':'')); walk(c, d+1); } };
  walk(root, 0); return { cls: document.querySelector('.dir-e').className, lines: out }; })()`;
const res = {};
for (const js of [false, true]) {
  await send('Emulation.setScriptExecutionDisabled', { value: !js });
  await send('Page.navigate', { url }); await sleep(4000);
  res[js] = await ev(SNAP);
}
console.log('NOJS class:', res.false.cls, '| JS class:', res.true.cls);
const a = res.false.lines, b = res.true.lines;
for (let i = 0; i < Math.max(a.length, b.length); i++) if (a[i] !== b[i]) console.log('-', a[i] ?? '', '\n+', b[i] ?? '');
chrome.kill(); process.exit(0);
