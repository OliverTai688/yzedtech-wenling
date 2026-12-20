# 產生三方向設計稿：mocks/{a,b,c}-{home,service,course,partners}.html
# 文字全部從 content.py（網站現有原文）取，不另寫；設計註記（藍色圖釘、素材編號）不是網站內容。
import pathlib
from content import *

OUT = pathlib.Path(__file__).parent / 'mocks'
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;500;700&family=Noto+Serif+TC:wght@600;700;900&display=swap" rel="stylesheet">'
GSAP = '<script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/gsap.min.js"></script><script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/ScrollTrigger.min.js"></script><script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/Flip.min.js"></script>'
EMB = 'assets/emblem-mark.svg'
OPEN = 'assets/emblem-open.svg'
NAV = ['關於豐盛之翼學苑', '療癒與培訓', '見證與實用內容']


def ph(code, note, cls='', h=None, img=EMB):
    style = f' style="min-height:{h}px"' if h else ''
    return f'<figure class="ph {cls}"{style}><img src="{img}" alt=""><figcaption>{code}｜{note}</figcaption></figure>'


def pin(n, top, left):
    return f'<span class="pin" style="top:{top};left:{left}">{n}</span>'


def head(dark=False):
    nav = ''.join(f'<a>{esc(x)}</a>' for x in NAV)
    return f'''<header class="site-head{' dark' if dark else ''}"><div class="wrap"><a class="brand"><img src="{EMB}" alt="">豐盛之翼學苑</a>
<nav class="nav">{nav}</nav><div class="head-cta"><a class="btn btn-silver">私訊諮詢</a><a class="btn btn-gold">商城</a></div></div></header>'''


FOOT = '<footer class="site-foot"><div class="wrap"><span>© 2026 豐盛之翼學苑</span><span>隱私權政策｜服務條款｜免責聲明</span></div></footer>'


def page(name, d, body, css, js=''):
    html = f'''<!doctype html><html lang="zh-Hant-TW"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{d.upper()} · {name}</title>{FONTS}<link rel="stylesheet" href="_base.css"><link rel="stylesheet" href="{d}.css"></head>
<body class="dir-{d}">{body}{FOOT}{GSAP}
<script>
// ?static=1：截圖用，略過動畫直接顯示最終畫面
const STATIC = new URLSearchParams(location.search).has('static') || matchMedia('(prefers-reduced-motion: reduce)').matches;
if (!STATIC && window.gsap) {{ gsap.registerPlugin(ScrollTrigger, Flip); {js} }}
</script></body></html>'''
    (OUT / f'{d}-{name}.html').write_text(html)


# ───────────────────────────── 共用片段 ─────────────────────────────
p1_lead_quote, p1_lead_p, p1_facts = p1['lead'][0]['text'], p1['lead'][1]['text'], p1['lead'][2]['items']
p1_plans = table(P1, '方案')
p1_steps, p1_steps_intro = steps(P1, '步驟')
p1_proof = proofs(P1)
p1_qa = qa(P1)
p1_sections = [s['title'] for s in p1['sections']]
pain = sec(P1, '理智上')['blocks']
pain_intro, pain_list = pain[0]['text'], pain[1]['items']
core = sec(P1, '服務原理')['blocks']
book = blocks(P1, '立即預約', 'link')[0]

tb_lead_quote, tb_lead_p, tb_facts = tb['lead'][0]['text'], tb['lead'][1]['text'], tb['lead'][2]['items']
tb_modules = [x['text'] for x in blocks(TB, '10 大', 'p') if x['text'].startswith('單元')]
tb_modules_intro = blocks(TB, '10 大', 'p')[0]['text']
tb_upgrade = table(TB, '核心原理')
tb_price = table(TB, '課程資訊')
tb_proof = proofs(TB)
tb_secs = [s['title'] for s in tb['sections']]


def split_fact(s):
    k, _, v = s.partition('：')
    return k, v


def plan_parts(row):
    # 方案名稱「方案 A：【微光啟航】」→（方案 A，【微光啟航】）
    k, _, v = row[0].partition('：')
    return k, v


def module_parts(s):
    k, _, v = s.partition('：')
    title, _, desc = v.partition(' ')
    return k, title, desc


# ═════════════════════════════ A 金光編輯 ═════════════════════════════
A_CSS = '''
.dir-a { background: #FCF5E6; }
.a-hero { padding: 72px 0 40px; }
.a-hero .wrap { display: grid; grid-template-columns: 1.05fr .95fr; gap: 64px; align-items: end; }
.a-kicker { display: flex; gap: 14px; align-items: center; font-size: 13px; color: var(--gold-700); letter-spacing: .16em; margin-bottom: 26px; }
.a-kicker::before { content: ""; width: 48px; height: 1px; background: var(--gold-600); }
.a-h1 { font-size: 56px; line-height: 1.22; font-weight: 900; }
.a-h1 em { font-style: normal; color: var(--gold-600); }
.a-quote { font: 600 22px/1.7 var(--serif); color: #5A4126; margin: 28px 0 32px; padding-left: 22px; border-left: 2px solid var(--gold-300); }
.a-actions { display: flex; gap: 12px; }
.a-hero .ph { min-height: 520px; border-radius: 4px 160px 4px 4px; }
.a-facts { border-top: 1px solid #E7D3A3; border-bottom: 1px solid #E7D3A3; margin-top: 56px; }
.a-facts .wrap { display: grid; grid-template-columns: repeat(3, 1fr); }
.a-fact { padding: 26px 28px; border-left: 1px solid #E7D3A3; }
.a-fact:first-child { border-left: 0; padding-left: 0; }
.a-fact b { display: block; font: 700 13px var(--sans); letter-spacing: .14em; color: var(--gold-700); margin-bottom: 6px; }
.a-fact span { font: 600 17px/1.6 var(--serif); }
.a-body { padding: 88px 0; }
.a-body .wrap { display: grid; grid-template-columns: 260px 1fr; gap: 72px; align-items: start; }
.a-toc { position: sticky; top: 100px; font-size: 14px; }
.a-toc ol { list-style: none; border-left: 1px solid #E7D3A3; }
.a-toc li { padding: 9px 0 9px 18px; color: #8A775F; position: relative; }
.a-toc li.on { color: var(--fg); font-weight: 700; }
.a-toc li.on::before { content: ""; position: absolute; left: -2px; top: 10px; bottom: 10px; width: 3px; background: var(--gold-500); border-radius: 2px; }
.a-toc .num { font: 700 12px var(--serif); color: var(--gold-600); margin-right: 10px; }
.a-ch { margin-bottom: 96px; }
.a-ch-no { font: 900 64px/1 var(--serif); color: transparent; -webkit-text-stroke: 1px var(--gold-300); }
.a-ch h2 { font-size: 34px; margin: 10px 0 22px; }
.a-pull { font: 600 26px/1.65 var(--serif); color: #3B2A16; max-width: 30em; }
.a-more { margin-top: 18px; display: inline-flex; gap: 8px; align-items: center; font-size: 14px; color: var(--gold-700); border-bottom: 1px solid var(--gold-300); padding-bottom: 2px; }
.a-list2 { display: grid; grid-template-columns: 1fr 1fr; gap: 0 40px; margin-top: 30px; }
.a-list2 li { list-style: none; padding: 16px 0; border-top: 1px solid #EAD9AE; font-size: 15px; }
.a-list2 li b { font-family: var(--serif); }
.a-plans { display: grid; grid-template-columns: repeat(3, 1fr); gap: 0; border: 1px solid #E2CB92; margin-top: 30px; }
.a-plan { padding: 34px 30px; border-left: 1px solid #E2CB92; background: #FFFBF0; }
.a-plan:first-child { border-left: 0; }
.a-plan.hot { background: #fff; box-shadow: inset 0 3px 0 var(--gold-500); }
.a-plan .k { font-size: 13px; letter-spacing: .14em; color: var(--gold-700); }
.a-plan h3 { font-size: 24px; margin: 6px 0 18px; }
.a-plan .min { font: 900 64px/1 var(--serif); color: var(--gold-600); }
.a-plan .min small { font: 600 16px var(--sans); color: var(--muted); margin-left: 6px; }
.a-plan .price { font: 700 22px var(--serif); margin: 14px 0 16px; }
.a-plan p { font-size: 14px; color: #5E4B35; }
.a-steps { counter-reset: s; margin-top: 30px; display: grid; grid-template-columns: repeat(4, 1fr); gap: 28px; }
.a-step { border-top: 2px solid var(--gold-300); padding-top: 18px; }
.a-step b { font: 700 18px/1.5 var(--serif); display: block; margin-bottom: 8px; }
.a-step p { font-size: 14px; color: #5E4B35; }
.a-proof { margin-top: 30px; display: grid; gap: 56px; }
.a-proof figure { display: grid; grid-template-columns: 180px 1fr; gap: 36px; }
.a-proof .cat { font-size: 13px; color: var(--gold-700); letter-spacing: .12em; border-top: 1px solid var(--gold-300); padding-top: 12px; }
.a-proof blockquote { font: 600 24px/1.7 var(--serif); }
.a-proof figcaption.sig { position: static; margin-top: 14px; font: 500 14px var(--sans); color: var(--muted); background: none; border: 0; padding: 0; }
.a-faq { margin-top: 26px; display: grid; grid-template-columns: 1fr 1fr; gap: 0 48px; }
.a-faq div { padding: 22px 0; border-top: 1px solid #EAD9AE; font: 600 17px/1.6 var(--serif); display: flex; justify-content: space-between; gap: 18px; }
.a-faq div::after { content: "+"; color: var(--gold-600); font-family: var(--sans); }
.a-end { background: var(--inverse); color: var(--inverse-fg); padding: 96px 0; text-align: center; }
.a-end h2 { font-size: 40px; margin-bottom: 26px; color: #FBE7BE; }
/* 首頁 */
.a-home-hero { min-height: 640px; display: grid; grid-template-columns: 1fr 1fr; }
.a-home-hero .copy { padding: 96px 64px 64px max(24px, calc((100vw - 1200px) / 2)); display: flex; flex-direction: column; justify-content: center; }
.a-home-hero .ph { border-radius: 0; min-height: 640px; }
.a-index { padding: 96px 0; }
.a-index-grid { display: grid; grid-template-columns: repeat(4, 1fr); border-top: 1px solid #E2CB92; margin-top: 40px; }
.a-index-grid a { padding: 30px 24px 34px 0; border-right: 1px solid #E2CB92; margin-right: 24px; }
.a-index-grid a:last-child { border-right: 0; }
.a-index-grid .n { font: 900 48px/1 var(--serif); color: var(--gold-300); }
.a-index-grid h3 { font-size: 22px; margin: 18px 0 12px; }
.a-index-grid p { font-size: 15px; color: #5E4B35; }
.a-trust { display: flex; gap: 40px; margin-top: 36px; font: 600 15px/1.5 var(--serif); color: #5A4126; }
.a-trust span { border-top: 1px solid var(--gold-300); padding-top: 12px; max-width: 15em; }
/* 課程 */
.a-modules { columns: 2; column-gap: 56px; margin-top: 30px; }
.a-modules div { break-inside: avoid; padding: 16px 0; border-top: 1px solid #EAD9AE; display: grid; grid-template-columns: 82px 1fr; }
.a-modules .k { font: 700 13px var(--serif); color: var(--gold-600); padding-top: 3px; }
.a-modules b { font: 700 17px var(--serif); display: block; }
.a-modules p { font-size: 14px; color: #5E4B35; }
.a-table { width: 100%; border-collapse: collapse; margin-top: 30px; font-size: 15px; }
.a-table th { text-align: left; font: 700 13px var(--sans); letter-spacing: .12em; color: var(--gold-700); padding: 12px 16px; border-bottom: 2px solid var(--gold-300); }
.a-table td { padding: 18px 16px; border-bottom: 1px solid #EAD9AE; vertical-align: top; }
.a-table td:first-child { font: 700 17px var(--serif); width: 20%; }
/* 夥伴 */
.a-team { display: grid; grid-template-columns: repeat(12, 1fr); gap: 40px 32px; margin-top: 48px; }
.a-member { grid-column: span 4; }
.a-member.big { grid-column: span 6; }
.a-member .ph { min-height: 320px; border-radius: 4px 90px 4px 4px; }
.a-member.big .ph { min-height: 420px; }
.a-member h3 { font-size: 24px; margin-top: 18px; }
.a-member .role { font-size: 13px; color: var(--gold-700); letter-spacing: .1em; }
.a-member blockquote { font: 600 17px/1.7 var(--serif); margin-top: 10px; color: #4B3720; }
@media (max-width: 767px) {
  .a-hero { padding: 36px 0 24px; } .a-hero .wrap { grid-template-columns: 1fr; gap: 28px; }
  .a-h1 { font-size: 34px; } .a-quote { font-size: 18px; } .a-hero .ph { min-height: 300px; order: -1; border-radius: 4px 90px 4px 4px; }
  .a-actions { flex-direction: column; } .a-actions .btn { justify-content: center; }
  .a-facts .wrap { grid-template-columns: 1fr; } .a-fact { border-left: 0; padding: 16px 0; border-top: 1px solid #E7D3A3; } .a-fact:first-child { border-top: 0; }
  .a-body { padding: 48px 0; } .a-body .wrap { grid-template-columns: 1fr; gap: 0; }
  .a-toc { position: sticky; top: 68px; z-index: 20; background: #FCF5E6; margin: 0 -20px 30px; padding: 10px 20px; overflow-x: auto; border-bottom: 1px solid #E7D3A3; }
  .a-toc ol { display: flex; gap: 18px; border: 0; white-space: nowrap; } .a-toc li { padding: 4px 0; } .a-toc li.on::before { left: 0; right: 0; top: auto; bottom: -6px; width: auto; height: 2px; }
  .a-ch { margin-bottom: 64px; } .a-ch-no { font-size: 44px; } .a-ch h2 { font-size: 26px; } .a-pull { font-size: 20px; }
  .a-list2, .a-plans, .a-steps, .a-faq { grid-template-columns: 1fr; } .a-plan { border-left: 0; border-top: 1px solid #E2CB92; }
  .a-proof figure { grid-template-columns: 1fr; gap: 12px; } .a-proof blockquote { font-size: 19px; }
  .a-home-hero { grid-template-columns: 1fr; min-height: 0; } .a-home-hero .copy { padding: 36px 20px; } .a-home-hero .ph { min-height: 300px !important; order: -1; }
  .a-trust { flex-direction: column; gap: 14px; } .a-index { padding: 56px 0; } .a-index-grid { grid-template-columns: 1fr; } .a-index-grid a { border-right: 0; border-bottom: 1px solid #E2CB92; margin-right: 0; padding: 22px 0; }
  .a-modules { columns: 1; } .a-table { font-size: 13px; } .a-team { grid-template-columns: 1fr; } .a-member, .a-member.big { grid-column: auto; }
}
'''


def a_service():
    facts = ''.join(f'<div class="a-fact"><b>{esc(k)}</b><span>{esc(v)}</span></div>' for k, v in map(split_fact, p1_facts))
    toc = ''.join(f'<li class="{"on" if i == 0 else ""}"><span class="num">{i + 1:02d}</span>{esc(t)}</li>' for i, t in enumerate(p1_sections))
    pains = ''.join(f'<li><b>{esc(split_fact(x)[0])}</b>：{esc(split_fact(x)[1])}</li>' for x in pain_list)
    plans = ''
    for i, r in enumerate(p1_plans['rows']):
        k, name = plan_parts(r)
        plans += f'<div class="a-plan{" hot" if i == 1 else ""}"><div class="k">{esc(k)}</div><h3>{esc(name)}</h3><div class="min">{esc(r[1].split()[0])}<small>{esc(r[1].split()[1])}</small></div><div class="price">{esc(r[2])}</div><p>{esc(r[3])}</p></div>'
    stp = ''.join(f'<div class="a-step"><b>{esc(s["t"])}</b><p>{esc(s["d"])}</p></div>' for s in p1_steps)
    prf = ''.join(f'<figure><div class="cat">{esc(x["cat"])}</div><div><blockquote>{esc(x["quote"])}</blockquote><figcaption class="sig">{esc(x["sig"])}</figcaption></div></figure>' for x in p1_proof)
    faq = ''.join(f'<div>{esc(q["q"])}</div>' for q in p1_qa[:6])
    body = f'''{head()}
<main>
<section class="a-hero rel">{pin(1, '90px', '46%')}<div class="wrap"><div>
  <div class="a-kicker">{esc(labels['serviceBack'])}</div>
  <h1 class="a-h1">{esc(p1['title'].split('｜')[0].strip())}<br><em>{esc(p1['title'].split('｜')[1].strip())}</em></h1>
  <p class="a-quote">{esc(p1_lead_quote)}</p>
  <div class="a-actions"><a class="btn btn-gold">立即預約 ↗</a><a class="btn btn-silver">{esc(labels['lineLabel'])}</a></div>
</div>{ph('A-S01', '服務主視覺：渡口晨光，直式 4:5', h=520)}</div></section>
<section class="a-facts rel">{pin(2, '-12px', '4%')}<div class="wrap">{facts}</div></section>
<section class="a-body"><div class="wrap">
<aside class="a-toc rel">{pin(3, '-10px', '-30px')}<ol>{toc}</ol></aside>
<div>
  <article class="a-ch rel">{pin(4, '0', '-40px')}<div class="a-ch-no">01</div><h2>{esc(p1_sections[0])}</h2>
    <p class="a-pull">{esc(pain_intro)}</p><ul class="a-list2">{pains}</ul></article>
  <article class="a-ch"><div class="a-ch-no">02</div><h2>{esc(p1_sections[1])}</h2>
    <p class="a-pull">{esc(first(core[1]['text']))}</p><a class="a-more">＋ {esc(core[0]['text'])}</a></article>
  <article class="a-ch rel">{pin(5, '0', '-40px')}<div class="a-ch-no">03</div><h2>{esc(p1_sections[2])}</h2><div class="a-plans">{plans}</div></article>
  <article class="a-ch"><div class="a-ch-no">04</div><h2>{esc(p1_sections[3])}</h2><p class="muted">{esc(p1_steps_intro)}</p><div class="a-steps">{stp}</div></article>
  <article class="a-ch rel">{pin(6, '0', '-40px')}<div class="a-ch-no">05</div><h2>{esc(p1_sections[4])}</h2><div class="a-proof">{prf}</div></article>
  <article class="a-ch"><div class="a-ch-no">06</div><h2>{esc(p1_sections[5])}</h2><div class="a-faq">{faq}</div></article>
</div></div></section>
<section class="a-end"><div class="wrap"><img src="{EMB}" alt="" style="width:64px;margin:0 auto 22px"><h2>{esc(p1_sections[-1])}</h2><a class="btn btn-gold">立即預約 ↗</a></div></section>
</main>'''
    js = '''
gsap.utils.toArray('.a-ch h2, .a-pull, .a-plan, .a-step, .a-proof figure').forEach(el => gsap.from(el, { y: 24, opacity: 0, duration: .7, ease: 'power2.out', scrollTrigger: { trigger: el, start: 'top 85%' } }));
gsap.from('.a-hero .ph', { clipPath: 'inset(100% 0 0 0)', duration: 1.2, ease: 'power3.inOut' });
const items = gsap.utils.toArray('.a-toc li');
gsap.utils.toArray('.a-ch').forEach((ch, i) => ScrollTrigger.create({ trigger: ch, start: 'top 40%', end: 'bottom 40%', onToggle: s => s.isActive && items.forEach((li, j) => li.classList.toggle('on', j === i)) }));
'''
    page('service', 'a', body, A_CSS, js)


def a_home():
    idx = ''.join(f'<a><div class="n">0{i + 1}</div><h3>{esc(n["title"])}</h3><p>{esc(n["startingPoint"])}</p></a>' for i, n in enumerate(needs))
    trust = ''.join(f'<span>{esc(t)}</span>' for t in hero['trustBadges'])
    body = f'''{head()}
<main>
<section class="a-home-hero rel">{pin(1, '120px', '44%')}<div class="copy"><div class="a-kicker">{esc(hero['eyebrow'])}</div>
<h1 class="a-h1">{esc(hero['headlineLines'][0])}<br><em>{esc(hero['headlineLines'][1])}</em></h1>
<p class="a-quote">{esc(first(hero['description']))}</p>
<div class="a-actions"><a class="btn btn-gold">{esc(hero['primaryCta']['label'])} →</a><a class="btn btn-silver">{esc(hero['secondaryCta']['label'])}</a></div>
<div class="a-trust">{trust}</div></div>{ph('A-H01', '首頁主視覺：金翼晨光，橫式 4:5 右半版', h=640, img=OPEN)}</section>
<section class="a-index rel">{pin(2, '70px', '4%')}<div class="wrap"><div class="a-kicker">02</div>
<h2 style="font-size:36px">{esc(D['needEntriesIntro']['heading'])}</h2>
<div class="a-index-grid">{idx}</div></div></section>
</main>'''
    js = "gsap.from('.a-index-grid a', { y: 30, opacity: 0, stagger: .08, duration: .7, scrollTrigger: { trigger: '.a-index-grid', start: 'top 80%' } });"
    page('home', 'a', body, A_CSS, js)


def a_course():
    facts = ''.join(f'<div class="a-fact"><b>{esc(k)}</b><span>{esc(v)}</span></div>' for k, v in map(split_fact, tb_facts[:3]))
    toc = ''.join(f'<li class="{"on" if i == 3 else ""}"><span class="num">{i + 1:02d}</span>{esc(t)}</li>' for i, t in enumerate(tb_secs))
    mods = ''.join(f'<div><span class="k">{esc(k)}</span><div><b>{esc(t)}</b><p>{esc(d)}</p></div></div>' for k, t, d in map(module_parts, tb_modules))
    up = ''.join(f'<tr>{"".join(f"<td>{esc(c)}</td>" for c in r)}</tr>' for r in tb_upgrade['rows'])
    pr = ''.join(f'<tr>{"".join(f"<td>{esc(c)}</td>" for c in r)}</tr>' for r in tb_price['rows'])
    t1, _, t2 = tb['title'].partition('｜')
    body = f'''{head()}
<main>
<section class="a-hero rel">{pin(1, '90px', '46%')}<div class="wrap"><div>
  <div class="a-kicker">{esc(labels['courseBack'])}</div><h1 class="a-h1" style="font-size:46px">{esc(t1.strip())}<br><em>{esc(t2.strip())}</em></h1>
  <p class="a-quote">{esc(tb_lead_quote)}</p><div class="a-actions"><a class="btn btn-gold">{esc(labels['courseCta'])} ↗</a><a class="btn btn-silver">{esc(labels['lineLabel'])}</a></div>
</div>{ph('A-T01', '課程主視覺：教室晨光與教材，直式', h=480)}</div></section>
<section class="a-facts"><div class="wrap">{facts}</div></section>
<section class="a-body"><div class="wrap"><aside class="a-toc"><ol>{toc}</ol></aside><div>
  <article class="a-ch rel">{pin(2, '0', '-40px')}<div class="a-ch-no">03</div><h2>{esc(tb_secs[2])}</h2><table class="a-table"><tr>{"".join(f"<th>{esc(h)}</th>" for h in tb_upgrade['header'])}</tr>{up}</table></article>
  <article class="a-ch rel">{pin(3, '0', '-40px')}<div class="a-ch-no">04</div><h2>{esc(tb_secs[3])}</h2><p class="muted">{esc(tb_modules_intro)}</p><div class="a-modules">{mods}</div></article>
  <article class="a-ch"><div class="a-ch-no">07</div><h2>{esc(tb_secs[6])}</h2><table class="a-table"><tr>{"".join(f"<th>{esc(h)}</th>" for h in tb_price['header'])}</tr>{pr}</table></article>
</div></div></section></main>'''
    page('course', 'a', body, A_CSS)


def a_partners():
    cards = ''
    for i, m in enumerate(members):
        cards += f'<div class="a-member{" big" if i < 2 else ""}">{ph(f"A-P0{i + 1}", "師資照片（待提供）＋金色描邊外框")}<div class="role" style="margin-top:16px">{esc(m["role"])}</div><h3>{esc(m["name"])}</h3><blockquote>{esc(m["quote"])}</blockquote><a class="a-more">＋ {esc(m["blocks"][0]["label"])}</a></div>'
    body = f'''{head()}
<main><section class="a-hero rel">{pin(1, '60px', '50%')}<div class="wrap" style="grid-template-columns:1fr;"><div>
<div class="a-kicker">{esc(team['tagline'])}</div><h1 class="a-h1">{esc(team['title'])}</h1><p class="a-quote" style="max-width:40em">{esc(team['intro'])}</p></div></div></section>
<section style="padding-bottom:96px" class="rel">{pin(2, '30px', '4%')}<div class="wrap"><div class="a-team">{cards}</div></div></section></main>'''
    page('partners', 'a', body, A_CSS)


# ═════════════════════════════ B 豐盛旅程 ═════════════════════════════
B_CSS = '''
.dir-b { background: #F9EBCF; }
.b-dark { background: radial-gradient(80% 60% at 50% 0%, rgba(240,200,117,.28), transparent 60%), linear-gradient(180deg, #1E130A, #2C1C0E 70%, #3B2614); color: var(--inverse-fg); }
.b-hero { min-height: 760px; position: relative; overflow: hidden; display: grid; place-items: center; text-align: center; }
.b-hero .ph { position: absolute; inset: 0; border-radius: 0; opacity: .75; }
.b-hero .ph > img { position: absolute; right: 6%; bottom: 8%; width: 22%; opacity: .35; }
.b-hero .inner { position: relative; z-index: 2; max-width: 820px; padding: 0 24px; }
.b-hero h1 { font-size: 58px; font-weight: 900; color: #FFF1CF; text-shadow: 0 6px 40px rgba(0,0,0,.4); }
.b-hero .q { font: 600 22px/1.7 var(--serif); color: #F0D9A8; margin: 22px 0 34px; }
.b-route { position: sticky; top: 68px; z-index: 40; background: rgba(30,19,10,.92); backdrop-filter: blur(8px); border-bottom: 1px solid rgba(240,200,117,.25); }
.b-route .wrap { display: flex; align-items: center; height: 64px; gap: 0; }
.b-stop { flex: 1; display: flex; align-items: center; gap: 10px; color: #BFA77C; font-size: 13px; position: relative; }
.b-stop i { width: 12px; height: 12px; border-radius: 50%; border: 2px solid #8C7146; flex: none; }
.b-stop.done i { background: var(--inverse-accent); border-color: var(--inverse-accent); }
.b-stop.on { color: #FFE7B0; font-weight: 700; } .b-stop.on i { background: #FFE7B0; border-color: #FFE7B0; box-shadow: 0 0 0 6px rgba(255,231,176,.18); }
.b-stop::after { content: ""; flex: 1; height: 1px; background: linear-gradient(90deg, #8C7146, transparent); margin: 0 10px; }
.b-stop:last-child::after { display: none; }
.b-station { min-height: 780px; display: grid; align-items: center; padding: 96px 0; position: relative; }
.b-station .wrap { display: grid; grid-template-columns: 1fr 1fr; gap: 72px; align-items: center; }
.b-no { font: 700 14px var(--sans); letter-spacing: .3em; color: var(--gold-600); }
.b-dark .b-no { color: var(--inverse-accent); }
.b-station h2 { font-size: 42px; margin: 14px 0 22px; }
.b-big { font: 600 24px/1.7 var(--serif); }
.b-pills { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 26px; }
.b-pills span { padding: 10px 16px; border-radius: 999px; background: rgba(255,253,240,.7); border: 1px solid var(--border); font-size: 14px; }
.b-dark .b-pills span { background: rgba(255,231,176,.08); border-color: rgba(240,200,117,.3); }
.b-sea { position: relative; height: 420px; }
.b-sea svg { position: absolute; inset: 0; width: 100%; height: 100%; }
.b-port { position: absolute; width: 270px; padding: 22px 22px 20px; border-radius: 20px; background: rgba(255,253,240,.96); box-shadow: var(--shadow); color: var(--fg); }
.b-port .k { font-size: 12px; color: var(--gold-700); letter-spacing: .12em; }
.b-port h3 { font-size: 21px; margin: 4px 0 6px; }
.b-port .m { font: 900 34px/1 var(--serif); color: var(--gold-600); }
.b-port .m small { font: 500 14px var(--sans); color: var(--muted); }
.b-port .p { font: 700 18px var(--serif); margin-top: 6px; }
.b-port.hot { outline: 2px solid var(--gold-500); }
.b-track { display: flex; gap: 28px; padding: 0 max(24px, calc((100vw - 1200px) / 2)); overflow: hidden; margin-top: 44px; }
.b-card { flex: 0 0 380px; min-height: 300px; padding: 34px 30px; border-radius: 26px; background: #FFFBF0; border: 1px solid var(--border); position: relative; }
.b-card .n { font: 900 72px/1 var(--serif); color: var(--gold-100); position: absolute; right: 22px; top: 16px; }
.b-card b { font: 700 21px/1.5 var(--serif); display: block; margin: 64px 0 12px; }
.b-card p { font-size: 15px; color: #5E4B35; }
.b-quotes { display: grid; grid-template-columns: 1.3fr 1fr; gap: 28px; margin-top: 40px; }
.b-q { padding: 36px; border-radius: 26px; background: rgba(255,231,176,.07); border: 1px solid rgba(240,200,117,.25); }
.b-q .cat { font-size: 12px; letter-spacing: .14em; color: var(--inverse-accent); }
.b-q h3 { font-size: 22px; color: #FFE7B0; margin: 8px 0 12px; }
.b-q p { color: #E9D5AE; font-size: 15px; }
.b-q .sig { margin-top: 14px; font-size: 13px; color: #BFA77C; }
.b-q.big p { font: 600 20px/1.75 var(--serif); }
.b-dest { text-align: center; padding: 120px 0; }
.b-dest h2 { font-size: 44px; color: #FFE7B0; margin: 16px 0 28px; }
/* 首頁 */
.b-compass { position: relative; width: 560px; height: 560px; margin: 0 auto; }
.b-compass .ring { position: absolute; inset: 0; border-radius: 50%; border: 1px solid rgba(240,200,117,.35); }
.b-compass .ring.r2 { inset: 70px; } .b-compass .ring.r3 { inset: 160px; border-style: dashed; }
.b-compass img.c { position: absolute; inset: 200px; width: 160px; }
.b-needle { position: absolute; left: 50%; top: 50%; width: 4px; height: 210px; background: linear-gradient(#FFE7B0, transparent); transform-origin: 50% 0; transform: translateX(-50%) rotate(-45deg); border-radius: 4px; }
.b-q4 { position: absolute; width: 200px; text-align: center; color: #E9D5AE; }
.b-q4 b { display: block; font: 700 20px var(--serif); color: #FFE7B0; margin-bottom: 4px; }
.b-q4.on b { color: #fff; text-shadow: 0 0 18px rgba(255,231,176,.8); }
.b-q4 span { font-size: 13px; }
/* 課程：學習地圖 */
.b-map { position: relative; margin-top: 56px; display: grid; grid-template-columns: repeat(5, 1fr); gap: 56px 24px; }
.b-node { position: relative; padding-top: 58px; }
.b-node i { position: absolute; top: 0; left: 0; width: 40px; height: 40px; border-radius: 50%; background: #FFFBF0; border: 2px solid var(--gold-500); display: grid; place-items: center; font: 700 15px var(--serif); color: var(--gold-700); font-style: normal; }
.b-node.on i { background: var(--gold-500); color: #fff; box-shadow: 0 0 0 8px rgba(201,134,46,.18); }
.b-node b { font: 700 17px/1.5 var(--serif); display: block; }
.b-node p { font-size: 13px; color: #5E4B35; }
.b-map::before { content: ""; position: absolute; top: 20px; left: 20px; right: 0; height: 2px; background: repeating-linear-gradient(90deg, var(--gold-300) 0 8px, transparent 8px 14px); }
.b-map .row2 { }
/* 夥伴：星圖 */
.b-stars { position: relative; height: 680px; margin-top: 30px; }
.b-star { position: absolute; width: 190px; text-align: center; }
.b-star .av { width: 108px; height: 108px; margin: 0 auto 12px; border-radius: 50%; min-height: 0; box-shadow: 0 0 0 6px rgba(240,200,117,.18), 0 0 40px rgba(240,200,117,.35); }
.b-star .av figcaption { display: none; }
.b-star b { font: 700 19px var(--serif); color: #FFE7B0; display: block; }
.b-star span { font-size: 12px; color: #CDB487; }
.b-panel { position: absolute; right: 0; top: 60px; width: 380px; padding: 30px; border-radius: 24px; background: #FFFBF0; color: var(--fg); box-shadow: 0 30px 60px -20px rgba(0,0,0,.5); }
.b-panel h3 { font-size: 26px; } .b-panel .role { font-size: 13px; color: var(--gold-700); }
.b-panel blockquote { font: 600 17px/1.7 var(--serif); margin: 14px 0; }
.b-panel li { font-size: 14px; margin: 6px 0 6px 18px; color: #5E4B35; }
@media (max-width: 767px) {
  .b-hero { min-height: 620px; } .b-hero h1 { font-size: 34px; } .b-hero .q { font-size: 18px; }
  .b-route .wrap { overflow-x: auto; gap: 18px; } .b-stop { flex: none; } .b-stop::after { display: none; } .b-stop:not(.on) span { display: none; }
  .b-station { min-height: 0; padding: 64px 0; } .b-station .wrap { grid-template-columns: 1fr; gap: 32px; } .b-station h2 { font-size: 28px; } .b-big { font-size: 19px; }
  .b-sea { height: auto; display: grid; gap: 14px; } .b-sea svg { display: none; } .b-port { position: static; width: auto; }
  .b-track { padding: 0 20px; overflow-x: auto; } .b-card { flex-basis: 78vw; }
  .b-quotes { grid-template-columns: 1fr; } .b-dest h2 { font-size: 30px; }
  .b-station .wrap { grid-template-columns: 1fr !important; } .b-port { position: static !important; }
  .b-compass { width: 300px; height: 300px; } .b-compass .ring.r2 { inset: 40px; } .b-compass .ring.r3 { inset: 90px; } .b-compass img.c { inset: 100px; width: 100px; } .b-needle { height: 120px; } .b-q4 { display: none; }
  .b-map { grid-template-columns: 1fr 1fr; gap: 28px 16px; } .b-map::before { display: none; }
  .b-stars { height: auto; display: grid; grid-template-columns: 1fr 1fr; gap: 24px; } .b-stars > img { display: none; } .b-star { position: static; width: auto; } .b-panel { position: relative; width: auto; grid-column: span 2; top: 0; }
}
'''

ROUTE = ['卡點', '原理', '方案', '步驟', '見證', '預約']  # 站名取自確認稿各段標題的關鍵字：需客戶確認（見 docx 待確認）


def b_route(on):
    return '<nav class="b-route note-new"><div class="wrap">' + ''.join(
        f'<div class="b-stop{" on" if i == on else (" done" if i < on else "")}"><i></i><span>{esc(t)}</span></div>' for i, t in enumerate(p1_sections[:5] + [p1_sections[-1]])) + '</div></nav>'


def b_service():
    pains = ''.join(f'<span>{esc(split_fact(x)[0])}</span>' for x in pain_list)
    pos = [('8%', '58%'), ('36%', '18%'), ('66%', '50%')]
    ports = ''
    for i, r in enumerate(p1_plans['rows']):
        k, name = plan_parts(r)
        ports += f'<div class="b-port{" hot" if i == 1 else ""}" style="left:{pos[i][0]};top:{pos[i][1]}"><div class="k">{esc(k)}</div><h3>{esc(name)}</h3><div class="m">{esc(r[1].split()[0])}<small> {esc(r[1].split()[1])}</small></div><div class="p">{esc(r[2])}</div></div>'
    cards = ''.join(f'<div class="b-card"><div class="n">{i + 1}</div><b>{esc(s["t"])}</b><p>{esc(s["d"])}</p></div>' for i, s in enumerate(p1_steps))
    q = p1_proof
    quotes = f'<div class="b-q big"><div class="cat">{esc(q[0]["cat"])}</div><h3>{esc(q[0]["head"])}</h3><p>{esc(q[0]["quote"])}</p><div class="sig">{esc(q[0]["sig"])}</div></div><div style="display:grid;gap:28px">' + ''.join(
        f'<div class="b-q"><div class="cat">{esc(x["cat"])}</div><h3>{esc(x["head"])}</h3><div class="sig">{esc(x["sig"])}</div></div>' for x in q[1:]) + '</div>'
    body = f'''{head()}
<main>
<section class="b-hero b-dark rel">{ph('B-S01', '全幅背景：夜色渡口與一道金光，16:9，可做緩慢推近', 'dark')}{pin(1, '120px', '20%')}
<div class="inner"><div class="b-no">{esc(labels['serviceBack'])}</div><h1>{esc(p1['title'].split('｜')[0].strip())}</h1><p class="q">{esc(p1_lead_quote)}</p><a class="btn btn-gold">立即預約 ↗</a></div></section>
<div class="rel">{b_route(2)}{pin(2, '18px', '1%')}</div>
<section class="b-station rel">{pin(3, '90px', '4%')}<div class="wrap"><div><div class="b-no">01 ／ 06</div><h2>{esc(p1_sections[0])}</h2><p class="b-big">{esc(pain_intro)}</p><div class="b-pills">{pains}</div></div>
{ph('B-S02', '小船在漩渦中打轉的金線插畫（呼應原文比喻）', h=440)}</div></section>
<section class="b-station b-dark rel">{pin(4, '90px', '4%')}<div class="wrap" style="grid-template-columns:.8fr 1.2fr"><div><div class="b-no">03 ／ 06</div><h2>{esc(p1_sections[2])}</h2><p class="b-big" style="color:#E9D5AE">{esc(p1_plans and blocks(P1, '方案', 'p')[0]['text'])}</p></div>
<div class="b-sea"><svg viewBox="0 0 700 420" fill="none"><path class="b-path" d="M20 360 C 160 330, 180 120, 330 140 S 560 330, 690 210" stroke="#F0C875" stroke-width="2.5" stroke-dasharray="6 8"/></svg>{ports}</div></div></section>
<section class="b-station rel" style="display:block">{pin(5, '90px', '4%')}<div class="wrap" style="display:block"><div class="b-no">04 ／ 06</div><h2>{esc(p1_sections[3])}</h2><p class="muted">{esc(p1_steps_intro)}</p></div><div class="b-track">{cards}</div></section>
<section class="b-station b-dark rel" style="display:block">{pin(6, '90px', '4%')}<div class="wrap" style="display:block"><div class="b-no">05 ／ 06</div><h2>{esc(p1_sections[4])}</h2><div class="b-quotes">{quotes}</div></div></section>
<section class="b-dest b-dark"><img src="{OPEN}" alt="" style="width:200px;margin:0 auto"><div class="b-no" style="margin-top:20px">06 ／ 06</div><h2>{esc(p1_sections[-1])}</h2><a class="btn btn-gold">立即預約 ↗</a></section>
</main>'''
    js = '''
// 金色航線隨捲動畫出（stroke-dashoffset），三個渡口依序浮現
const path = document.querySelector('.b-path'); const L = path.getTotalLength();
gsap.set(path, { strokeDasharray: L, strokeDashoffset: L });
gsap.timeline({ scrollTrigger: { trigger: '.b-sea', start: 'top 70%', end: 'bottom 40%', scrub: true } })
  .to(path, { strokeDashoffset: 0, ease: 'none' }).from('.b-port', { y: 30, opacity: 0, stagger: .3 }, 0);
// 四個步驟：橫向捲動（桌機才釘住）
ScrollTrigger.matchMedia({ '(min-width: 768px)': () => {
  const track = document.querySelector('.b-track');
  gsap.to(track, { x: () => -(track.scrollWidth - innerWidth + 48), ease: 'none',
    scrollTrigger: { trigger: track.parentElement, start: 'top 15%', end: () => '+=' + track.scrollWidth, scrub: 1, pin: true, invalidateOnRefresh: true } });
} });
// 路線列：目前在哪一站
const stops = gsap.utils.toArray('.b-stop');
gsap.utils.toArray('.b-station').forEach((s, i) => ScrollTrigger.create({ trigger: s, start: 'top 50%', end: 'bottom 50%', onToggle: st => st.isActive && stops.forEach((el, j) => { el.classList.toggle('on', j === i); el.classList.toggle('done', j < i); }) }));
'''
    page('service', 'b', body, B_CSS, js)


def b_home():
    pos = [('0', '20px'), ('200px', '250px'), ('0', '480px'), ('-200px', '250px')]
    q4 = ''.join(f'<div class="b-q4{" on" if i == 1 else ""}" style="left:calc(50% - 100px + {pos[i][0]});top:{pos[i][1]}"><b>{esc(n["shortLabel"])}</b><span>{esc(n["title"])}</span></div>' for i, n in enumerate(needs))
    n = needs[1]
    body = f'''{head()}
<main>
<section class="b-hero b-dark rel">{ph('B-H01', '全幅背景：金翼在夜空展開，16:9，可做緩慢推近', 'dark', img=OPEN)}{pin(1, '140px', '18%')}
<div class="inner"><div class="b-no">{esc(hero['eyebrow'])}</div><h1>{esc(hero['headlineLines'][0])}<br>{esc(hero['headlineLines'][1])}</h1><p class="q">{esc(first(hero['description']))}</p><a class="btn btn-gold">{esc(hero['primaryCta']['label'])} ↓</a></div></section>
<section class="b-station b-dark rel">{pin(2, '90px', '4%')}<div class="wrap"><div class="b-compass"><div class="ring"></div><div class="ring r2"></div><div class="ring r3"></div><img class="c" src="{EMB}" alt=""><div class="b-needle"></div>{q4}</div>
<div><div class="b-no">{esc(n["shortLabel"])}</div><h2 style="color:#FFE7B0">{esc(n["title"])}</h2><p class="b-big" style="color:#E9D5AE">{esc(n["painPoint"])}</p>
<div class="b-pills">{''.join(f'<span>{esc(s["title"])}</span>' for s in n['stories'])}</div><div style="margin-top:28px;display:flex;gap:12px"><a class="btn btn-gold">{esc(n['ctas'][0]['label'])} →</a></div></div></div></section>
</main>'''
    js = '''
// 羅盤指針依捲動轉向四個需求（桌機釘住一屏）
ScrollTrigger.matchMedia({ '(min-width: 768px)': () => {
  gsap.timeline({ scrollTrigger: { trigger: '.b-compass', start: 'center center', end: '+=1600', scrub: true, pin: '.b-station:nth-of-type(2)' } })
    .to('.b-needle', { rotate: 45 }).to('.b-needle', { rotate: 135 }).to('.b-needle', { rotate: 225 });
} });
'''
    page('home', 'b', body, B_CSS, js)


def b_course():
    nodes = ''.join(f'<div class="b-node{" on" if i == 3 else ""}"><i>{i + 1}</i><b>{esc(t)}</b><p>{esc(d)}</p></div>' for i, (k, t, d) in enumerate(map(module_parts, tb_modules)))
    t1, _, t2 = tb['title'].partition('｜')
    pills = ''.join(f'<span>{esc(split_fact(f)[0])}：{esc(split_fact(f)[1][:18])}…</span>' for f in tb_facts[:0])
    body = f'''{head()}
<main>
<section class="b-hero b-dark rel" style="min-height:640px">{ph('B-T01', '全幅背景：夜空中十顆星連成航線，16:9', 'dark')}{pin(1, '120px', '18%')}
<div class="inner"><div class="b-no">{esc(labels['courseBack'])}</div><h1 style="font-size:46px">{esc(t1.strip())}</h1><p class="q">{esc(tb_lead_quote)}</p><a class="btn btn-gold">{esc(labels['courseCta'])} ↗</a></div></section>
<section class="b-station rel" style="display:block">{pin(2, '90px', '4%')}<div class="wrap" style="display:block"><div class="b-no">04 ／ 09</div><h2>{esc(tb_secs[3])}</h2><p class="b-big">{esc(tb_modules_intro)}</p><div class="b-map">{nodes}</div></div></section>
</main>'''
    js = "gsap.from('.b-node', { opacity: .25, stagger: .2, scrollTrigger: { trigger: '.b-map', start: 'top 70%', end: 'bottom 60%', scrub: true } });"
    page('course', 'b', body, B_CSS, js)


def b_partners():
    pos = [(390, 20), (170, 130), (610, 130), (90, 340), (690, 340), (250, 490), (530, 490)]
    stars = ''.join(f'<div class="b-star" style="left:{x - 95}px;top:{y}px">{ph(f"B-P0{i + 1}", "")}<b>{esc(m["name"])}</b><span>{esc(m["role"])}</span></div>'.replace('class="ph ', 'class="ph av ') for i, (m, (x, y)) in enumerate(zip(members, pos)))
    m = members[0]
    items = ''.join(f'<li>{esc(x)}</li>' for x in m['blocks'][1]['items'][:3])
    body = f'''{head()}
<main><section class="b-station b-dark rel" style="display:block;padding-top:72px">{pin(1, '80px', '4%')}<div class="wrap" style="display:block;text-align:center"><div class="b-no">{esc(team['tagline'])}</div><h2 style="color:#FFE7B0">{esc(team['title'])}</h2>
<div class="b-stars"><img src="{EMB}" alt="" style="position:absolute;left:330px;top:290px;width:120px;opacity:.9">{stars}
<div class="b-panel rel" style="text-align:left">{pin(2, '-12px', '-12px')}<div class="role">{esc(m['role'])}</div><h3>{esc(m['name'])}</h3><blockquote>{esc(m['quote'])}</blockquote><b class="serif">{esc(m['blocks'][1]['label'])}</b><ul>{items}</ul></div></div></div></section></main>'''
    page('partners', 'b', body, B_CSS)


# ═════════════════════════════ C 金箔卡匣 ═════════════════════════════
C_CSS = '''
.dir-c { background: #FAF1DF; }
.c-sec { padding: 40px 0; }
.bento { display: grid; grid-template-columns: repeat(12, 1fr); grid-auto-rows: minmax(120px, auto); gap: 16px; }
.tile { border-radius: 26px; background: #FFFBF0; border: 1px solid #F1DFAE; padding: 26px; position: relative; overflow: hidden; box-shadow: 0 1px 0 rgba(255,255,255,.8) inset, 0 12px 30px -22px rgba(138,84,21,.45); }
.tile.foil { background: linear-gradient(135deg, #FFF6DC, #F6DFA6 45%, #E7BE6C); border-color: #E7C47A; }
.tile.ink { background: linear-gradient(160deg, #2A1B0D, #3D2813); color: var(--inverse-fg); border-color: #5A3E1E; }
.tile .lab { font-size: 12px; letter-spacing: .16em; color: var(--gold-700); font-weight: 700; }
.tile.ink .lab { color: var(--inverse-accent); }
.tile h1 { font-size: 44px; font-weight: 900; margin: 12px 0 14px; line-height: 1.25; }
.tile .big { font: 900 52px/1 var(--serif); color: var(--gold-600); }
.tile .big small { font: 600 15px var(--sans); color: var(--muted); }
.tile .ph { position: absolute; inset: 0; border-radius: 0; }
.c-tabs { position: sticky; top: 68px; z-index: 30; background: rgba(250,241,223,.92); backdrop-filter: blur(8px); padding: 12px 0; margin-top: 24px; }
.c-tabs .wrap { display: flex; gap: 8px; overflow-x: auto; }
.c-tabs a { padding: 10px 18px; border-radius: 999px; border: 1px solid #EBD39B; font-size: 14px; white-space: nowrap; background: #FFFBF0; }
.c-tabs a.on { background: var(--inverse); color: #FCE7A8; border-color: var(--inverse); }
.c-grid3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
.c-grid4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; }
.c-plan { display: flex; flex-direction: column; gap: 10px; min-height: 360px; }
.c-plan .badge { align-self: flex-start; font-size: 12px; padding: 4px 10px; border-radius: 999px; background: var(--inverse); color: #FCE7A8; }
.c-plan h3 { font-size: 22px; }
.c-plan p { font-size: 14px; color: #5E4B35; flex: 1; }
.c-steps .tile b { font: 700 18px/1.5 var(--serif); display: block; margin: 46px 0 8px; }
.c-steps .tile p { font-size: 14px; color: #5E4B35; }
.c-steps .tile .n { position: absolute; top: 18px; left: 22px; font: 900 30px var(--serif); color: var(--gold-300); }
.c-stack { position: relative; height: 380px; }
.c-stack .tile { position: absolute; inset: 0; padding: 40px; }
.c-stack .tile:nth-child(1) { transform: translate(0, 28px) scale(.92); opacity: .55; }
.c-stack .tile:nth-child(2) { transform: translate(0, 14px) scale(.96); opacity: .8; }
.c-stack blockquote { font: 600 21px/1.75 var(--serif); margin-top: 14px; }
.c-stack .sig { margin-top: 14px; font-size: 13px; color: var(--muted); }
.c-faq .tile { min-height: 170px; display: flex; flex-direction: column; justify-content: space-between; }
.c-faq .tile b { font: 700 17px/1.6 var(--serif); }
.c-faq .tile span { align-self: flex-end; width: 34px; height: 34px; border-radius: 50%; border: 1px solid var(--gold-300); display: grid; place-items: center; color: var(--gold-700); }
.c-h2 { font-size: 30px; margin: 56px 0 20px; display: flex; align-items: baseline; gap: 14px; }
.c-h2 small { font: 700 13px var(--sans); color: var(--gold-700); letter-spacing: .14em; }
.c-need .tile { min-height: 300px; display: flex; flex-direction: column; }
.c-need .tile p { font-size: 15px; color: #5E4B35; flex: 1; margin-top: 10px; }
.c-need .tile .ico { width: 56px; height: 56px; border-radius: 16px; background: linear-gradient(135deg, #FFF6DC, #E7BE6C); display: grid; place-items: center; margin-bottom: 16px; }
.c-mod { min-height: 150px; } .c-mod .k { font: 700 12px var(--sans); color: var(--gold-700); letter-spacing: .1em; } .c-mod b { font: 700 17px/1.5 var(--serif); display: block; margin-top: 8px; }
.c-chips { display: flex; gap: 8px; flex-wrap: wrap; margin: 24px 0; }
.c-chips span { padding: 8px 14px; border-radius: 999px; border: 1px solid #EBD39B; font-size: 13px; background: #FFFBF0; }
.c-chips span.on { background: var(--inverse); color: #FCE7A8; }
.c-mem { padding: 0; } .c-mem .ph { position: relative; min-height: 240px; border-radius: 0; } .c-mem .in { padding: 20px 22px 24px; }
.c-mem .role { font-size: 12px; color: var(--gold-700); } .c-mem h3 { font-size: 21px; margin: 2px 0 8px; } .c-mem p { font-size: 14px; color: #5E4B35; }
@media (max-width: 767px) {
  .bento { grid-template-columns: repeat(2, 1fr); gap: 12px; } .bento > * { grid-column: span 2 !important; grid-row: auto !important; }
  .bento > .half { grid-column: span 1 !important; }
  .tile h1 { font-size: 30px; } .tile .big { font-size: 38px; }
  .c-grid3, .c-grid4 { grid-template-columns: 1fr; } .c-grid4.two { grid-template-columns: 1fr 1fr; }
  .c-stack { height: 460px; } .c-h2 { font-size: 24px; margin-top: 40px; }
}
'''


def c_service():
    facts = [split_fact(x) for x in p1_facts]
    rows = p1_plans['rows']
    tabs = ''.join(f'<a class="{"on" if i == 2 else ""}">{esc(t)}</a>' for i, t in enumerate(p1_sections))
    plans = ''
    for i, r in enumerate(rows):
        k, name = plan_parts(r)
        plans += f'<div class="tile c-plan{" foil" if i == 1 else ""}"><span class="badge">{esc(k)}</span><h3>{esc(name)}</h3><div class="big">{esc(r[1].split()[0])}<small> {esc(r[1].split()[1])}</small></div><div class="serif" style="font-size:22px">{esc(r[2])}</div><p>{esc(r[3])}</p><a class="btn btn-gold" style="justify-content:center">立即預約 ↗</a></div>'
    stp = ''.join(f'<div class="tile"><span class="n">0{i + 1}</span><b>{esc(s["t"])}</b><p>{esc(s["d"])}</p></div>' for i, s in enumerate(p1_steps))
    stack = ''.join(f'<div class="tile{" foil" if i == 2 else ""}"><div class="lab">{esc(x["cat"])}</div><h3 class="serif" style="font-size:24px;margin-top:8px">{esc(x["head"])}</h3><blockquote>{esc(x["quote"])}</blockquote><div class="sig">{esc(x["sig"])}</div></div>' for i, x in enumerate(reversed(p1_proof)))
    faq = ''.join(f'<div class="tile"><b>{esc(q["q"])}</b><span>＋</span></div>' for q in p1_qa[:4])
    body = f'''{head()}
<main><section class="c-sec rel"><div class="wrap">{pin(1, '10px', '-14px')}
<div class="bento">
  <div class="tile" style="grid-column:span 7;grid-row:span 2"><div class="lab">{esc(labels['serviceBack'])}</div><h1>{esc(p1['title'])}</h1><p class="serif" style="font-size:19px;color:#5A4126">{esc(p1_lead_quote)}</p>
    <div style="display:flex;gap:10px;margin-top:22px"><a class="btn btn-gold">立即預約 ↗</a><a class="btn btn-silver">{esc(labels['lineLabel'])}</a></div></div>
  <div class="tile foil rel" style="grid-column:span 5">{pin(2, '14px', 'calc(100% - 40px)')}<div class="lab">{esc(p1_plans['header'][2])}</div><div class="big" style="margin-top:14px">{esc(rows[0][2])}<small> ～ {esc(rows[-1][2])}</small></div></div>
  <div class="tile half" style="grid-column:span 2"><div class="lab">{esc(p1_plans['header'][1])}</div><div class="big" style="font-size:30px;margin-top:12px">{esc(' / '.join(r[1].split()[0] for r in rows))}</div><small class="muted">{esc(rows[0][1].split()[1])}</small></div>
  <div class="tile half" style="grid-column:span 3"><div class="lab">{esc(facts[0][0])}</div><p class="serif" style="margin-top:10px;font-size:16px">{esc(facts[0][1])}</p></div>
  <div class="tile" style="grid-column:span 4;min-height:220px">{ph('C-S01', '服務小圖：耳機與溫水的靜物，1:1')}</div>
  <div class="tile" style="grid-column:span 4"><div class="lab">{esc(facts[1][0])}</div><p class="serif" style="margin-top:10px;font-size:17px">{esc(facts[1][1])}</p></div>
  <div class="tile ink" style="grid-column:span 4"><div class="lab">{esc(facts[2][0])}</div><p class="serif" style="margin-top:10px;font-size:17px">{esc(facts[2][1])}</p></div>
</div></div></section>
<nav class="c-tabs rel note-new">{pin(3, '6px', '1%')}<div class="wrap">{tabs}</div></nav>
<section class="c-sec"><div class="wrap">
  <h2 class="c-h2 rel">{pin(4, '-4px', '-36px')}{esc(p1_sections[2])}</h2><div class="c-grid3">{plans}</div>
  <h2 class="c-h2">{esc(p1_sections[3])}</h2><div class="c-grid4 c-steps two">{stp}</div>
  <h2 class="c-h2 rel">{pin(5, '-4px', '-36px')}{esc(p1_sections[4])}</h2><div class="c-stack">{stack}</div>
  <h2 class="c-h2 rel" style="margin-top:80px">{pin(6, '-4px', '-36px')}{esc(p1_sections[5])}</h2><div class="c-grid4 c-faq two">{faq}</div>
</div></section></main>'''
    js = '''
// bento 進場：依序浮起
gsap.from('.bento > .tile', { y: 30, opacity: 0, stagger: .06, duration: .6, ease: 'power2.out' });
// 見證卡堆：捲動時最上面一張滑走、下一張頂上（桌機釘住）
ScrollTrigger.matchMedia({ '(min-width: 768px)': () => {
  const cards = gsap.utils.toArray('.c-stack .tile').reverse();
  const tl = gsap.timeline({ scrollTrigger: { trigger: '.c-stack', start: 'top 25%', end: '+=900', scrub: true, pin: true } });
  cards.slice(0, -1).forEach((c, i) => tl.to(c, { yPercent: -120, rotate: -4, opacity: 0 }).to(cards[i + 1], { scale: 1, y: 0, opacity: 1 }, '<'));
} });
// 分頁籤切換用 Flip，卡片換位不跳動
document.querySelectorAll('.c-tabs a').forEach(a => a.addEventListener('click', () => { const st = Flip.getState('.c-tabs a'); document.querySelectorAll('.c-tabs a').forEach(x => x.classList.toggle('on', x === a)); Flip.from(st, { duration: .35, ease: 'power2.out' }); }));
'''
    page('service', 'c', body, C_CSS, js)


def c_home():
    icons = ['A-I01', 'A-I02', 'A-I03', 'A-I04']
    need = ''.join(f'<div class="tile{" foil" if i == 1 else ""}"><div class="ico"><img src="{EMB}" alt="" style="width:34px"></div><div class="lab">{esc(n["shortLabel"])}</div><h3 class="serif" style="font-size:21px;margin-top:4px">{esc(n["title"])}</h3><p>{esc(n["startingPoint"])}</p><a class="btn btn-ghost" style="justify-content:center">{esc(n["ctas"][0]["label"])} →</a></div>' for i, n in enumerate(needs))
    tb3 = hero['trustBadges']
    body = f'''{head()}
<main><section class="c-sec rel"><div class="wrap">{pin(1, '10px', '-14px')}<div class="bento">
  <div class="tile" style="grid-column:span 7;grid-row:span 2"><div class="lab">{esc(hero['eyebrow'])}</div><h1>{esc(hero['headlineLines'][0])}<br>{esc(hero['headlineLines'][1])}</h1><p style="color:#5E4B35">{esc(first(hero['description']))}</p><div style="display:flex;gap:10px;margin-top:22px;flex-wrap:wrap"><a class="btn btn-gold">{esc(hero['primaryCta']['label'])} →</a></div></div>
  <div class="tile" style="grid-column:span 5;grid-row:span 2;min-height:320px">{ph('C-H01', '主視覺：金翼羅盤 3D 浮雕，1:1', img=OPEN)}</div>
  <div class="tile foil half" style="grid-column:span 3"><div class="big" style="font-size:40px">500+</div><p class="serif" style="font-size:14px;margin-top:8px">{esc(tb3[1])}</p></div>
  <div class="tile half" style="grid-column:span 3"><div class="big" style="font-size:40px">14+</div><p class="serif" style="font-size:14px;margin-top:8px">{esc(tb3[2])}</p></div>
  <div class="tile ink rel" style="grid-column:span 6">{pin(2, '12px', 'calc(100% - 40px)')}<div class="lab">加入密碼：</div><div class="big" style="color:#F0C875;letter-spacing:.2em;margin-top:10px">168168</div><a class="btn btn-gold" style="margin-top:14px">{esc(hero['secondaryCta']['label'])} ↗</a></div>
</div>
<h2 class="c-h2 rel">{pin(3, '-4px', '-36px')}{esc(D['needEntriesIntro']['heading'])}</h2>
<div class="c-grid4 c-need">{need}</div></div></section></main>'''
    js = "gsap.from('.bento > .tile, .c-need .tile', { y: 30, opacity: 0, stagger: .06, duration: .6, ease: 'power2.out' });"
    page('home', 'c', body, C_CSS, js)


def c_course():
    f = [split_fact(x) for x in tb_facts]
    mods = ''.join(f'<div class="tile c-mod{" foil" if i in (0, 4) else ""}"><div class="k">{esc(k)}</div><b>{esc(t)}</b></div>' for i, (k, t, d) in enumerate(map(module_parts, tb_modules)))
    ups = ''.join(f'<div class="tile"><div class="lab">{esc(r[0])}</div><p class="muted" style="font-size:14px;margin:12px 0;text-decoration:line-through;text-decoration-color:rgba(122,102,80,.4)">{esc(r[1])}</p><p class="serif" style="font-size:16px">{esc(r[2])}</p></div>' for r in tb_upgrade['rows'])
    pr = tb_price['rows']
    t1, _, t2 = tb['title'].partition('｜')
    body = f'''{head()}
<main><section class="c-sec rel"><div class="wrap">{pin(1, '10px', '-14px')}<div class="bento">
  <div class="tile" style="grid-column:span 8;grid-row:span 2"><div class="lab">{esc(labels['courseBack'])}</div><h1 style="font-size:38px">{esc(t1.strip())}</h1><p class="serif" style="font-size:18px;color:#5A4126">{esc(t2.strip())}</p><div style="display:flex;gap:10px;margin-top:22px"><a class="btn btn-gold">{esc(labels['courseCta'])} ↗</a><a class="btn btn-silver">{esc(labels['lineLabel'])}</a></div></div>
  <div class="tile foil" style="grid-column:span 4"><div class="lab">{esc(pr[0][0])}</div><div class="big" style="margin-top:12px;font-size:44px">{esc(pr[0][1])}</div></div>
  <div class="tile ink" style="grid-column:span 4"><div class="lab">{esc(f[3][0])}</div><p class="serif" style="margin-top:10px;font-size:15px">{esc(f[3][1])}</p></div>
  <div class="tile" style="grid-column:span 4"><div class="lab">{esc(f[0][0])}</div><p class="serif" style="margin-top:10px;font-size:15px">{esc(f[0][1])}</p></div>
  <div class="tile" style="grid-column:span 4"><div class="lab">{esc(f[1][0])}</div><p class="serif" style="margin-top:10px;font-size:15px">{esc(f[1][1])}</p></div>
  <div class="tile" style="grid-column:span 4"><div class="lab">{esc(f[2][0])}</div><p class="serif" style="margin-top:10px;font-size:15px">{esc(f[2][1])}</p></div>
</div>
<h2 class="c-h2 rel">{pin(2, '-4px', '-36px')}{esc(tb_secs[3])}</h2><div class="c-grid4 two" style="grid-template-columns:repeat(5,1fr)">{mods}</div>
<h2 class="c-h2 rel">{pin(3, '-4px', '-36px')}{esc(tb_secs[2])}</h2><div class="c-grid3">{ups}</div>
</div></section></main>'''
    page('course', 'c', body, C_CSS)


def c_partners():
    chips = ''.join(f'<span class="{"on" if i == 0 else ""}">{esc(m["role"].split("・")[0])}</span>' for i, m in enumerate(members))
    cards = ''.join(f'<div class="tile c-mem">{ph(f"C-P0{i + 1}", "師資照片（待提供）")}<div class="in"><div class="role">{esc(m["role"])}</div><h3>{esc(m["name"])}</h3><p>{esc(m["quote"])}</p></div></div>' for i, m in enumerate(members))
    body = f'''{head()}
<main><section class="c-sec rel"><div class="wrap">{pin(1, '10px', '-14px')}<div class="bento">
<div class="tile" style="grid-column:span 8"><div class="lab">{esc(team['tagline'])}</div><h1>{esc(team['title'])}</h1><p style="color:#5E4B35">{esc(first(team['intro']))}</p></div>
<div class="tile foil" style="grid-column:span 4"><div class="big">{len(members)}</div><p class="serif" style="margin-top:8px">{esc(team['title'].split(' ')[0])}</p></div></div>
<div class="c-chips rel note-new">{pin(2, '-12px', '-14px')}{chips}</div>
<div class="c-grid4">{cards}</div></div></section></main>'''
    page('partners', 'c', body, C_CSS)


if __name__ == '__main__':
    for d, css in (('a', A_CSS), ('b', B_CSS), ('c', C_CSS)):
        (OUT / f'{d}.css').write_text(css)
    for f in (a_home, a_service, a_course, a_partners, b_home, b_service, b_course, b_partners, c_home, c_service, c_course, c_partners):
        f()
    print('ok', len(list(OUT.glob('*-*.html'))))
