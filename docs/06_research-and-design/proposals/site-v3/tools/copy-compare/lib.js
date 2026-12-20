window.__rep = (pairs, mode) => {
  const res = [];
  for (let [a, b, o] of pairs) {
    const exact = a.startsWith('='); const key = exact ? a.slice(1) : a;
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let hit = null;
    while (w.nextNode()) { const n = w.currentNode; if ((exact ? n.nodeValue.trim() === key : n.nodeValue.includes(a)) && n.parentElement && n.parentElement.tagName !== 'SCRIPT' && n.parentElement.tagName !== 'TITLE') { if (n.parentElement.getClientRects().length) { hit = n; break; } hit = hit || n; } }
    if (!hit) { res.push('MISS:' + a.slice(0, 16)); continue; } a = exact ? hit.nodeValue.slice(hit.nodeValue.indexOf(key), hit.nodeValue.indexOf(key) + key.length) : a;
    const i = hit.nodeValue.indexOf(a); const rest = hit.splitText(i); rest.nodeValue = rest.nodeValue.slice(a.length);
    const svg = !!hit.parentElement.closest('svg');
    if (svg) { const t = document.createElementNS('http://www.w3.org/2000/svg', 'tspan'); t.textContent = mode === 'after' ? b : a; t.setAttribute('style', 'fill:' + (mode === 'after' ? '#9A6B00' : '#C0392B') + ';text-decoration:' + (mode === 'after' ? 'none' : 'line-through')); rest.parentNode.insertBefore(t, rest); res.push('ok-svg'); continue; }
    const m = document.createElement('mark'); m.className = '__m';
    m.textContent = mode === 'after' ? b : a;
    m.style.cssText = mode === 'after' ? 'background:#FFEFA8;color:inherit;padding:0 2px;border-radius:3px;box-shadow:0 0 0 2px #FFEFA8' : 'background:#FAD9D5;color:inherit;padding:0 2px;border-radius:3px;box-shadow:0 0 0 2px #FAD9D5';
    if (mode === 'after' && !b) { m.textContent = '（刪除）'; m.style.cssText += ';font-size:.8em;color:#9a3b2e'; }
    if (o && o.w && mode === "after") m.style.fontWeight = o.w; rest.parentNode.insertBefore(m, rest); res.push('ok');
  }
  return res;
};
window.__go = (anchorOff, sel) => { const m = sel ? document.querySelector(sel) : document.querySelector('mark.__m'); if (!m) return -1; const y = Math.max(0, Math.round(m.getBoundingClientRect().top + scrollY - anchorOff)); scrollTo(0, y); return y; };
