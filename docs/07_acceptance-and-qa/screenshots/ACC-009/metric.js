(async () => {
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  const R = {};
  const root = document.querySelector('.dir-e');
  const page = root ? root.dataset.page : null;
  R.page = page;
  const vh = innerHeight, vw = innerWidth;
  // G7: LCP 與第一屏圖片（尚未捲動）
  R.lcp = await new Promise((res) => { let v = null; try { new PerformanceObserver((l) => { const e = l.getEntries(); v = e[e.length - 1]; }).observe({ type: 'largest-contentful-paint', buffered: true }); } catch (e) {} setTimeout(() => res(v ? { t: Math.round(v.startTime), el: (v.element && (v.element.tagName + '.' + (v.element.className || '').toString().slice(0, 40))) || null } : null), 600); });
  const imgs = performance.getEntriesByType('resource').filter((e) => e.initiatorType === 'img' || /\.(webp|jpg|png|avif)/.test(e.name));
  R.firstImgs = imgs.filter((e) => /offerings|_next\/image/.test(e.name)).map((e) => ({ u: decodeURIComponent(e.name).replace(/^.*url=/, '').slice(0, 60), kb: Math.round((e.transferSize || e.encodedBodySize) / 1024) }));
  R.photoReqs = R.firstImgs.filter((x) => /keila/.test(x.u)).length;
  if (!root) return R;
  R.hydrated = Object.keys(root).some((k) => k.startsWith('__react'));
  R.cls = root.className;
  // G1 結構清單
  const n = (s) => root.querySelectorAll(s).length;
  R.struct = { buy: n('#buy'), trust: n('.e-trust'), ch: n('.e-ch'), cards: n('.e-card'), qa: n('.e-qa details'), mfold: n('details[data-mfold]'), tiles: n('.e-tile'), map: n('.e-map li'), bundles: n('.e-bundles li'), opts: n('.e-opt'), qty: n('.e-qty button, .e-ppl button'), wall: n('.e-wall li'), lb: n('dialog.e-lb'), sbar: n('.e-sbar'), mbar: n('.m-bar') };
  // G2 第一屏
  const top = (s) => { const el = root.querySelector(s); if (!el) return null; const r = el.getBoundingClientRect(); return r.height ? +((r.top + scrollY) / vh).toFixed(2) : null; };
  R.first = { price: top('.e-total .now') ?? top('.e-tile .pr') ?? top('.e-map .pr'), cta: top('#buy .e-cta') ?? top('.e-tile .btn') ?? top('.e-map .btn') };
  const mb = root.querySelector('.m-bar');
  if (mb) { const r = mb.getBoundingClientRect(); R.mbar = { visible: getComputedStyle(mb).display !== 'none' && r.bottom <= vh + 1 && r.top < vh, text: mb.innerText.replace(/\s+/g, ' ').trim() }; }
  // G6
  R.imgNoAlt = [...root.querySelectorAll('img')].filter((i) => !i.hasAttribute('alt')).length;
  R.overflowX = document.documentElement.scrollWidth - document.documentElement.clientWidth;
  R.btnNoName = [...root.querySelectorAll('button, a')].filter((b) => !(b.innerText.trim() || b.getAttribute('aria-label') || b.querySelector('img[alt]:not([alt=""])'))).map((b) => b.className).slice(0, 5);
  const radio = root.querySelector('.e-opt input');
  if (radio) { const cs = getComputedStyle(radio); R.radioFocusable = cs.display !== 'none' && cs.visibility !== 'hidden'; radio.focus(); R.radioFocus = document.activeElement === radio; }
  // G5
  R.tiersOnCards = [...root.querySelectorAll('.e-card .hd')].map((x) => x.textContent);
  R.disc = n('.e-disc');
  R.anims = (document.getAnimations ? document.getAnimations().length : -1);
  // G4 文字清單（主要內容＋購買列）
  const texts = new Set();
  const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  while (w.nextNode()) { const t = w.currentNode.nodeValue.replace(/\s+/g, ' ').trim(); if (t && !w.currentNode.parentElement.closest('svg, script, style')) texts.add(t); }
  root.querySelectorAll('img[alt], [aria-label]').forEach((e) => { const t = e.getAttribute('alt') || e.getAttribute('aria-label'); if (t) texts.add(t.trim()); });
  R.texts = [...texts];
  // G3 金額：逐一點選
  const read = () => ({ box: root.querySelector('.e-total .now')?.textContent, sbar: root.querySelector('.e-sbar .now')?.textContent, mbar: root.querySelector('.m-bar .now')?.textContent, sel: root.querySelector('.e-sbar .sel')?.textContent });
  R.prices = [];
  const more = root.querySelector('.e-optmore');
  if (more && !more.hidden) { more.click(); await sleep(50); }
  const opts = [...root.querySelectorAll('.e-opt input')], qs = [...root.querySelectorAll('.e-qty button, .e-ppl button')];
  for (let i = 0; i < opts.length; i++) for (let j = 0; j < qs.length; j++) {
    opts[i].click(); await sleep(20); qs[j].click(); await sleep(40);
    R.prices.push({ a: i, b: j, ...read(), gifts: [...root.querySelectorAll('.e-gifts li')].filter((l) => !l.hidden && !l.closest('ul').hidden).length, url: location.search });
  }
  // 回到單人（設計稿的歸零 bug）
  if (qs.length) { opts[0].click(); qs[1].click(); await sleep(30); qs[0].click(); await sleep(40); R.backToFirst = read().box; }
  // G9 量測：攔截導頁，讀 dataLayer
  window.dataLayer = [];
  addEventListener('click', (e) => e.preventDefault(), { capture: true, once: false });
  const links = [...root.querySelectorAll('a[data-offering]')];
  for (const a of links.slice(0, 6)) { a.click(); await sleep(10); }
  R.track = window.dataLayer.map((x) => ({ event: x.event, from: x.from, offering: x.offering, plan: x.plan, qty: x.qty }));
  // 燈箱：鍵盤
  const lbBtn = root.querySelector('[data-lb-set="t"], [data-lb-set="p"]');
  const dlg = root.querySelector('dialog.e-lb');
  if (lbBtn && dlg) {
    lbBtn.click(); await sleep(80);
    const a = { open: dlg.open, no: dlg.querySelector('.no').textContent, src: dlg.querySelector('img').getAttribute('src') };
    document.dispatchEvent(new KeyboardEvent('keydown', { key: 'ArrowRight', bubbles: true })); await sleep(50);
    a.afterRight = dlg.querySelector('.no').textContent;
    dlg.querySelector('.cls').click(); await sleep(50);
    a.closed = !dlg.open;
    const raw = root.querySelector('[data-lb-set="r"]');
    if (raw) { raw.click(); await sleep(80); a.rawDisc = dlg.querySelector('.disc').textContent; a.rawSrc = dlg.querySelector('img').getAttribute('src'); dlg.close(); }
    const v = root.querySelector('[data-lb-set="v"]');
    if (v) { v.click(); await sleep(80); a.wallNo = dlg.querySelector('.no').textContent; dlg.close(); }
    R.lightbox = a;
  }
  // 頂部精簡購買列：捲過購買框後出現
  if (root.querySelector('#buy')) { scrollTo(0, 2600); await sleep(600); R.showBar = root.classList.contains('show-bar'); R.chnav = root.querySelector('.e-chnav .no')?.textContent; scrollTo(0, 0); await sleep(300); }
  R.mfoldOpen = [...root.querySelectorAll('details[data-mfold]')].map((d) => d.open);
  return R;
})()
