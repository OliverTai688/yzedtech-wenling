(() => {
  const root = document.querySelector('main') || document.body;
  const T = c => c === 'rgba(0, 0, 0, 0)' || c === 'transparent';
  const effBg = el => { for (let e = el; e; e = e.parentElement) { const c = getComputedStyle(e).backgroundColor; if (!T(c)) return c; } return 'rgb(255, 255, 255)'; };
  const isCard = el => {
    if (el.matches('img, svg, figure.ph, .ph, .pin, button, .btn, .d-btn, input, textarea, select, li.hov') || el.closest('.ph, .pin, .site-head')) return false;
    const s = getComputedStyle(el); if (s.display.startsWith('inline') || s.visibility === 'hidden') return false;
    const r = el.getBoundingClientRect(); if (r.width < 140 || r.height < 70 || r.width > innerWidth * 0.9) return false;
    const rad = parseFloat(s.borderTopLeftRadius) || 0, shadow = s.boxShadow !== 'none';
    const hasBg = !T(s.backgroundColor) && el.parentElement && s.backgroundColor !== effBg(el.parentElement);
    const borders = ['Top', 'Right', 'Bottom', 'Left'].filter(k => parseFloat(s['border' + k + 'Width']) > 0).length;
    return (hasBg || shadow || borders >= 3) && (rad >= 4 || shadow || borders >= 3);
  };
  const cards = [...root.querySelectorAll('*')].filter(isCard);
  const set = new Set(cards); let nested = 0, depth = 0;
  for (const c of cards) { let d = 1; for (let e = c.parentElement; e && e !== document.body; e = e.parentElement) if (set.has(e)) d++; if (d > 1) nested++; depth = Math.max(depth, d); }
  const ps = [...root.querySelectorAll('p, li, blockquote, dd')].filter(p => p.children.length < 3 && p.innerText && p.innerText.trim().length >= 40 && p.checkVisibility() && p.getBoundingClientRect().height > 0);
  const med = a => { const s = [...a].sort((x, y) => x - y); return s.length ? s[Math.floor(s.length / 2)] : 0; };
  const fs = ps.map(p => parseFloat(getComputedStyle(p).fontSize));
  const lh = ps.map(p => { const s = getComputedStyle(p); return (parseFloat(s.lineHeight) || parseFloat(s.fontSize) * 1.5) / parseFloat(s.fontSize); });
  const cpl = ps.map(p => p.getBoundingClientRect().width / parseFloat(getComputedStyle(p).fontSize));
  const closed = [...document.querySelectorAll('details:not([open]), [aria-expanded="false"]')].length;
  return { cards: cards.length, nested, depth, bodyPx: med(fs), lineH: +med(lh).toFixed(2), cpl: Math.round(med(cpl)), paras: ps.length, closed, screens: +(document.documentElement.scrollHeight / innerHeight).toFixed(1) };
})()
