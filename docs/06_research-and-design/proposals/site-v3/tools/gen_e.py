# 版本 E：「故事書 × 經典商品頁」
# 上半部是經典商品頁（左圖、右購買框：選方案 → 選次數／人數 → 金額 → 立即預約），讓訪客在第一屏就能完成選擇；
# 往下捲是故事書章節（書籤進度、圖示＋滑過展開、冰山、航線、明信片見證），回答「為什麼要買、適不適合我」。
# 購買目前跳轉到預約系統（booking.wenling.tw，Boostime），購買框做成可替換元件，日後換成站內購物車只改這一處。
# 文字規則：畫面文字全部逐字取自網站現有文案（content.py）或預約頁原文（BOOKING，客戶已同意放上官網）；
# 金額小計是用原文的單價與折數算出的數字。
import re, json, pathlib
from content import *

OUT = pathlib.Path(__file__).parent / 'mocks'
ICONS = json.loads((pathlib.Path(__file__).parent / 'icons.json').read_text())
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;500;700&family=Noto+Serif+TC:wght@400;600;700;900&display=swap" rel="stylesheet">'
GSAP = '<script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/gsap.min.js"></script><script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/ScrollTrigger.min.js"></script>'
EMB, OPEN = 'assets/emblem-mark.svg', 'assets/emblem-open.svg'
NAV = ['關於豐盛之翼學苑', '療癒與培訓', '見證與實用內容']

# ── 預約頁原文（booking.wenling.tw，2026-12-19 讀取；客戶同意放上官網） ──
BOOKING = {
    'soul-bundles': [('3次9折', 3, .9), ('6次85折', 6, .85), ('12次8折', 12, .8)],
    'basicDNA': [('基礎班', 20000, 0), ('三階', 52000, 1), ('三階＋造物主與我（師資班必修）', 66600, 2),
                 ('三階+顯化與豐盛', 66600, 2), ('五門課合報', 80000, 3), ('基礎班複訓（其他老師學生）', 10000, 0)],
}


def ic(n):
    return ICONS[n]


def nt(n):
    return f'NT$ {n:,}'


def num(s):
    m = re.search(r'NT\$\s*([\d,]+)', s)
    return int(m.group(1).replace(',', '')) if m else None


def kv(s):
    k, sep, v = s.partition('：')
    return (k, v) if sep and len(k) <= 22 else (None, s)


def ph(code, note, cls='', img=EMB):
    return f'<figure class="ph {cls}"><img src="{img}" alt=""><figcaption>{code}｜{note}</figcaption></figure>'


def pin(n, top, left):
    return f'<span class="pin" style="top:{top};left:{left}">{n}</span>'


def head():
    nav = ''.join(f'<a>{esc(x)}</a>' for x in NAV)
    return f'<header class="site-head"><div class="wrap"><a class="brand"><img src="{EMB}" alt="">豐盛之翼學苑</a><nav class="nav">{nav}</nav><div class="head-cta"><a class="btn btn-silver">{esc(D["uiLabels"]["lineShort"])}</a><a class="btn btn-gold">{esc(D["uiLabels"]["shopShort"])}</a></div></div></header>'


FOOT = '<footer class="site-foot"><div class="wrap"><span>© 2026 豐盛之翼學苑</span><span>隱私權政策｜服務條款｜免責聲明</span></div></footer>'


def page(name, body, js=''):
    html = f'''<!doctype html><html lang="zh-Hant-TW"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>E · {name}</title>{FONTS}<link rel="stylesheet" href="_base.css"><link rel="stylesheet" href="e.css"></head>
<body class="dir-e">{body}{FOOT}{GSAP}
<script>
const Q = new URLSearchParams(location.search);
const STATIC = Q.has('static') || matchMedia('(prefers-reduced-motion: reduce)').matches || /Line\\//.test(navigator.userAgent);
if (STATIC) document.documentElement.classList.add('static');
if (Q.has('bar')) document.documentElement.classList.add('show-bar');
{COMMON_JS}
{js}
</script></body></html>'''
    (OUT / f'e-{name}.html').write_text(html)


# ───────── 共用小元件 ─────────
def reveal_icons(items, icons, cls='e-icons', on=0):
    """圖示＋短標（原文冒號前）常駐；完整原文滑過／聚焦時展開，手機直接顯示。"""
    out = ''
    for n, (it, icn) in enumerate(zip(items, icons)):
        k, v = kv(it)
        out += f'<li tabindex="0" class="{"on" if n == on else ""}"><i>{ic(icn)}</i><b>{esc(k or "")}</b><p>{esc(v)}</p></li>'
    return f'<ul class="{cls}">{out}</ul>'


def chapter(n, title, inner, art=None, pinhtml='', icon='bookmark'):
    a = f'<div class="e-plate">{ph(art[0], art[1], "round")}</div>' if art else ''
    return f'<section class="e-ch rel" id="ch{n}" data-ch="{n}">{pinhtml}<header class="e-ch-hd">{a}<div><div class="e-ch-no"><i>{ic(icon)}</i>{n:02d}</div><h2>{esc(title)}</h2></div></header>{inner}</section>'


def ribbons(titles, icons):
    return '<nav class="e-ribbons" aria-label="章節">' + ''.join(
        f'<a href="#ch{n + 1}" class="{"on" if n == 0 else ""}"><i>{ic(icons[n])}</i><span>{n + 1:02d}</span><em>{esc(t)}</em></a>' for n, t in enumerate(titles)) + '</nav>'


def route(sentence, icons=('calendar-check', 'credit-card', 'message-circle', 'check')):
    steps = ''.join(f'<li><i>{ic(x)}</i></li>' for x in icons)
    return f'<div class="e-route"><ol>{steps}</ol><p>{esc(sentence)}</p></div>'


def postcards(oid, title_part='見證'):
    out = ''
    for n, x in enumerate(proofs(oid, title_part)):
        out += f'<figure class="e-card" style="--r:{(-1.2, .8, -.5)[n % 3]}deg"><span class="stamp">{esc(x["cat"])}</span><div class="hd">{esc(x["head"])}</div><blockquote>{esc(x["quote"])}</blockquote><figcaption>{esc(x["sig"])}</figcaption></figure>'
    return f'<div class="e-cards">{out}</div>'


def faq(oid):
    return '<div class="e-qa">' + ''.join(f'<details><summary>{esc(q["q"])}</summary>' + ''.join(f'<p>{esc(a)}</p>' for a in q['a']) + '</details>' for q in qa(oid)) + '</div>'


def gallery(codes):
    main = ph(codes[0][0], codes[0][1], 'main')
    th = ''.join(f'<li class="{"on" if n == 0 else ""}">{ph(c, t, "thumb")}</li>' for n, (c, t) in enumerate(codes))
    return f'<div class="e-gal">{main}<ul>{th}</ul></div>'


# ───────── 服務商品頁：心靈引渡人 ─────────
def e_service():
    o, s = OFF[P1], next(x for x in D['services'] if x['id'] == P1)
    t1, _, t2 = o['title'].partition('｜')
    quote, lead_items = o['lead'][0]['text'], o['lead'][2]['items']
    tbl = table(P1, '方案')
    plans = []
    for r in tbl['rows']:
        k, _, nm = r[0].partition('：')
        badge = re.search(r'\((.+?)\)', nm)
        plans.append({'k': k, 'nm': re.sub(r'\s*\(.+?\)', '', nm).strip(), 'badge': badge.group(1) if badge else '', 'min': r[1], 'p': num(r[2]), 'raw': r[2], 'who': r[3]})
    dflt = next(n for n, p in enumerate(plans) if p['badge']) if any(p['badge'] for p in plans) else 0
    opts = ''.join(f'''<label class="e-opt{' on' if n == dflt else ''}" data-p="{p['p']}" data-min="{esc(p['min'])}" data-k="{esc(p['k'])}"><input type="radio" name="plan"{' checked' if n == dflt else ''}><span class="dot"></span>
<span class="nm"><small>{esc(p['k'])}</small>{esc(p['nm'])}{f'<em>{esc(p["badge"])}</em>' if p['badge'] else ''}</span><span class="mi">{esc(p['min'])}</span><span class="pr">{esc(p['raw'])}</span><span class="who">{esc(p['who'])}</span></label>''' for n, p in enumerate(plans))
    qty = '<button class="on" data-n="1" data-f="1">×1</button>' + ''.join(f'<button data-n="{q}" data-f="{f}">{esc(l)}</button>' for l, q, f in BOOKING['soul-bundles'])
    tp = plans[dflt]['p']
    end = sec(P1, '立即預約')
    end_note = next(b['text'] for b in end['blocks'] if b['type'] == 'p' and b['text'].startswith('('))
    guar = blocks(P1, '方案', 'list')[0]['items']
    buy = f'''<aside class="e-buy rel" id="buy">{pin(2, '0', '-44px')}
<div class="eyebrow">{esc(D['serviceTypes'][0]['label'])}</div><h1>{esc(t1.strip())}</h1><div class="sub">{esc(t2.strip())}</div>
<div class="e-lab">{esc(labels['groups']['plans'])}</div><div class="e-opts" role="radiogroup">{opts}</div>
<div class="e-qty rel">{pin(3, '-6px', '-44px')}{qty}</div>
<div class="e-total"><span class="now">{nt(tp)}</span><s class="was"></s><span class="sel">{esc(plans[dflt]['min'])}</span></div>
<div class="e-ctas"><a class="btn btn-gold e-cta" data-track="outbound_booking">{esc(s['ctaText'])} ↗</a><a class="btn btn-silver">{esc(labels['lineLabel'])}</a></div>
<div class="rel">{pin(4, '6px', '-44px')}{route(end_note)}</div>
{reveal_icons(lead_items, ['video', 'user-round', 'file-text'], 'e-icons mini', on=-1)}
</aside>'''
    gal = gallery([('E-S01', '主視覺：渡口晨光、小船與金色航線（4:3）'), ('E-S02', '線上 Zoom 閉眼聆聽情境'), ('E-S03', 'AI 重點筆記示意'), ('E-S04', '文齡老師工作照（待提供）')])
    secs = o['sections']
    # 章 1：困擾 → 圖示
    s1 = secs[0]
    lists = [b for b in s1['blocks'] if b['type'] == 'list']
    ps = [b['text'] for b in s1['blocks'] if b['type'] == 'p']
    c1 = reveal_icons(lists[0]['items'], ['heart-crack', 'wallet', 'battery-low', 'cloud-rain']) + \
        f'<p class="e-pull">{esc(ps[1])}</p><h3>{esc(ps[2])}</h3><ul class="e-checks">' + ''.join(f'<li><i>{ic("check")}</i>{esc(x)}</li>' for x in lists[1]['items']) + '</ul>'
    # 章 2：冰山 + 三大轉變
    s2 = secs[1]
    p2 = [b['text'] for b in s2['blocks'] if b['type'] == 'p']
    h2s = [b['text'] for b in s2['blocks'] if b['type'] == 'h']
    ice = f'''<div class="e-ice rel">{pin(6, '10px', '-44px')}<svg viewBox="0 0 420 360" class="berg" aria-hidden="true">
<defs><linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3B5B73"/><stop offset="1" stop-color="#1C2C3A"/></linearGradient></defs>
<rect x="0" y="92" width="420" height="268" fill="url(#sea)" rx="6"/><path d="M0 92 Q 52 84 105 92 T 210 92 T 315 92 T 420 92" fill="none" stroke="#F0C875" stroke-width="1.5"/>
<path class="tip" d="M168 92 L196 46 L208 58 L222 34 L250 92 Z" fill="#FFF8E8"/><path class="deep" d="M160 92 L258 92 L300 132 L332 212 L306 288 L236 334 L150 326 L96 262 L104 172 Z" fill="#E7D9BE" opacity=".9"/>
<text x="262" y="60" class="pct">5%</text><text x="214" y="238" text-anchor="middle" class="pct big">95%</text></svg>
<div class="e-ice-t"><p>{esc(p2[0])}</p><details><summary>{esc(h2s[0])}</summary><p>{esc(p2[1])}</p><p>{esc(p2[2])}</p></details></div></div>'''
    trans = blocks(P1, '原理', 'list')[0]['items']
    c2 = ice + f'<h3>{esc(h2s[1])}</h3>' + reveal_icons(trans, ['brain', 'sparkles', 'sunrise'], 'e-icons three')
    # 章 3：方案對照（重複一次購買入口）
    s3p = blocks(P1, '方案', 'p')[0]['text']
    cols = ''.join(f'''<div class="e-col{' hot' if n == dflt else ''}">{f'<em>{esc(p["badge"])}</em>' if p['badge'] else '<em class="ghost">.</em>'}<small>{esc(p['k'])}</small><h4>{esc(p['nm'])}</h4>
<div class="big">{esc(p['min'].split()[0])}<span>{esc(p['min'].split()[1])}</span></div><div class="pr">{esc(p['raw'])}</div><p>{esc(p['who'])}</p><a class="btn {'btn-gold' if n == dflt else 'btn-ghost'}" data-pick="{n}">{esc(s['ctaText'])} ↗</a></div>''' for n, p in enumerate(plans))
    c3 = f'<p class="e-lede">{esc(s3p)}</p><div class="e-compare rel">{pin(7, "-10px", "-44px")}{cols}</div><h3>{esc(blocks(P1, "方案", "h")[0]["text"])}</h3>' + reveal_icons(guar, ['file-text', 'shield-check', 'clock'], 'e-icons three')
    # 章 4：航線四步
    st, intro = steps(P1, '施作')
    c4 = f'<p class="e-lede">{esc(intro)}</p><div class="e-voyage rel">{pin(8, "-14px", "-44px")}<div class="line"><i class="boat">{ic("sailboat")}</i></div><ol>' + ''.join(f'<li><span class="n">{n + 1}</span><b>{esc(x["t"])}</b><p>{esc(x["d"])}</p></li>' for n, x in enumerate(st)) + '</ol></div>'
    prep_h = blocks(P1, '施作', 'h')[0]['text']
    c4 += f'<div class="e-qa"><details><summary>{esc(prep_h)}</summary><ul class="e-checks">' + ''.join(f'<li><i>{ic("check")}</i>{esc(x)}</li>' for x in blocks(P1, '施作', 'list')[0]['items']) + '</ul></details></div>'
    c5 = postcards(P1)
    c6 = faq(P1)
    notes = sec(P1, '注意事項')
    c6 += f'<div class="e-qa"><details><summary>{esc(notes["title"])}</summary><ul class="e-checks">' + ''.join(f'<li>{esc(x)}</li>' for x in notes['blocks'][0]['items']) + '</ul></details></div>'
    titles = [secs[i]['title'] for i in range(6)]
    chs = chapter(1, titles[0], c1, ('E-S11', '小船在迴圈裡打轉（圓形插畫）'), pin(5, '20px', '-44px'), 'compass') + \
        chapter(2, titles[1], c2, ('E-S12', '冰山與水面下的光'), '', 'mountain') + \
        chapter(3, titles[2], c3, ('E-S13', '三盞燈籠，代表三種時長'), '', 'gift') + \
        chapter(4, titles[3], c4, ('E-S14', '渡口與航線地圖'), '', 'ship') + \
        chapter(5, titles[4], c5, ('E-S15', '寄來的明信片'), '', 'feather') + \
        chapter(6, titles[5], c6, None, '', 'book-open')
    rib = ribbons(titles, ['compass', 'mountain', 'gift', 'ship', 'feather', 'book-open'])
    endp = next(b['text'] for b in end['blocks'] if b['type'] == 'p')
    bar = f'<div class="e-sbar"><div class="wrap"><span class="t"><b>{esc(t1.strip())}</b><span class="sel">{esc(plans[dflt]["k"])}・{esc(plans[dflt]["min"])}</span></span><span class="now">{nt(tp)}</span><a class="btn btn-gold">{esc(s["ctaText"])} ↗</a></div></div>'
    body = f'''{head()}{bar}<main>
<nav class="e-crumb rel">{pin(1, '-4px', '-44px')}<a>{esc(labels['serviceBack'])}</a> / <a>{esc(D['serviceTypes'][0]['label'])}</a> / <span>{esc(t1.strip())}</span></nav>
<section class="e-pdp"><div class="e-left">{gal}<p class="e-quote">{esc(quote)}</p></div>{buy}</section>
<div class="e-story">{rib}{chs}</div>
<section class="e-end"><img src="{OPEN}" alt=""><h2>{esc(end['title'])}</h2><p>{esc(endp)}</p><a class="btn btn-gold e-cta">{esc(s['ctaText'])} ↗</a>{route(end_note)}</section>
</main>
<div class="m-bar"><span><small class="sel">{esc(plans[dflt]['k'])}・{esc(plans[dflt]['min'])}</small><b class="now">{nt(tp)}</b></span><a class="btn btn-gold">{esc(s['ctaText'])} ↗</a></div>'''
    page('service', body, SERVICE_JS)


SERVICE_JS = '''
const opts = [...document.querySelectorAll('.e-opt')], qtys = [...document.querySelectorAll('.e-qty button')];
let n = 1, f = 1;
const fmt = v => 'NT$ ' + Math.round(v).toLocaleString('en-US');
function update() {
  const o = document.querySelector('.e-opt.on'), p = +o.dataset.p;
  document.querySelectorAll('.now').forEach(e => e.textContent = fmt(p * n * f));
  const was = document.querySelector('.e-total .was'); was.textContent = f < 1 ? fmt(p * n) : '';
  document.querySelectorAll('.sel').forEach(e => e.textContent = o.dataset.k + '・' + o.dataset.min + (n > 1 ? ' ×' + n : ''));
  document.querySelector('.e-total .sel').textContent = o.dataset.min + (n > 1 ? ' ×' + n : '');
}
opts.forEach(o => o.addEventListener('click', () => { opts.forEach(x => x.classList.toggle('on', x === o)); update(); }));
qtys.forEach(b => b.addEventListener('click', () => { qtys.forEach(x => x.classList.toggle('on', x === b)); n = +b.dataset.n; f = +b.dataset.f; update(); }));
document.querySelectorAll('[data-pick]').forEach(a => a.addEventListener('click', e => { e.preventDefault(); opts[+a.dataset.pick].click(); document.getElementById('buy').scrollIntoView({ behavior: 'smooth' }); }));
if (Q.has('plan')) opts[+Q.get('plan')].click();
if (Q.has('qty')) qtys[+Q.get('qty')].click();
'''

COMMON_JS = '''
// 圖示滑過／聚焦展開（觸控裝置直接顯示全文）
document.querySelectorAll('.e-icons li').forEach(li => { li.addEventListener('mouseenter', () => { li.parentElement.querySelectorAll('li').forEach(x => x.classList.toggle('on', x === li)); }); li.addEventListener('focus', () => li.dispatchEvent(new Event('mouseenter'))); });
document.querySelectorAll('.e-gal ul li').forEach(li => li.addEventListener('mouseenter', () => { li.parentElement.querySelectorAll('li').forEach(x => x.classList.toggle('on', x === li)); }));
// 購買框離開畫面時，頂部出現精簡購買列
const buy = document.getElementById('buy');
if (buy && !document.documentElement.classList.contains('show-bar')) new IntersectionObserver(([e]) => document.documentElement.classList.toggle('show-bar', !e.isIntersecting && e.boundingClientRect.top < 0)).observe(buy);
// 書籤：目前章節
const rib = [...document.querySelectorAll('.e-ribbons a')];
if (rib.length && !STATIC) { const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) rib.forEach((a, i) => a.classList.toggle('on', i === +e.target.dataset.ch - 1)); }), { rootMargin: '-45% 0px -50% 0px' }); document.querySelectorAll('.e-ch').forEach(c => io.observe(c)); }
if (!STATIC && window.gsap) {
  gsap.registerPlugin(ScrollTrigger);
  // 章節插畫像翻頁一樣浮上；內文不動
  gsap.utils.toArray('.e-ch-hd').forEach(h => gsap.from(h, { y: 30, opacity: 0, duration: .6, ease: 'power2.out', scrollTrigger: { trigger: h, start: 'top 85%' } }));
  gsap.utils.toArray('.e-icons, .e-cards, .e-path').forEach(l => gsap.from(l.children, { y: 18, opacity: 0, stagger: .06, duration: .45, scrollTrigger: { trigger: l, start: 'top 82%' } }));
  // 冰山：水面下的 95% 慢慢顯現
  const deep = document.querySelector('.e-ice .deep'); if (deep) gsap.from(deep, { opacity: 0, y: 30, duration: 1, scrollTrigger: { trigger: '.e-ice', start: 'top 75%' } });
  // 航線：小船隨捲動前進四個渡口
  const boat = document.querySelector('.e-voyage .boat');
  if (boat) gsap.matchMedia().add('(min-width: 768px)', () => gsap.fromTo(boat, { left: '0%' }, { left: '100%', ease: 'none', scrollTrigger: { trigger: '.e-voyage', start: 'top 70%', end: 'bottom 40%', scrub: true } }));
}
'''


# ───────── 課程商品頁：希塔療癒基礎 DNA ─────────
def e_course():
    o = OFF[TB]
    t1, _, t2 = o['title'].partition('｜')
    quote, lead_items = o['lead'][0]['text'], o['lead'][2]['items']
    tc = D['offeringsContent']['training']
    course = next(c for c in D['thetaTrainingCourses'] if c['id'] == TB)
    info = sec(TB, '課程資訊')
    price_tbl = [b for b in info['blocks'] if b['type'] == 'table'][0]
    inst = next(b['text'] for b in info['blocks'] if b['type'] == 'p' and '分期' in b['text'])
    inst_short = re.search(r'支援無卡分期.+?分期', inst).group(0)
    gifts = blocks(TB, '課綱', 'list')[1]['items']
    deliver = blocks(TB, '課綱', 'list')[0]['items']
    var = ''.join(f'<label class="e-opt slim{" on" if n == 0 else ""}" data-p="{p}" data-g="{g}" data-k="{esc(k)}"><input type="radio" name="v"{" checked" if n == 0 else ""}><span class="dot"></span><span class="nm">{esc(k)}</span><span class="pr">{nt(p)}</span></label>' for n, (k, p, g) in enumerate(BOOKING['basicDNA']))
    ppl = ''.join(f'<button class="{"on" if n == 0 else ""}" data-n="{(1, 2, 4)[n]}" data-d="{num(r[1]) or 0}"><b>{esc(r[0])}</b><small>{esc(r[1]) if n else ""}</small></button>' for n, r in enumerate(price_tbl['rows']))
    chests = ''.join(f'<li tabindex="0" data-g="{n + 1}"><i class="lk">{ic("lock")}</i><i class="op">{ic("gift")}</i><b>{esc(kv(x)[0])}</b><p>{esc(kv(x)[1])}</p></li>' for n, x in enumerate(gifts))
    end = sec(TB, '立即報名')
    end_note = next(b['text'] for b in end['blocks'] if b['type'] == 'p' and b['text'].startswith('('))
    endp = end['blocks'][0]['text']
    trial = sec(TB, '先行體驗')
    trial_label = trial['title'].partition('：')[0]
    buy = f'''<aside class="e-buy rel" id="buy">{pin(2, '0', '-44px')}
<div class="eyebrow">{esc(tc['thetaTrack'])}</div><h1 class="long">{esc(t1.strip())}</h1><div class="sub">{esc(t2.strip())}</div>
<div class="e-cred"><i>{ic('badge-check')}</i>{esc(tc['credential'])}</div>
<div class="e-lab">{esc(price_tbl['header'][0])}</div><div class="e-opts grid" role="radiogroup">{var}</div>
<ul class="e-chests rel">{pin(3, '4px', '-44px')}{chests}</ul>
<div class="e-ppl">{ppl}</div>
<div class="e-total"><span class="now">{nt(20000)}</span><s class="was"></s><span class="sel"></span></div>
<div class="e-inst"><i>{ic('credit-card')}</i>{esc(inst_short)}</div>
<div class="e-ctas"><a class="btn btn-gold e-cta">{esc(tc['enrollLabel'])} ↗</a><a class="btn btn-silver" href="#ch8">{esc(trial_label)}</a></div>
<div class="rel">{pin(4, '6px', '-44px')}{route(end_note)}</div>
{reveal_icons(lead_items, ['map-pin', 'clock', 'award', 'infinity'], 'e-icons mini', on=-1)}
</aside>'''
    gal = gallery([('E-T01', '主視覺：晨光教室、小班圍坐（4:3）'), ('E-T02', '官方教材與證書'), ('E-T03', '乳香精油與課堂能量禮'), ('E-T04', '線上 Zoom 同步上課')])
    secs = o['sections']
    # 章 1：困擾 + 從業者
    s1 = secs[0]
    l1 = [b for b in s1['blocks'] if b['type'] == 'list']
    h1s = [b['text'] for b in s1['blocks'] if b['type'] == 'h']
    p1s = [b['text'] for b in s1['blocks'] if b['type'] == 'p']
    c1 = reveal_icons(l1[0]['items'], ['wallet', 'heart-crack', 'battery-low', 'compass']) + \
        f'<h3>{esc(h1s[0])}</h3><p class="e-sub">{esc(p1s[1])}</p>' + reveal_icons(l1[1]['items'], ['scroll-text', 'flame', 'trophy'], 'e-icons three', on=-1) + f'<p class="e-pull">{esc(p1s[-1])}</p>'
    # 章 2：導師故事 → 時間軸
    s2 = secs[1]
    p2s = [b['text'] for b in s2['blocks'] if b['type'] == 'p']
    l2 = [b for b in s2['blocks'] if b['type'] == 'list']
    h2s = [b['text'] for b in s2['blocks'] if b['type'] == 'h']
    tl = ''.join(f'<li tabindex="0" class="{"on" if n == 0 else ""}"><i>{ic(("wallet", "users-round", "radio")[n])}</i><b>{esc(kv(x)[0])}</b><p>{esc(kv(x)[1])}</p></li>' for n, x in enumerate(l2[0]['items']))
    c2 = f'<p class="e-pull">{esc(p2s[0])}</p><div class="e-tl"><div class="yr">2019</div><details><summary>{esc(h2s[0])}</summary>' + ''.join(f'<p>{esc(x)}</p>' for x in p2s[1:]) + f'</details><ul class="e-icons three">{tl}</ul></div><h3>{esc(h2s[1])}</h3>' + reveal_icons(l2[1]['items'], ['brain', 'shield-check', 'sunrise'], 'e-icons three', on=-1)
    # 章 3：原理 → θ 波 + 升級對照
    s3 = secs[2]
    p3s = [b['text'] for b in s3['blocks'] if b['type'] == 'p']
    h3s = [b['text'] for b in s3['blocks'] if b['type'] == 'h']
    up = table(TB, '核心原理')
    wave = '<svg viewBox="0 0 600 120" class="wave" aria-hidden="true"><path d="M0 60 ' + ' '.join(f'Q {i * 60 + 30} {10 if i % 2 == 0 else 110} {i * 60 + 60} 60' for i in range(10)) + '" fill="none" stroke="#B5762A" stroke-width="2"/></svg>'
    c3 = f'<div class="e-theta"><div class="hz"><b>θ</b><span>4–7 Hz</span></div>{wave}</div><p>{esc(p3s[0])}</p><details class="e-more"><summary>{esc(h3s[0])}</summary><p>{esc(p3s[1])}</p></details><h3>{esc(h3s[1])}</h3>'
    c3 += '<table class="e-table"><tr>' + ''.join(f'<th>{esc(h)}</th>' for h in up['header']) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{esc(c)}</td>' for c in r) + '</tr>' for r in up['rows']) + '</table>'
    # 章 4：10 單元 → 書的目錄
    units = [b['text'] for b in sec(TB, '課綱')['blocks'] if b['type'] == 'p' and b['text'].startswith('單元')]
    toc = ''
    for n, u in enumerate(units):
        k, _, v = u.partition('：')
        tt, _, dd = v.partition(' ')
        toc += f'<li tabindex="0" class="{"on" if n == 0 else ""}"><span class="n">{n + 1:02d}</span><b>{esc(tt)}</b><p>{esc(dd)}</p></li>'
    c4 = f'<p class="e-lede">{esc(blocks(TB, "課綱", "p")[0]["text"])}</p><ol class="e-toc rel">{pin(6, "-8px", "-44px")}{toc}</ol><h3>{esc(blocks(TB, "課綱", "h")[0]["text"])}</h3>' + reveal_icons(deliver, ['award', 'book-open', 'leaf', 'infinity', 'play'], 'e-icons five', on=-1)
    c5 = postcards(TB)
    c6 = faq(TB)
    pol = [b for b in info['blocks'] if b['type'] == 'list']
    c7 = '<table class="e-table"><tr>' + ''.join(f'<th>{esc(h)}</th>' for h in price_tbl['header']) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{esc(c)}</td>' for c in r) + '</tr>' for r in price_tbl['rows']) + f'</table><p class="e-sub">{esc(inst)}</p>'
    c7 = reveal_icons(pol[0]['items'][:2], ['map-pin', 'clock'], 'e-icons two', on=-1) + c7
    c7 += f'<div class="e-qa"><details><summary>{esc([b for b in info["blocks"] if b["type"] == "h"][0]["text"])}</summary><ul class="e-checks">' + ''.join(f'<li>{esc(x)}</li>' for x in pol[1]['items']) + '</ul></details></div>'
    # 章 8：先行體驗（岔路）
    tl_lists = [b for b in trial['blocks'] if b['type'] == 'list']
    tl_links = [b for b in trial['blocks'] if b['type'] == 'link']
    tr_items = [(tl_lists[0]['items'][0], 'radio'), (tl_links[0]['text'], 'users'), (tl_lists[1]['items'][0], 'play'), (tl_lists[1]['items'][1], 'headphones')]
    c8 = f'<p class="e-lede">{esc(trial["blocks"][0]["text"])}</p><ol class="e-path rel">{pin(7, "-8px", "-44px")}' + ''.join(f'<li><i>{ic(icn)}</i><b>{esc(kv(t)[0] or t)}</b><p>{esc(kv(t)[1] if kv(t)[0] else "")}</p></li>' for t, icn in tr_items) + '</ol><ul class="e-pods">' + ''.join(f'<li><a>{esc(l["text"])}</a></li>' for l in tl_links[1:]) + '</ul>'
    titles = [s['title'] for s in secs[:7]] + [trial['title']]
    icons = ['compass', 'feather', 'brain', 'book-marked', 'users-round', 'book-open', 'scroll-text', 'map-pin']
    arts = [('E-T11', '同一個死結（圓形插畫）'), ('E-T12', '2019 → 重生的轉折'), ('E-T13', 'θ 波與冰山'), ('E-T14', '一本打開的課綱'), ('E-T15', '寄來的明信片'), None, None, ('E-T18', '岔路上的小燈')]
    contents = [c1, c2, c3, c4, c5, c6, c7, c8]
    chs = ''.join(chapter(n + 1, titles[n], contents[n], arts[n], pin(5, '20px', '-44px') if n == 0 else '', icons[n]) for n in range(8))
    rib = ribbons(titles, icons)
    bar = f'<div class="e-sbar"><div class="wrap"><span class="t"><b>{esc(course["name"])}</b><span class="sel">基礎班</span></span><span class="now">{nt(20000)}</span><a class="btn btn-gold">{esc(tc["enrollLabel"])} ↗</a></div></div>'
    body = f'''{head()}{bar}<main>
<nav class="e-crumb rel">{pin(1, '-4px', '-44px')}<a>{esc(labels['courseBack'])}</a> / <a>{esc(tc['thetaTrack'])}</a> / <span>{esc(course['level'])}</span></nav>
<section class="e-pdp"><div class="e-left">{gal}<p class="e-quote">{esc(quote)}</p></div>{buy}</section>
<div class="e-story">{rib}{chs}</div>
<section class="e-end"><img src="{OPEN}" alt=""><h2>{esc(end['title'])}</h2><p>{esc(endp)}</p><a class="btn btn-gold e-cta">{esc(tc['enrollLabel'])} ↗</a>{route(end_note)}</section>
</main>
<div class="m-bar"><span><small class="sel">基礎班</small><b class="now">{nt(20000)}</b></span><a class="btn btn-gold">{esc(tc['enrollLabel'])} ↗</a></div>'''
    page('course', body, COURSE_JS)


COURSE_JS = '''
const vs = [...document.querySelectorAll('.e-opt')], ps = [...document.querySelectorAll('.e-ppl button')], cs = [...document.querySelectorAll('.e-chests li')];
let n = 1, d = 0;
const fmt = v => 'NT$ ' + Math.round(v).toLocaleString('en-US');
function update() {
  const v = document.querySelector('.e-opt.on'), p = +v.dataset.p, g = +v.dataset.g, base = v === vs[0];
  // 雙人／四人合報的現折只標在基礎班（文案的費用表），其他組合先不疊加
  document.querySelector('.e-ppl').classList.toggle('off', !base);
  const nn = base ? n : 1, dd = base ? d : 0;
  document.querySelectorAll('.now').forEach(e => e.textContent = fmt((p - dd) * nn));
  document.querySelector('.e-total .was').textContent = dd ? fmt(p * nn) : '';
  document.querySelectorAll('.sel').forEach(e => e.textContent = v.dataset.k + (nn > 1 ? ' ×' + nn : ''));
  cs.forEach(c => c.classList.toggle('open', +c.dataset.g <= g));
}
vs.forEach(o => o.addEventListener('click', () => { vs.forEach(x => x.classList.toggle('on', x === o)); update(); }));
ps.forEach(b => b.addEventListener('click', () => { ps.forEach(x => x.classList.toggle('on', x === b)); n = +b.dataset.n; d = +b.dataset.d; update(); }));
if (Q.has('v')) vs[+Q.get('v')].click();
if (Q.has('ppl')) ps[+Q.get('ppl')].click();
update();
'''


# ───────── 服務總覽：商品目錄 ─────────
def price_range(oid, first_only=False):
    """服務：方案最低～最高價；課程：第一列（正式學費）。折扣列（含「折」）不算價格。沒有金額就留白（待補）。"""
    for s in OFF[oid]['sections']:
        for b in s['blocks']:
            if b['type'] == 'table' and any('費' in h or '價' in h for h in b['header']):
                vals, txt = [], ''
                for r in b['rows']:
                    c = next((c for c in r[1:3] if 'NT$' in c), '')
                    if not c:
                        txt = txt or (r[2] if len(r) > 2 and '定價' in r[2] or len(r) > 2 and '標示' in r[2] else '')
                        continue
                    if '折' in c: continue
                    vals.append(num(c))
                if vals:
                    if first_only or len(vals) == 1: return nt(vals[0])
                    return f'{nt(min(vals))} – {max(vals):,}'
                return txt
    return ''


def plan_names(oid):
    for s in OFF[oid]['sections']:
        for b in s['blocks']:
            if b['type'] == 'table' and ('方案' in s['title'] or '費' in ''.join(b['header'])):
                return [re.sub(r'\s*\(.+?\)', '', r[0]) for r in b['rows']]
    return []


def tile(oid, n, cta, cta_label, info_label, hov=False, code=None, soon=None):
    t1, _, t2 = OFF[oid]['title'].partition('｜') if oid in OFF else (oid, '', '')
    pr = (price_range(oid, first_only=oid not in blurbs)) if oid in OFF else ''
    pn = plan_names(oid) if oid in OFF else []
    peek = '<ul class="peek">' + ''.join(f'<li>{esc(x)}</li>' for x in pn) + '</ul>' if pn else ''
    blurb = blurbs.get(oid) or D['courseBlurbs'].get(oid, '')
    act = f'<a class="btn btn-gold sm">{esc(cta_label)} ↗</a><a class="d-link">{esc(info_label)} →</a>' if not soon else f'<span class="o-soon">{esc(soon[0])}</span><a class="d-link">{esc(soon[1])} ↗</a>'
    return f'''<li class="e-tile{' hov' if hov else ''}" data-id="{oid}"><div class="img">{ph(code or f"E-C{n:02d}", "商品封面 4:3")}{peek}</div>
<div class="bd"><b>{esc(t1.strip())}</b><small>{esc(t2.strip())}</small><p>{esc(blurb)}</p><div class="pr">{esc(pr)}</div><div class="act">{act}</div></div></li>'''


def e_services():
    oc = D['offeringsContent']['services']
    pm = D['pageMeta']['services']
    svc = {s['id']: s for s in D['services']}
    need_map = {}
    for x in needs:
        for c in x['ctas']:
            m = re.match(r'/services/(.+)', c['href'])
            if m: need_map.setdefault(m.group(1), []).append(x['shortLabel'])
    chips = f'<button class="on" data-f="">{esc(oc["allLabel"])}</button>' + ''.join(f'<button data-f="{esc(x["shortLabel"])}"><i>{ic(("users-round", "heart-crack", "trophy", "sparkles")[n])}</i>{esc(x["title"])}</button>' for n, x in enumerate(needs) if x['shortLabel'] != '新手')
    groups, k = '', 0
    for n, g in enumerate(D['serviceTypes']):
        tiles = ''
        for sid in g['serviceIds']:
            k += 1
            tiles += tile(sid, k, svc[sid]['ctaLink'], svc[sid]['ctaText'], oc['itemLabel'], hov=(k == 1)).replace('class="e-tile', f'data-need="{" ".join(need_map.get(sid, []))}" class="e-tile')
        groups += f'<section class="e-shelf rel">{pin(3, "40px", "-44px") if n == 0 else ""}<h2><small>{n + 1:02d}</small>{esc(g["label"])}</h2><ul class="e-grid">{tiles}</ul></section>'
    body = f'''{head()}<main><header class="e-intro rel">{pin(1, '70px', '-44px')}<div class="eyebrow">{esc(oc['allLabel'])}</div><h1>{esc(oc['title'])}</h1><p>{esc(pm['description'])}</p>
<div class="e-lab">{esc(D['offeringsContent']['helper']['needs'])}</div><div class="e-chips rel">{pin(2, '4px', '-44px')}{chips}</div></header>{groups}<div style="height:80px"></div></main>'''
    page('services', body, CATALOG_JS)


CATALOG_JS = '''
const chips = [...document.querySelectorAll('.e-chips button')];
chips.forEach(c => c.addEventListener('click', () => { chips.forEach(x => x.classList.toggle('on', x === c)); const f = c.dataset.f;
  document.querySelectorAll('.e-tile').forEach(t => t.classList.toggle('dim', !!f && !(t.dataset.need || '').split(' ').includes(f))); }));
if (Q.has('need')) chips[+Q.get('need')].click();
if (!STATIC && window.gsap) { gsap.registerPlugin(ScrollTrigger); gsap.utils.toArray('.e-grid, .e-map ol, .e-bundles').forEach(l => gsap.from(l.children, { y: 24, opacity: 0, stagger: .07, duration: .5, scrollTrigger: { trigger: l, start: 'top 82%' } })); }
'''


# ───────── 課程總覽：學習地圖 ─────────
def e_training():
    tc = D['offeringsContent']['training']
    theta = D['thetaTrainingCourses']
    oc = D['offeringsContent']['services']
    gifts = blocks(TB, '課綱', 'list')[1]['items']
    nodes = ''.join(f'<li><span class="dot">{n + 1}</span><div class="lv">{esc(c["level"])}</div><b>{esc(c["name"])}</b><p>{esc(D["courseBlurbs"][c["id"]])}</p><div class="pr">{esc(price_range(c["id"], True))}</div><div class="act"><a class="btn btn-gold sm">{esc(tc["enrollLabel"])} ↗</a><a class="d-link">{esc(oc["itemLabel"])} →</a></div></li>' for n, c in enumerate(theta))
    bmap = {1: gifts[0], 2: gifts[1], 3: gifts[2]}
    bund = ''
    for k, p, g in BOOKING['basicDNA'][1:5]:
        gk, gv = kv(bmap[g])
        bund += f'<li tabindex="0" class="{"on" if g == 3 else ""}"><i>{ic("gift")}</i><b>{esc(k)}</b><div class="pr">{nt(p)}</div><p><small>{esc(gk)}</small>{esc(gv)}</p></li>'
    reiki = ''.join(tile(c['id'], n + 1, c['ctaLink'], tc['enrollLabel'], oc['itemLabel'], code=f'E-C1{n}') for n, c in enumerate(D['certificationCourses']))
    ws = ''.join(tile(c['id'], 9, '', tc['enrollLabel'], oc['itemLabel'], code='E-C19') for c in D['workshopCourses'])
    ad = D['healerCertificationAddOn']
    a1, _, a2 = ad['name'].partition('｜')
    soon = f'<li class="e-tile soon"><div class="img">{ph("E-C20", "即將推出封面", "dark")}</div><div class="bd"><b>{esc(a1)}</b><small>{esc(a2)}</small><p>{esc(ad["objective"])}</p><div class="act"><span class="o-soon">{esc(tc["comingSoon"])}</span><a class="d-link">{esc(tc["notifyLabel"])} ↗</a></div></div></li>'
    body = f'''{head()}<main><header class="e-intro rel">{pin(1, '70px', '-44px')}<div class="eyebrow">{esc(tc['title'])}</div><h1>{esc(tc['heading'])}</h1><p>{esc(tc['description'])}</p></header>
<section class="e-shelf rel">{pin(2, '40px', '-44px')}<h2><small>01</small>{esc(tc['thetaTrack'])}</h2><div class="e-map"><ol>{nodes}</ol><div class="e-cred2"><i>{ic('badge-check')}</i>{esc(tc['credential'])}</div>
<ul class="e-bundles rel">{pin(3, '-10px', '-44px')}{bund}</ul></div></section>
<section class="e-shelf rel">{pin(4, '40px', '-44px')}<h2><small>02</small>{esc(tc['reikiTrack'])}</h2><ul class="e-grid">{reiki}</ul></section>
<section class="e-shelf"><h2><small>03</small>{esc(tc['workshopTrack'])}・{esc(tc['intuitionTrack'])}</h2><ul class="e-grid">{ws}{soon}</ul></section><div style="height:80px"></div></main>'''
    page('training', body, CATALOG_JS)


CSS = (pathlib.Path(__file__).parent / 'e.css.src').read_text()

if __name__ == '__main__':
    (OUT / 'e.css').write_text(CSS)
    for f in (e_service, e_course, e_services, e_training):
        f()
    print('ok')
