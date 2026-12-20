// 慢速 4G＋CPU 4 倍降速、冷快取下量 FCP／LCP／CLS／長任務／傳輸量
// node perf.mjs <base> <runs> <width> path...
import { spawn } from 'node:child_process';
const [base, runsS, widthS, ...paths] = process.argv.slice(2);
const runs = +runsS, width = +widthS, height = width < 768 ? 844 : 900;
const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', PORT = 9334;
const chrome = spawn(CHROME, ['--headless=new', `--remote-debugging-port=${PORT}`, '--user-data-dir=/tmp/acc009-chrome', 'about:blank'], { stdio: 'ignore' });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
for (let i = 0; i < 50; i++) { try { await fetch(`http://127.0.0.1:${PORT}/json/version`); break; } catch { await sleep(200); } }
const tab = await (await fetch(`http://127.0.0.1:${PORT}/json/new?about:blank`, { method: 'PUT' })).json();
const ws = new WebSocket(tab.webSocketDebuggerUrl); await new Promise((r) => ws.addEventListener('open', r));
let id = 0; const pending = new Map(); let bytes = 0, reqs = 0;
ws.addEventListener('message', (e) => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } else if (m.method === 'Network.loadingFinished') { bytes += m.params.encodedDataLength; reqs++; } });
const send = (method, params = {}) => new Promise((r) => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async (x) => (await send('Runtime.evaluate', { expression: x, awaitPromise: true, returnByValue: true })).result?.result?.value;
await send('Page.enable'); await send('Runtime.enable'); await send('Network.enable');
await send('Emulation.setDeviceMetricsOverride', { width, height, deviceScaleFactor: width < 768 ? 2 : 1, mobile: width < 768 });
await send('Network.emulateNetworkConditions', { offline: false, latency: 562.5, downloadThroughput: 180 * 1024, uploadThroughput: 84.375 * 1024 });
await send('Emulation.setCPUThrottlingRate', { rate: 4 });
await send('Page.addScriptToEvaluateOnNewDocument', { source: `window.__p={lcp:0,cls:0,tbt:0,el:''};
new PerformanceObserver(l=>{for(const e of l.getEntries()){__p.lcp=e.startTime;__p.el=(e.element&&(e.element.tagName+'.'+(e.element.className||'').toString().slice(0,30)))||e.url.slice(-40)}}).observe({type:'largest-contentful-paint',buffered:true});
__p.shifts=[];new PerformanceObserver(l=>{for(const e of l.getEntries()) if(!e.hadRecentInput){__p.cls+=e.value;__p.shifts.push({t:Math.round(e.startTime),v:+e.value.toFixed(3),src:(e.sources||[]).map(s=>{const n=s.node;const d=n&&n.nodeType===1?n:n&&n.parentElement;return (d?d.tagName+'.'+(d.className||'').toString().slice(0,40):'?')+' '+Math.round(s.previousRect.y)+'→'+Math.round(s.currentRect.y)+' h'+Math.round(s.previousRect.height)+'→'+Math.round(s.currentRect.height)})})}}).observe({type:'layout-shift',buffered:true});
new PerformanceObserver(l=>{for(const e of l.getEntries()) __p.tbt+=Math.max(0,e.duration-50)}).observe({type:'longtask',buffered:true});` });
const med = (a) => a.slice().sort((x, y) => x - y)[Math.floor(a.length / 2)];
for (const p of paths) {
  const R = [];
  for (let k = 0; k < runs; k++) {
    await send('Network.clearBrowserCache'); await send('Network.clearBrowserCookies'); bytes = 0; reqs = 0;
    await send('Page.navigate', { url: 'about:blank' }); await sleep(300);
    const t0 = Date.now(); await send('Page.navigate', { url: base + p });
    for (let i = 0; i < 600; i++) { await sleep(100); if ((await ev('document.readyState')) === 'complete') break; }
    const load = Date.now() - t0; await sleep(3000);
    const m = await ev(`({...__p, img: performance.getEntriesByType('resource').filter(r=>/\\/_next\\/image|offerings/.test(r.name)).slice(0,4).map(r=>({n:decodeURIComponent(r.name).slice(-60),start:Math.round(r.startTime),end:Math.round(r.responseEnd),kb:Math.round(r.transferSize/1024)})), lcpUrl: (performance.getEntriesByType('largest-contentful-paint').slice(-1)[0]||{}).url, fcp: (performance.getEntriesByName('first-contentful-paint')[0]||{}).startTime||0})`);
    R.push({ ...m, load, kb: Math.round(bytes / 1024), reqs });
  }
  const pick = (k) => med(R.map((r) => r[k]));
  if (process.env.DIAG) console.log(JSON.stringify(R[0].shifts), JSON.stringify(R[0].img), R[0].lcpUrl);
  console.log(JSON.stringify({ path: p, width, fcp: Math.round(pick('fcp')), lcp: Math.round(pick('lcp')), cls: +pick('cls').toFixed(3), tbt: Math.round(pick('tbt')), load: pick('load'), kb: pick('kb'), reqs: pick('reqs'), lcpEl: R[0].el }));
}
chrome.kill(); process.exit(0);
