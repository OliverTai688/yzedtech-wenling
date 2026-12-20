import json
# 版本 E：「故事書 × 經典商品頁」
# 第四版（無圖）：不用任何生成圖片。第一屏左側換成老師的話（原文引言）＋她的聲音（媒體專訪），第一屏下方是信任列；
# 注意事項獨立成章、移到常見問題前；總覽卡片的封面也換成引言。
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
GSAP = '<script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/gsap.min.js"></script><script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/ScrollTrigger.min.js"></script><script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/SplitText.min.js"></script>'
EMB, OPEN = 'assets/emblem-mark.svg', 'assets/emblem-open.svg'
NAV = ['關於豐盛之翼學苑', '療癒與培訓', '見證與實用內容']

# ── 預約頁原文（booking.wenling.tw，2026-12-19 讀取；客戶同意放上官網） ──
BOOKING = {
    'soul-bundles': [('3次9折', 3, .9), ('6次85折', 6, .85), ('12次8折', 12, .8)],
    'basicDNA': [('基礎班', 20000, 0), ('三階', 52000, 1), ('三階＋造物主與我（師資班必修）', 66600, 2),
                 ('三階+顯化與豐盛', 66600, 2), ('五門課合報', 80000, 3), ('基礎班複訓（其他老師學生）', 10000, 0)],
}


# 少圖版：每個商品 1 張主圖（總覽封面沿用）；章節插畫依章節類型全站共用
MAIN = {oid: f'E-M{n + 1:02d}' for n, oid in enumerate(OFF)}
PLATE = {'pain': ('E-P01', '迴圈裡打轉的小船'), 'principle': ('E-P02', '冰山與水面下的光'), 'plans': ('E-P03', '三盞燈籠'),
         'steps': ('E-P04', '渡口與航線地圖'), 'proof': ('E-P05', '寄來的明信片'), 'mentor': ('E-P06', '重生的翅膀'),
         'units': ('E-P07', '一本打開的書'), 'trial': ('E-P08', '岔路上的小燈')}


def pair(code, note, inner, flip=False):
    """圖文並排：插圖貼著它所配的那段原文；圖在捲動時停住，文字往下走。"""
    # 第十五版：手機上收合（標題當開關），桌機預設展開（見 MFOLD_JS）
    m = re.match(r'^<h3>(.*?)</h3>(.*)$', inner, re.S)
    if not m:
        return f'<div class="e-solo">{inner}</div>'
    return f'<details class="e-solo" data-mfold><summary><h3>{m.group(1)}</h3>{ic("chevron-down")}</summary>{m.group(2)}</details>'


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
def reveal_icons(items, icons, cls='e-icons', on=None):
    """章節裡：直排，原文一直在；捲到哪一項，那一項亮起（讀過的保持清楚，下一項先淡）。
    購買框裡（mini）：短標常駐，原文滑過展開。"""
    out = ''
    focus = 'mini' not in cls
    for n, (it, icn) in enumerate(zip(items, icons)):
        k, v = kv(it)
        out += f'<li tabindex="0" class="{"f-item" if focus else ""}"><i>{ic(icn)}</i><b>{esc(k or "")}</b><p>{esc(v)}</p></li>'
    return f'<ul class="{cls}{" e-list" if focus else ""}">{out}</ul>'


def chapter(n, title, inner, art=None, pinhtml='', icon='bookmark'):
    a = ''  # 第四版：不用寬幅開場圖
    return f'<section class="e-ch rel" id="ch{n}" data-ch="{n}">{pinhtml}{a}<i class="e-ch-rule"></i><header class="e-ch-hd"><div><div class="e-ch-no"><i>{ic(icon)}</i>{n:02d}</div><h2 class="split">{esc(title)}</h2></div></header>{inner}</section>'


def chnav(titles):
    """精簡購買列中間：目前章節（編號／總數＋章名），滑過或點開列出全部章節。"""
    lis = ''.join(f'<li><a href="#ch{n + 1}" class="{"on" if n == 0 else ""}"><span>{n + 1:02d}</span>{esc(t)}</a></li>' for n, t in enumerate(titles))
    return f'<div class="e-chnav" tabindex="0"><span class="cur"><b class="no">01</b><small>／{len(titles):02d}</small><em>{esc(titles[0])}</em></span><ol>{lis}</ol></div>'


def route(sentence, icons=('calendar-check', 'credit-card', 'message-circle', 'check')):
    steps = ''.join(f'<li><i>{ic(x)}</i></li>' for x in icons)
    return f'<div class="e-route"><ol>{steps}</ol><p>{esc(sentence)}</p></div>'


# 第十版：客戶交付的見證圖（雲端素材庫／客戶見證圖檔／三合一圖，2026-12-20）。
# 客戶說明：每張已打馬賽克、底部已附「個人經驗分享，感受因人而異」，請直接使用、不要裁切或改字。
# 頁面上顯示 640px 寬的縮小版（整張、不裁切），點了用燈箱看 1080px 原圖。
PROOF_IMG = {'soul-healing': 6, 'basicdna': 2}
PROOF_H = {f: int(__import__('subprocess').run(['sips', '-g', 'pixelHeight', f'mocks/assets/{f[:-4]}-m.jpg'], capture_output=True, text=True).stdout.split()[-1]) for k, c in PROOF_IMG.items() for f in [f'proof-{k}-{n:02d}.jpg' for n in range(1, c + 1)]}


def proofwall(key, name):
    files = [f'proof-{key}-{n:02d}.jpg' for n in range(1, PROOF_IMG[key] + 1)]
    items = ''.join(f'<li><button type="button" data-lb-set="v" data-lb="{n}" aria-label="{esc(name)} {n + 1}"><img src="assets/{f[:-4]}-m.jpg" alt="{esc(name)} {n + 1}" width="640" height="{PROOF_H[f]}" loading="lazy"><i>{ic("zoom-in")}</i></button></li>' for n, f in enumerate(files))
    nav = f'<div class="nav"><span class="ct">{ic("files")}{len(files)}</span><button type="button" class="pv" aria-label="←">{ic("chevron-left")}</button><button type="button" class="nx" aria-label="→">{ic("chevron-right")}</button></div>' if len(files) > 2 else ''
    return f'<div class="e-wall{" few" if len(files) <= 2 else ""}" data-files=\'{json.dumps(files)}\'><ul>{items}</ul>{nav}</div>'


TESTI = json.load(open('data/testimonials.json'))  # 第十二版：逐字抄自三合一圖，附風險分級（見檔內說明）
DISC = '個人經驗分享，感受因人而異'  # 客戶交付說明指定的標示（客戶見證圖檔／說明.txt）
SHOW = 3  # 先列幾則，其餘收在 +N
RAWS = {k: [x['raw'] for x in v if x.get('raw') and x['tier'] == 1] for k, v in TESTI.items() if not k.startswith('_')}  # 第十三版：卡片上的原始截圖（燈箱一組）


def postcards(oid, title_part='見證', wall=None):
    """第十二版：文字給人讀，截圖當證據。
    卡片只放第 1 級（感受、老師風格）的見證，逐字照三合一圖；每張卡的圖示按鈕在燈箱打開它所在的那張三合一圖。
    第 2、3 級（關係變化、具體外在結果）不做成卡片，仍在三合一圖裡（最後的圖組），待客戶確認依據。"""
    key, name = wall
    items = [x for x in TESTI[key] if x['tier'] == 1]
    cards = ''
    for n, x in enumerate(items):
        cards += (f'<figure class="e-card t{" more" if n >= SHOW else ""}"><div class="hd">{esc(x["head"])}</div><blockquote>{esc(x["quote"])}</blockquote>' +
                  (f'<figcaption><button type="button" class="src raw" data-lb-set="r" data-lb="{RAWS[key].index(x["raw"])}" aria-label="{esc(x["head"])}"><img src="assets/{x["raw"][:-4]}-t.jpg" alt="{esc(x["head"])}" loading="lazy"></button><span>{esc(x["sig"])}</span></figcaption></figure>' if x.get('raw') else
                   f'<figcaption>{esc(x["sig"])}<button type="button" class="src" data-lb-set="v" data-lb="{x["img"] - 1}" aria-label="{esc(name)} {x["img"]}">{ic("image")}</button></figcaption></figure>'))
    more = f'<button type="button" class="e-tmore">+{len(items) - SHOW}{ic("chevron-down")}</button>' if len(items) > SHOW else ''
    return (f'<div id="proofs" data-raws=\'{json.dumps(RAWS[key])}\' data-disc="{esc(DISC)}"><div class="e-cards t">{cards}</div>{more}<p class="e-disc">{esc(DISC)}</p>'
            f'<details class="e-wallbox"><summary>{ic("files")}{PROOF_IMG[key]}{ic("chevron-down")}</summary>{proofwall(key, name)}</details></div>')


def faq(oid):
    return '<div class="e-qa">' + ''.join(f'<details><summary>{esc(q["q"])}</summary>' + ''.join(f'<p>{esc(a)}</p>' for a in q['a']) + '</details>' for q in qa(oid)) + '</div>'


NAME = '文齡 Keila'  # 原文子字串（媒體頁介紹），作為形象照的替代文字


def photo(src, cls):
    return f'<figure class="e-photo {cls}"><img src="assets/{src}" alt="{NAME}"></figure>'


THP_LABEL = '具備美國官方認證希塔療癒師資格'  # 原文（心靈引渡人頁對首席療癒師的介紹）


def certbig(k, cred):
    """第一屏：一份看得清楚的證書（比照片小），右上角標出這一組共幾份，點了放大、可左右切換。"""
    m, n = SETS[k]
    return (f'<figure class="e-certbig {"land" if k == "p" else ""}"><button type="button" data-lb-set="{k}" data-lb="0" aria-label="{esc(cred)}"><span class="stack"><img src="assets/{m[0]}" alt="{esc(cred)}"></span>'
            f'<span class="cnt"><i>{ic("files")}</i>{len(m)}</span><i class="zm">{ic("zoom-in")}</i></button>'
            f'<figcaption><i>{ic("badge-check")}</i><span>{esc(cred)}</span></figcaption></figure>')


def certm(k, cred):
    """手機：形象照下方一張橫的證書卡（縮圖＋資歷＋份數），點了放大。"""
    m, n = SETS[k]
    return (f'<button type="button" class="e-certm" data-lb-set="{k}" data-lb="0"><img src="assets/{m[0]}" alt="{esc(cred)}">'
            f'<span><i>{ic("badge-check")}</i>{esc(cred)}</span><b><i>{ic("files")}</i>{len(m)}</b><i class="zm">{ic("zoom-in")}</i></button>')


VOICE = {'p': ('美麗佳人 Podcast', 0), 't': ('談芯時刻', 0)}  # 第九版：兩集標題都看得到老師的名字。服務：失戀急診：希塔療癒；課程：希塔療癒破除限制信念


def cover(oid, src, k, cred):
    """第一屏左側（第七版）：形象照為主（大）、證書為輔（小），並排；下方是她的聲音。不放引言，引言後那段移到信任列下方。"""
    show, i = VOICE[k]
    ms = next(m for m in D['mediaShows'] if m['show'] == show); ep = ms['episodes'][i]
    voice = f'<a class="e-voice" href="{esc(ep["href"])}" target="_blank" rel="noopener"><i class="pl">{ic("play")}</i><span><small>{esc(ms["show"])}</small><b>{esc(ep["title"])}</b></span><i class="ar">{ic("headphones")}</i></a>'
    a, _, b = TRUST_EXTRA.partition('500+')
    stat = f'<p class="e-stat">{esc(a)}<b>500+</b>{esc(b)}</p>' if k == 'p' else ''
    return f'<div class="e-cover"><div class="e-who">{photo(src, "d")}<div class="side">{stat}{certbig(k, cred)}</div></div>{voice}</div>'


def lead_p(oid):
    return f'<section class="e-leadp"><p>{esc(OFF[oid]["lead"][1]["text"])}</p></section>'


def miniproof(oid, title_part='見證', key=None, head=None):
    """購買框：決定的地方放一則短見證（第 1 級，逐字照三合一圖的標題與署名），點了跳到見證章。"""
    x = next(t for t in TESTI[key] if t['head'] == head)
    return f'<a class="e-mproof" href="#proofs"><i>{ic("quote")}</i><span><b>{esc(x["head"])}</b><small>{esc(x["sig"])}</small></span></a>'

def facts(items, icons):
    """購買框：進行方式等基本資訊，一直顯示（不再滑過才看得到）。"""
    return '<ul class="e-facts">' + ''.join(f'<li><i>{ic(i)}</i><span><b>{esc(kv(x)[0] or "")}</b>{esc(kv(x)[1])}</span></li>' for x, i in zip(items, icons)) + '</ul>'


PHOTO_S, PHOTO_C = 'keila-offer-d.jpg', 'keila-offer-a.jpg'  # 第八版對調：療癒＝閉眼專注（0E8A9193），課程＝看著你的老師（0E8A9194）
PHOTO_SM, PHOTO_CM = 'keila-offer-c.jpg', 'keila-bell.jpg'  # 手機最上方（橫幅，看得到銅杯）：服務 0E8A9193、課程 0E8A9194
CERTS = [f'cert-theta-{i}.jpg' for i in range(1, 6)]  # 大圖（燈箱）1400px
CERTS_M = [f'cert-theta-{i}-m.jpg' for i in range(1, 6)]  # 顯示用 600px
THP = [f'cert-thp-{i}.jpg' for i in range(1, 4)]  # 雲端素材庫／證書們：希塔療癒師 基礎DNA、進階DNA、深度挖掘（原文「官方認證療癒師 (基礎/進階/深度挖掘/)」）
THP_M = [f'cert-thp-{i}-m.jpg' for i in range(1, 4)]
SETS = {'t': (CERTS_M, CERTS), 'p': (THP_M, THP)}  # 導師證書、療癒師證書  # 雲端素材庫／證書們：希塔導師 基礎DNA、進階DNA、深度挖掘、神與我、顯化與豐盛
BOOKS = [('book-7weeks.jpg', '《七週遇見對的人》'), ('book-goodwoman.jpg', '《好女人的情場攻略》')]  # 雲端素材庫／首頁出版品圖
TRUST_EXTRA = '具備 500+ 人次個案經驗與教學資歷'  # 原文子字串（靈性按摩頁對首席療癒師的介紹）


LB_JS = """
(() => {
  const SETS = %s, dlg = document.querySelector('.e-lb'), img = dlg.querySelector('img'), no = dlg.querySelector('.no');
  let k = 0, SRC = SETS.t;
  if (new URLSearchParams(location.search).get('shots') === '0') document.documentElement.classList.add('noshots');
  const show = n => { k = (n + SRC.length) %% SRC.length; dlg.scrollTop = 0; img.src = 'assets/' + SRC[k]; no.textContent = (k + 1) + '／' + SRC.length; };
  addEventListener('DOMContentLoaded', () => { if (matchMedia('(min-width: 768px)').matches) document.querySelectorAll('details[data-mfold]').forEach(d => d.open = true);
  document.querySelectorAll('.e-mmore').forEach(b => b.onclick = () => { b.previousElementSibling.classList.add('all'); b.hidden = true; });
  const tm = document.querySelector('.e-tmore'); if (tm) tm.onclick = () => { tm.previousElementSibling.classList.add('all'); tm.hidden = true; };
  const W = document.querySelector('.e-wall'); if (W && W.querySelector('.nav')) { const ul = W.querySelector('ul'), step = () => ul.querySelector('li').offsetWidth + 20; W.querySelector('.pv').onclick = () => ul.scrollBy({ left: -step(), behavior: 'smooth' }); W.querySelector('.nx').onclick = () => ul.scrollBy({ left: step(), behavior: 'smooth' }); } });
  document.addEventListener('click', e => { const b = e.target.closest('[data-lb]'); if (b) { if (b.dataset.lbSet === 'v') SETS.v = JSON.parse(document.querySelector('.e-wall').dataset.files); if (b.dataset.lbSet === 'r') SETS.r = JSON.parse(document.getElementById('proofs').dataset.raws); dlg.classList.toggle('raw', b.dataset.lbSet === 'r'); const dc = dlg.querySelector('.disc'); if (dc) dc.textContent = b.dataset.lbSet === 'r' ? document.getElementById('proofs').dataset.disc : ''; SRC = SETS[b.dataset.lbSet || 't']; dlg.classList.toggle('tall', b.dataset.lbSet === 'v' || b.dataset.lbSet === 'r'); dlg.scrollTop = 0; img.alt = b.getAttribute('aria-label') || img.alt; show(+b.dataset.lb); dlg.showModal(); } });
  dlg.querySelector('.prev').onclick = () => show(k - 1);
  dlg.querySelector('.next').onclick = () => show(k + 1);
  dlg.querySelector('.cls').onclick = () => dlg.close();
  dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });
  dlg.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') show(k - 1); if (e.key === 'ArrowRight') show(k + 1); });
})();
""" % json.dumps({k: v[1] for k, v in SETS.items()})
LIGHTBOX = (f'<dialog class="e-lb"><img alt="{esc(D["mediaPartners"][2])}"><div class="bar"><button type="button" class="prev" aria-label="←">{ic("chevron-left")}</button><span class="no"></span><small class="disc"></small>'
            f'<button type="button" class="next" aria-label="→">{ic("chevron-right")}</button><button type="button" class="cls" aria-label="×">{ic("x")}</button></div></dialog><script>{LB_JS}</script>')


def trust(skip_extra=False):
    """第一屏下方的信任列：資歷（原文）＋媒體節目名稱（原文）。"""
    mp = D['mediaPartners']
    items = [(mp[2], 'badge-check'), (TRUST_EXTRA, 'users-round'), (mp[0], 'book-open'), (mp[1], 'radio')]
    if skip_extra: items = [x for x in items if x[0] != TRUST_EXTRA]  # 第一屏已經有，不重複
    certs = '<span class="ev certs">' + ''.join(f'<button type="button" data-lb-set="t" data-lb="{n}"><img src="assets/{c}" alt="{esc(mp[2])}" loading="lazy"></button>' for n, c in enumerate(CERTS_M)) + '</span>'
    books = '<span class="ev books">' + ''.join(f'<img src="assets/{b}" alt="{t}" loading="lazy">' for b, t in BOOKS) + '</span>'
    ev = {0: certs, (1 if skip_extra else 2): books}
    lis = ''.join(f'<li><i>{ic(i)}</i><span>{esc(t)}{ev.get(n, "")}</span></li>' for n, (t, i) in enumerate(items))
    shows = ''.join(f'<li>{esc(x["show"])}</li>' for x in D['mediaShows'])
    return f'<section class="e-trust"><div class="wrap"><div class="eyebrow">{esc(D["mediaIntro"]["label"])}</div><ul class="cred n{len(items)}">{lis}</ul><ul class="shows">{shows}</ul></div></section>' + LIGHTBOX


def gallery(code, note):
    return f'<div class="e-gal">{ph(code, note, "main")}</div>'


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
{facts(lead_items, ['headphones', 'user-round', 'file-text'])}
<div class="e-lab">{esc(labels['groups']['plans'])}</div><div class="e-opts" role="radiogroup">{opts}</div>
<div class="e-qty rel">{pin(3, '-6px', '-44px')}{qty}</div>
<div class="e-total"><span class="now">{nt(tp)}</span><s class="was"></s><span class="sel">{esc(plans[dflt]['min'])}</span></div>
<div class="e-ctas"><a class="btn btn-gold e-cta" data-track="outbound_booking">{esc(s['ctaText'])} ↗</a><a class="btn btn-silver">{esc(labels['lineLabel'])}</a></div>
<div class="rel">{pin(4, '6px', '-44px')}{route(end_note)}</div>
{miniproof(P1, key='soul-healing', head='你的希塔療癒很不一樣')}
</aside>'''
    gal = cover(P1, PHOTO_S, 'p', THP_LABEL)
    secs = o['sections']
    # 章 1：困擾 → 圖示
    s1 = secs[0]
    lists = [b for b in s1['blocks'] if b['type'] == 'list']
    ps = [b['text'] for b in s1['blocks'] if b['type'] == 'p']
    c1 = reveal_icons(lists[0]['items'], ['heart-crack', 'wallet', 'battery-low', 'cloud-rain']) + \
        pair('E-I01', '配圖：在原地打轉的小船，晨霧（配：重點句與適合對象）', f'<p class="e-pull"><span class="u">{esc(ps[1])}</span></p><h3>{esc(ps[2])}</h3><ul class="e-checks">' + ''.join(f'<li><i>{ic("check")}</i>{esc(x)}</li>' for x in lists[1]['items']) + '</ul>')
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
    c2 = ice + pair('E-I02', '配圖：閉眼放鬆的背影，晨光灑進房間（配：三大核心轉變）', f'<h3>{esc(h2s[1])}</h3>' + reveal_icons(trans, ['brain', 'sparkles', 'sunrise'], 'e-icons three'), flip=True)
    # 章 3：方案對照（重複一次購買入口）
    s3p = blocks(P1, '方案', 'p')[0]['text']
    cols = ''.join(f'''<div class="e-col{' hot' if n == dflt else ''}">{f'<em>{esc(p["badge"])}</em>' if p['badge'] else '<em class="ghost">.</em>'}<small>{esc(p['k'])}</small><h4>{esc(p['nm'])}</h4>
<div class="big">{esc(p['min'].split()[0])}<span>{esc(p['min'].split()[1])}</span></div><div class="pr">{esc(p['raw'])}</div><p>{esc(p['who'])}</p><a class="btn {'btn-gold' if n == dflt else 'btn-ghost'}" data-pick="{n}">{esc(s['ctaText'])} ↗</a></div>''' for n, p in enumerate(plans))
    c3 = f'<p class="e-lede">{esc(s3p)}</p><div class="e-compare rel">{pin(7, "-10px", "-44px")}{cols}</div>' + pair('E-I03', '配圖：紙本重點筆記與一盞小燈（配：交付保障）', f'<h3>{esc(blocks(P1, "方案", "h")[0]["text"])}</h3>' + reveal_icons(guar, ['file-text', 'shield-check', 'clock'], 'e-icons three'))
    # 章 4：航線四步
    st, intro = steps(P1, '施作')
    c4 = f'<p class="e-lede">{esc(intro)}</p><div class="e-voyage rel">{pin(8, "-14px", "-44px")}<div class="line"><i class="fill"></i></div><ol>' + ''.join(f'<li><span class="n">{n + 1}</span><b>{esc(x["t"])}</b><p>{esc(x["d"])}</p></li>' for n, x in enumerate(st)) + '</ol></div>'
    prep_h = blocks(P1, '施作', 'h')[0]['text']
    c4 += pair('E-I04', '配圖：安靜的房間、耳機、溫開水與抱枕（配：行前準備）', f'<h3>{esc(prep_h)}</h3>' + reveal_icons(blocks(P1, '施作', 'list')[0]['items'], ['headphones', 'sparkles', 'feather'], 'e-icons three'), flip=True)
    c5 = postcards(P1, wall=('soul-healing', t1.strip()))
    notes = sec(P1, '注意事項')
    # 第四版：注意事項（醫療免責、退費改期、本人意願）獨立成章，放在常見問題前，全部攤開
    c6 = '<ul class="e-checks e-safe">' + ''.join(f'<li><i>{ic(("shield-check", "calendar-check", "user-round")[n % 3])}</i><span>{esc(x)}</span></li>' for n, x in enumerate(notes['blocks'][0]['items'])) + '</ul>'
    c7 = faq(P1)
    titles = [secs[i]['title'] for i in range(5)] + [notes['title'], secs[5]['title']]
    chs = chapter(1, titles[0], c1, None, pin(5, '20px', '-44px'), 'compass') + \
        chapter(2, titles[1], c2, ('E-F01', '寬幅開場圖 21:9：平靜湖面，水面下透出光'), '', 'mountain') + \
        chapter(3, titles[2], c3, None, '', 'gift') + \
        chapter(4, titles[3], c4, ('E-F02', '寬幅開場圖 21:9：晨光中的渡口'), '', 'ship') + \
        chapter(5, titles[4], c5, None, '', 'feather') + \
        chapter(6, titles[5], c6, None, '', 'shield-check') + \
        chapter(7, titles[6], c7, None, '', 'book-open')
    endp = next(b['text'] for b in end['blocks'] if b['type'] == 'p')
    bar = f'<div class="e-sbar"><div class="wrap"><span class="t"><b>{esc(t1.strip())}</b><span class="sel">{esc(plans[dflt]["k"])}・{esc(plans[dflt]["min"])}</span></span>{chnav(titles)}<span class="now">{nt(tp)}</span><a class="btn btn-gold">{esc(s["ctaText"])} ↗</a></div><i class="e-progress"></i></div>'
    body = f'''{head()}{bar}<main>
<nav class="e-crumb rel">{pin(1, '-4px', '-44px')}<a>{esc(labels['serviceBack'])}</a> / <a>{esc(D['serviceTypes'][0]['label'])}</a> / <span>{esc(t1.strip())}</span></nav>
<section class="e-pdp">{photo(PHOTO_SM, "m")}{certm('p', THP_LABEL)}<div class="e-left">{gal}</div>{buy}</section>
{trust(True)}
{lead_p(P1)}
<div class="e-story">{chs}</div>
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
document.querySelectorAll('.e-icons.mini li').forEach(li => { li.addEventListener('mouseenter', () => { li.parentElement.querySelectorAll('li').forEach(x => x.classList.toggle('on', x === li)); }); li.addEventListener('focus', () => li.dispatchEvent(new Event('mouseenter'))); });
// 購買框離開畫面時，頂部出現精簡購買列
const buy = document.getElementById('buy');
if (buy && !document.documentElement.classList.contains('show-bar')) new IntersectionObserver(([e]) => document.documentElement.classList.toggle('show-bar', !e.isIntersecting && e.boundingClientRect.top < 0)).observe(buy);
// 書籤：目前章節
const nav = document.querySelector('.e-chnav');
if (nav) { const links = [...nav.querySelectorAll('a')], no = nav.querySelector('.no'), em = nav.querySelector('em');
  const io = new IntersectionObserver(es => es.forEach(e => { if (!e.isIntersecting) return; const i = +e.target.dataset.ch - 1;
    links.forEach((a, j) => a.classList.toggle('on', i === j)); no.textContent = String(i + 1).padStart(2, '0'); em.textContent = links[i].lastChild.textContent; }), { rootMargin: '-40% 0px -55% 0px' });
  document.querySelectorAll('.e-ch').forEach(c => io.observe(c)); }
if (!STATIC && window.gsap) {
  gsap.registerPlugin(ScrollTrigger, SplitText);
  document.documentElement.classList.add('js-motion');
  const vh = () => innerHeight;
  // ① 閱讀進度線：頁首下方 2px 金線，跟著故事區捲動
  const prog = document.querySelector('.e-progress');
  if (prog) gsap.fromTo(prog, { scaleX: 0 }, { scaleX: 1, ease: 'none', scrollTrigger: { trigger: '.e-story', start: 'top 70%', end: 'bottom bottom', scrub: true } });
  // 寬幅開場圖：慢慢放大進場，捲動時圖片在框內輕微位移（視差 6%）
  gsap.utils.toArray('.e-open .ph').forEach(f => { gsap.from(f, { clipPath: 'inset(8% 6% 8% 6%)', duration: 1.1, ease: 'power3.out', scrollTrigger: { trigger: f, start: 'top 88%', once: true } });
    gsap.fromTo(f.querySelector('img'), { yPercent: -6 }, { yPercent: 6, ease: 'none', scrollTrigger: { trigger: f, start: 'top bottom', end: 'bottom top', scrub: true } }); });
  // ② 章節轉場：金線由左畫開 → 插畫像翻頁一樣轉進來 → 章名逐行浮上（遮罩）
  gsap.utils.toArray('.e-ch').forEach(ch => {
    const tl = gsap.timeline({ scrollTrigger: { trigger: ch, start: 'top 82%', once: true } });
    tl.from(ch.querySelector('.e-ch-rule'), { scaleX: 0, duration: .6, ease: 'power2.inOut' });
    tl.from(ch.querySelector('.e-ch-no'), { opacity: 0, y: 8, duration: .4 }, '-=.5');
  });
  // ③ 標題與重點句：逐行浮上；不逐字，讀者不用等
  document.fonts.ready.then(() => {
    gsap.utils.toArray('.split, .e-end h2').forEach(el => SplitText.create(el, { type: 'lines', mask: 'lines', autoSplit: true,
      onSplit: self => gsap.from(self.lines, { yPercent: 105, duration: .7, stagger: .09, ease: 'power3.out', scrollTrigger: { trigger: el, start: 'top 88%', once: true } }) }));
  });
  // ④ 內文：以段落為單位，在離閱讀位置還有一段距離時就淡入（頁面下緣 6%），眼睛到的時候字已經在
  const RV = '.e-ch > p, .e-ch > h3, .e-lede, .e-sub, .e-checks li, .e-table tr, .e-qa details, .e-ice, .e-theta, .e-tl .yr, .e-compare .e-col, .e-voyage li, .e-cards figure, .e-path li, .e-pods li, .e-end > p, .e-end .e-route';
  gsap.set(RV, { opacity: 0, y: 12 });
  ScrollTrigger.batch(RV, { start: 'top 94%', once: true, onEnter: b => gsap.to(b, { opacity: 1, y: 0, duration: .5, stagger: .08, ease: 'power2.out', overwrite: true }) });
  // ⑤ 捲動聚焦：圖示清單、課綱目錄，捲到哪一項就亮哪一項；讀過的保持清楚，下一項先淡
  gsap.utils.toArray('.f-item').forEach(li => ScrollTrigger.create({ trigger: li, start: 'top 64%', end: 'bottom 64%',
    onEnter: () => li.classList.add('on', 'read'), onLeave: () => li.classList.remove('on'), onEnterBack: () => li.classList.add('on'), onLeaveBack: () => li.classList.remove('on', 'read') }));
  // ⑥ 重點句金線：句子走到畫面中段時，金線從頭畫到尾，帶著視線往下
  gsap.utils.toArray('.e-pull').forEach(q => gsap.fromTo(q, { '--u': '0%' }, { '--u': '100%', ease: 'none', scrollTrigger: { trigger: q, start: 'top 72%', end: 'top 42%', scrub: .6 } }));
  // 配圖：從遮罩中展開，貼著它的文字一起出現
  gsap.utils.toArray('.e-pic').forEach(f => gsap.from(f, { clipPath: 'inset(12% 12% 12% 12% round 8px)', opacity: 0, duration: 1, ease: 'power3.out', scrollTrigger: { trigger: f, start: 'top 85%', once: true } }));
  // 冰山、航線：唯二跟著捲動速度走的畫面（短、不鎖住捲動）
  const deep = document.querySelector('.e-ice .deep'); if (deep) gsap.from(deep, { opacity: 0, y: 30, duration: 1, scrollTrigger: { trigger: '.e-ice', start: 'top 75%' } });
  const fill = document.querySelector('.e-voyage .fill');
  if (fill) gsap.fromTo(fill, { scaleX: 0 }, { scaleX: 1, ease: 'none', scrollTrigger: { trigger: '.e-voyage', start: 'top 70%', end: 'bottom 45%', scrub: true } });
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
<div class="e-lab">{esc(price_tbl['header'][0])}</div><div class="e-opts rows" role="radiogroup">{var}</div><button type="button" class="e-optmore" aria-expanded="false"><span>+{len(BOOKING['basicDNA']) - 3}</span><i>{ic('chevron-down')}</i></button>
<div class="e-ppl rel">{pin(3, '4px', '-44px')}{ppl}</div>
<div class="e-total"><span class="now">{nt(20000)}</span><s class="was"></s><span class="sel"></span></div>
<div class="e-inst"><i>{ic('credit-card')}</i>{esc(inst_short)}</div>
<div class="e-ctas"><a class="btn btn-gold e-cta">{esc(tc['enrollLabel'])} ↗</a><a class="btn btn-silver" href="#ch8">{esc(trial_label)}</a></div>
<div class="rel">{pin(4, '6px', '-44px')}{route(end_note)}</div>
<ul class="e-chests">{chests}</ul>
{miniproof(TB, key='basicdna', head='理性、感性兼具的療癒師')}
{facts(lead_items, ['map-pin', 'clock', 'award', 'infinity'])}
</aside>'''
    gal = cover(TB, PHOTO_C, 't', tc['credential'])
    secs = o['sections']
    # 章 1：困擾 + 從業者
    s1 = secs[0]
    l1 = [b for b in s1['blocks'] if b['type'] == 'list']
    h1s = [b['text'] for b in s1['blocks'] if b['type'] == 'h']
    p1s = [b['text'] for b in s1['blocks'] if b['type'] == 'p']
    c1 = reveal_icons(l1[0]['items'], ['wallet', 'heart-crack', 'battery-low', 'compass']) + \
        pair('E-I11', '配圖：塔羅牌、手寫筆記與一杯茶（配：身心靈從業者升級通道）', f'<h3>{esc(h1s[0])}</h3><p class="e-sub">{esc(p1s[1])}</p>' + reveal_icons(l1[1]['items'], ['scroll-text', 'flame', 'trophy'], 'e-icons three') + f'<p class="e-pull"><span class="u">{esc(p1s[-1])}</span></p>')
    # 章 2：導師故事 → 時間軸
    s2 = secs[1]
    p2s = [b['text'] for b in s2['blocks'] if b['type'] == 'p']
    l2 = [b for b in s2['blocks'] if b['type'] == 'list']
    h2s = [b['text'] for b in s2['blocks'] if b['type'] == 'h']
    tl = reveal_icons(l2[0]['items'], ['wallet', 'users-round', 'radio'], 'e-icons three')
    c2 = pair('E-I12', '配圖：Keila 老師工作照（真實照片；配：導師故事）', f'<p class="e-pull"><span class="u">{esc(p2s[0])}</span></p><div class="e-tl"><div class="yr">2019</div><details><summary>{esc(h2s[0])}</summary>' + ''.join(f'<p>{esc(x)}</p>' for x in p2s[1:]) + f'</details>{tl}</div>') + f'<h3>{esc(h2s[1])}</h3>' + reveal_icons(l2[1]['items'], ['brain', 'shield-check', 'sunrise'], 'e-icons three', on=-1)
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
        m_ = re.match(r'^(\S{4,}|\S+ \S+?)\s(.+)$', v)
        tt, dd = (m_.group(1), m_.group(2)) if m_ else (v, '')
        toc += f'<li tabindex="0" class="f-item{" mf" if n >= 4 else ""}"><span class="n">{n + 1:02d}</span><b>{esc(tt)}</b><p>{esc(dd)}</p></li>'
    c4 = f'<p class="e-lede">{esc(blocks(TB, "課綱", "p")[0]["text"])}</p><ol class="e-toc rel">{pin(6, "-8px", "-44px")}{toc}</ol><button type="button" class="e-mmore">+{len(units) - 4}{ic("chevron-down")}</button>' + pair('E-I14', '配圖：官方教材、證書與乳香精油（配：交付禮遇與連報加碼禮）', f'<h3>{esc(blocks(TB, "課綱", "h")[0]["text"])}</h3>' + reveal_icons(deliver, ['award', 'book-open', 'leaf', 'infinity', 'play'], 'e-icons five') + f'<h3>{esc(blocks(TB, "課綱", "h")[1]["text"])}</h3>' + reveal_icons(gifts, ['gift', 'gift', 'gift'], 'e-icons three'))
    c5 = postcards(TB, wall=('basicdna', t1.strip()))
    c6 = faq(TB)
    pol = [b for b in info['blocks'] if b['type'] == 'list']
    c7 = '<table class="e-table"><tr>' + ''.join(f'<th>{esc(h)}</th>' for h in price_tbl['header']) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{esc(c)}</td>' for c in r) + '</tr>' for r in price_tbl['rows']) + f'</table><p class="e-sub">{esc(inst)}</p>'
    c7 = reveal_icons(pol[0]['items'][:2], ['map-pin', 'clock'], 'e-icons two', on=-1) + c7
    c7 += f'<div class="e-qa"><details><summary>{esc([b for b in info["blocks"] if b["type"] == "h"][0]["text"])}</summary><ul class="e-checks">' + ''.join(f'<li>{esc(x)}</li>' for x in pol[1]['items']) + '</ul></details></div>'
    # 章 8：先行體驗（岔路）
    tl_lists = [b for b in trial['blocks'] if b['type'] == 'list']
    tl_links = [b for b in trial['blocks'] if b['type'] == 'link']
    tr_items = [(tl_lists[0]['items'][0], 'radio'), (tl_links[0]['text'], 'users'), (tl_lists[1]['items'][0], 'play'), (tl_lists[1]['items'][1], 'headphones')]
    c8 = pair('E-I18', '配圖：夜裡手機螢幕的暖光，直播畫面（配：先行體驗通道）', f'<p class="e-pull"><span class="u">{esc(trial["blocks"][0]["text"])}</span></p>', flip=True) + f'<ol class="e-path rel">{pin(7, "-8px", "-44px")}' + ''.join(f'<li><i>{ic(icn)}</i><b>{esc(kv(t)[0] or t)}</b><p>{esc(kv(t)[1] if kv(t)[0] else "")}</p></li>' for t, icn in tr_items) + '</ol><ul class="e-pods">' + ''.join(f'<li><a>{esc(l["text"])}</a></li>' for l in tl_links[1:]) + '</ul>'
    titles = [s['title'] for s in secs[:7]] + [trial['title']]
    icons = ['compass', 'feather', 'brain', 'book-marked', 'users-round', 'book-open', 'scroll-text', 'map-pin']
    arts = [None, None, ('E-F11', '寬幅開場圖 21:9：晨光穿過森林，θ 波的靜'), ('E-F12', '寬幅開場圖 21:9：小班教室實景（真實照片）'), None, None, None, None]
    contents = [c1, c2, c3, c4, c5, c6, c7, c8]
    chs = ''.join(chapter(n + 1, titles[n], contents[n], arts[n], pin(5, '20px', '-44px') if n == 0 else '', icons[n]) for n in range(8))
    bar = f'<div class="e-sbar"><div class="wrap"><span class="t"><b>{esc(course["name"])}</b><span class="sel">基礎班</span></span>{chnav(titles)}<span class="now">{nt(20000)}</span><a class="btn btn-gold">{esc(tc["enrollLabel"])} ↗</a></div><i class="e-progress"></i></div>'
    body = f'''{head()}{bar}<main>
<nav class="e-crumb rel">{pin(1, '-4px', '-44px')}<a>{esc(labels['courseBack'])}</a> / <a>{esc(tc['thetaTrack'])}</a> / <span>{esc(course['level'])}</span></nav>
<section class="e-pdp">{photo(PHOTO_CM, "m")}{certm('t', tc['credential'])}<div class="e-left">{gal}</div>{buy}</section>
{trust()}
{lead_p(TB)}
<div class="e-story">{chs}</div>
<section class="e-end"><img src="{OPEN}" alt=""><h2>{esc(end['title'])}</h2><p>{esc(endp)}</p><a class="btn btn-gold e-cta">{esc(tc['enrollLabel'])} ↗</a>{route(end_note)}</section>
</main>
<div class="m-bar"><span><small class="sel">基礎班</small><b class="now">{nt(20000)}</b></span><a class="btn btn-gold">{esc(tc['enrollLabel'])} ↗</a></div>'''
    page('course', body, COURSE_JS)


COURSE_JS = '''
const vs = [...document.querySelectorAll('.e-opt')], ps = [...document.querySelectorAll('.e-ppl button')], cs = [...document.querySelectorAll('.e-chests li')];
// 第八版：報名類型先列 3 個，其餘收在「+3」；選到後面的（例如網址帶 v=4）就自動展開
const box = document.querySelector('.e-opts.rows'), more = document.querySelector('.e-optmore');
const expand = () => { box.classList.add('all'); more.hidden = true; };
if (vs.slice(3).some(v => v.classList.contains('on')) || /[?&]v=[3-9]/.test(location.search)) expand();
more.addEventListener('click', expand);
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


def lead_quote(oid):
    """引言可能跨好幾段：從第一段接到以」結尾的那一段為止（原文逐段相接）。"""
    if oid not in OFF: return ''
    out = []
    for b in OFF[oid]['lead']:
        if b['type'] != 'p': break
        out.append(b['text'])
        if b['text'].rstrip().endswith('」'): break
    return ''.join(out) if out and out[0].startswith('「') and out[-1].rstrip().endswith('」') else ''


def tile(oid, n, cta, cta_label, info_label, hov=False, code=None, soon=None):
    t1, _, t2 = OFF[oid]['title'].partition('｜') if oid in OFF else (oid, '', '')
    pr = (price_range(oid, first_only=oid not in blurbs)) if oid in OFF else ''
    pn = plan_names(oid) if oid in OFF else []
    peek = '<ul class="peek">' + ''.join(f'<li>{esc(x)}</li>' for x in pn) + '</ul>' if pn else ''
    blurb = blurbs.get(oid) or D['courseBlurbs'].get(oid, '')
    act = f'<a class="btn btn-gold sm">{esc(cta_label)} ↗</a><a class="d-link">{esc(info_label)} →</a>' if not soon else f'<span class="o-soon">{esc(soon[0])}</span><a class="d-link">{esc(soon[1])} ↗</a>'
    return f'''<li class="e-tile nocover{' hov' if hov else ''}" data-id="{oid}"><i class="rule"></i>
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
    soon = f'<li class="e-tile soon nocover"><i class="rule"></i><div class="bd"><b>{esc(a1)}</b><small>{esc(a2)}</small><p>{esc(ad["objective"])}</p><div class="act"><span class="o-soon">{esc(tc["comingSoon"])}</span><a class="d-link">{esc(tc["notifyLabel"])} ↗</a></div></div></li>'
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
