// 轉換量測：第一屏有沒有價格／預約按鈕／方案選擇，第一個價格與按鈕在第幾屏，全頁預約按鈕數，第一屏可見字數
(() => {
  const vh = innerHeight, root = document.querySelector('main') || document.body;
  const vis = el => { if (!el.checkVisibility || !el.checkVisibility({ checkOpacity: true, checkVisibilityCSS: true })) return false; const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
  const top = el => el.getBoundingClientRect().top + scrollY;
  const CTA = /^(立即預約|立即加入|報名|前往購買|點此前往|預約通道|線上報名通道)/;
  const ctas = [...document.querySelectorAll('a, button')].filter(a => vis(a) && CTA.test(a.innerText.trim()) && !a.closest('.site-head, header.site-head, nav'));
  const inFlow = ctas.filter(a => !a.closest('.m-bar, .e-sbar') && getComputedStyle(a).position !== 'fixed');
  const fixedBar = ctas.some(a => { for (let e = a; e; e = e.parentElement) if (getComputedStyle(e).position === 'fixed') return true; return false; });
  const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT); let price = null, chars1 = 0, prices1 = 0;
  while (w.nextNode()) {
    const n = w.currentNode, el = n.parentElement, t = n.nodeValue.replace(/\s+/g, ''); if (!t || !vis(el) || el.closest('.pin, figcaption')) continue;
    const y = top(el);
    if (/NT\$\s?[\d,]{3,}/.test(n.nodeValue)) { if (price === null || y < price) price = y; if (y < vh) prices1++; }
    if (y < vh && y >= 0) chars1 += t.length;
  }
  const opts = [...document.querySelectorAll('input[type=radio], [role=radio], [role=tab]')].filter(e => { const box = e.closest('label') || e; return vis(box) && top(box) < vh; }).length;
  const firstCta = inFlow.length ? Math.min(...inFlow.map(top)) : null;
  return { screens: +(document.documentElement.scrollHeight / vh).toFixed(1), ctaCount: inFlow.length, firstCta: firstCta === null ? null : +(firstCta / vh).toFixed(2), firstPrice: price === null ? null : +(price / vh).toFixed(2), pricesFirstScreen: prices1, optsFirstScreen: opts, charsFirstScreen: chars1, fixedBar };
})()
