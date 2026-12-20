// 讀屏器視角：用 CDP Accessibility 樹檢查地標、標題順序、無名稱控制項、單選群組、對話框
// node ax.mjs <base> <width> path...
import { spawn } from 'node:child_process';
import fs from 'node:fs';
const [base, widthS, ...paths] = process.argv.slice(2); const width = +widthS;
const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', PORT = 9335;
const chrome = spawn(CHROME, ['--headless=new', `--remote-debugging-port=${PORT}`, '--user-data-dir=/tmp/acc009-chrome', 'about:blank'], { stdio: 'ignore' });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
for (let i = 0; i < 50; i++) { try { await fetch(`http://127.0.0.1:${PORT}/json/version`); break; } catch { await sleep(200); } }
const tab = await (await fetch(`http://127.0.0.1:${PORT}/json/new?about:blank`, { method: 'PUT' })).json();
const ws = new WebSocket(tab.webSocketDebuggerUrl); await new Promise((r) => ws.addEventListener('open', r));
let id = 0; const pending = new Map();
ws.addEventListener('message', (e) => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } });
const send = (method, params = {}) => new Promise((r) => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async (x) => (await send('Runtime.evaluate', { expression: x, awaitPromise: true, returnByValue: true })).result?.result?.value;
await send('Page.enable'); await send('Runtime.enable'); await send('Accessibility.enable');
await send('Emulation.setDeviceMetricsOverride', { width, height: width < 768 ? 844 : 900, deviceScaleFactor: 1, mobile: width < 768 });
const out = {};
for (const p of paths) {
  await send('Page.navigate', { url: base + p });
  for (let i = 0; i < 100; i++) { await sleep(100); if ((await ev('document.readyState')) === 'complete') break; }
  await sleep(2500);
  const { nodes } = (await send('Accessibility.getFullAXTree')).result;
  const byId = new Map(nodes.map((n) => [n.nodeId, n]));
  const V = (n, k) => n[k]?.value;
  const prop = (n, k) => n.properties?.find((x) => x.name === k)?.value?.value;
  // 依樹的前序走訪＝讀屏器的閱讀順序
  const order = []; const root = nodes.find((n) => !n.parentId);
  const walk = (n, hidden) => { if (!n) return; const h = hidden || n.ignored; if (!h) order.push(n); (n.childIds || []).forEach((c) => walk(byId.get(c), h && n.ignored ? false : false)); };
  walk(root, false);
  const vis = order.filter((n) => !n.ignored);
  const role = (n) => V(n, 'role');
  const name = (n) => (V(n, 'name') || '').replace(/\s+/g, ' ').trim();
  const landmarks = vis.filter((n) => ['banner', 'navigation', 'main', 'contentinfo', 'complementary', 'region', 'form', 'search'].includes(role(n))).map((n) => `${role(n)}${name(n) ? '「' + name(n).slice(0, 16) + '」' : ''}`);
  const headings = vis.filter((n) => role(n) === 'heading').map((n) => [prop(n, 'level'), name(n).slice(0, 28)]);
  const jumps = []; let prev = 0; for (const [l, t] of headings) { if (prev && l > prev + 1) jumps.push(`h${prev}→h${l}「${t}」`); prev = l; }
  const ctrl = ['button', 'link', 'radio', 'checkbox', 'combobox', 'spinbutton', 'textbox', 'tab', 'menuitem', 'DisclosureTriangle'];
  const unnamed = vis.filter((n) => ctrl.includes(role(n)) && !name(n)).map((n) => role(n));
  const radios = vis.filter((n) => role(n) === 'radio');
  const groups = vis.filter((n) => role(n) === 'radiogroup' || role(n) === 'group').map((n) => name(n).slice(0, 20));
  const imgs = vis.filter((n) => role(n) === 'image' && !name(n)).length;
  const dialogs = vis.filter((n) => role(n) === 'dialog').map((n) => name(n));
  const dom = await ev(`(() => ({ lang: document.documentElement.lang, h1: document.querySelectorAll('h1').length, skip: !!document.querySelector('a[href="#main"],a[href="#content"],a.skip-link,[class*=skip]'), dialogEl: [...document.querySelectorAll('[role=dialog],dialog')].map(d=>({role:d.getAttribute('role')||d.tagName,modal:d.getAttribute('aria-modal'),label:d.getAttribute('aria-label')||d.getAttribute('aria-labelledby')})), radiosInFieldset: [...document.querySelectorAll('input[type=radio]')].filter(r=>r.closest('fieldset,[role=radiogroup]')).length, radios: document.querySelectorAll('input[type=radio]').length, svgsUnhidden: [...document.querySelectorAll('.dir-e svg:not([aria-hidden=true])')].filter(s=>!s.closest('[aria-hidden=true]') && !s.getAttribute('role') && !s.querySelector('title')).length, liveRegions: [...document.querySelectorAll('[aria-live]')].map(e=>e.getAttribute('aria-live')+':'+(e.className||'').toString().slice(0,20)) }))()`);
  out[p] = { landmarks, headingCount: headings.length, headings: headings.slice(0, 40).map(([l, t]) => `h${l} ${t}`), jumps, unnamed, radios: radios.length, radioNames: radios.slice(0, 12).map(name), groups, unnamedImages: imgs, dialogs, readingStart: vis.filter((n) => ['StaticText', 'heading', 'link', 'button'].includes(role(n))).slice(0, 25).map((n) => `${role(n)}:${name(n).slice(0, 18)}`), dom };
}
fs.writeFileSync(`./ax-${width}.json`, JSON.stringify(out, null, 1));
for (const [p, r] of Object.entries(out)) console.log(p, JSON.stringify({ landmarks: r.landmarks, headings: r.headingCount, jumps: r.jumps, unnamed: r.unnamed, radios: r.radios, groups: r.groups, unnamedImages: r.unnamedImages, dom: r.dom }));
chrome.kill(); process.exit(0);
