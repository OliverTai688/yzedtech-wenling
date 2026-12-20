# 產生 spec2.json：豐盛之翼學苑官網 v3.1 整合版提案（沉浸＋閱讀，避免巢狀卡片）Before／After
import json, pathlib, sys
V = pathlib.Path(__file__).resolve().parent / 'work'  # 中間檔：cut.json、d2.json、metric.json、metric-ov.json、cut/、comp2/
OUTDIR = pathlib.Path(__file__).parent

cut = {}
for f in ('cut.json', 'd2.json'):
    for r in json.load(open(V / f)):
        for pth, w, h in r.get('parts', []):
            cut[pathlib.Path(pth).stem] = (w, h)
metric = {}
for r in json.load(open(V / 'metric.json')):
    u = r['url']
    pg = 'home'
    for k, s in (('service', 'personal-1on1'), ('course', 'theta-basic'), ('partners', 'partners')):
        if s in u or f'-{k}.html' in u:
            pg = k
    ver = 'before' if 'localhost' in u else u.split('/')[-1][0]
    metric[(ver, pg, r['width'])] = r['metric']
compsize = json.load(open(V / 'comp2' / 'sizes.json'))
B = []


def h1(t, br=True): B.append({'t': 'h1', 'text': t, 'br': br})
def h2(t): B.append({'t': 'h2', 'text': t})
def h3(t): B.append({'t': 'h3', 'text': t})
def p(t): B.append({'t': 'p', 'text': t})
def note(t): B.append({'t': 'note', 'text': t})
def ul(*items): B.append({'t': 'ul', 'items': list(items)})


def tbl(rows, widths, header=True):
    if B and B[-1]['t'] in ('h1', 'h2', 'h3'):
        B.append({'t': 'p', 'text': '　'})
    B.append({'t': 'table', 'rows': rows, 'widths': widths, 'header': header})


def img(path, label=None, caption=None, maxw=900, maxh=540, size=None):
    full = str(V / path)
    if size is None:
        size = cut.get(pathlib.Path(path).stem) or compsize.get(pathlib.Path(path).name)
    w, h = size
    k = min(maxw / w, maxh / h)
    B.append({'t': 'img', 'path': full, 'w': round(w * k), 'h': round(h * k), 'label': label, 'caption': caption})


def slices(prefix, label, caps=(), limit=99):
    i = 0
    while f'{prefix}-{i}' in cut and i < limit:
        img(f'cut/{prefix}-{i}.jpg', f'{label}（{i + 1}）' if i else label, caps[i] if i < len(caps) else None)
        i += 1


def pins(rows):
    h3('設計註記（對應圖上藍色圓點）')
    tbl([['#', '說明']] + [[str(n + 1), t] for n, t in enumerate(rows)], [0.4, 9])


M = lambda v, pg, w=1440: metric.get((v, pg, w), {})

