# 從網站內容（copy.json，由 src/data.ts、src/content/*.ts 匯出）逐字取出設計稿要用的文字。
# 只截取、不改寫：first() 取到第一個句號為止的原文子字串，其餘原文放在「展開」裡。
import json, html, re, pathlib

C = json.loads(re.sub(r'[\ue000-\uf8ff]', '', (pathlib.Path(__file__).parent / 'copy.json').read_text()))
D = C['data']
OFF = C['offerings']
esc = html.escape


def first(s):
    m = re.search(r'^.+?[。！？]', s)
    return m.group(0) if m else s


def rest(s):
    f = first(s)
    return s[len(f):]


def sec(oid, title_part):
    return next(s for s in OFF[oid]['sections'] if title_part in s['title'])


def blocks(oid, title_part, t=None):
    b = sec(oid, title_part)['blocks']
    return [x for x in b if t is None or x['type'] == t]


def table(oid, title_part):
    return blocks(oid, title_part, 'table')[0]


def qa(oid):
    return blocks(oid, '常見問題', 'qa')[0]['items']


def proofs(oid, title_part='見證'):
    """見證段落：h（分類）→ p（標題）→ p（引言）→ p（── 署名）"""
    out, cur = [], None
    for b in sec(oid, title_part)['blocks']:
        if b['type'] == 'h':
            cur = {'cat': b['text'], 'ps': []}; out.append(cur)
        elif b['type'] == 'p' and cur is not None:
            cur['ps'].append(b['text'])
    res = []
    for c in out:
        ps = c['ps']
        sig = next((p for p in ps if p.startswith('──')), '')
        quote = next((p for p in ps if p.startswith('「')), ps[-1] if ps else '')
        head = next((p for p in ps if p not in (sig, quote)), '')
        res.append({'cat': c['cat'], 'head': head, 'quote': quote, 'sig': sig})
    return res


def steps(oid, title_part):
    ps = [b['text'] for b in sec(oid, title_part)['blocks'] if b['type'] == 'p']
    out = []
    for i, p in enumerate(ps):
        if re.match(r'^步驟 ?\d', p):
            out.append({'t': p, 'd': ps[i + 1] if i + 1 < len(ps) else ''})
    return out, ps[0]


P1 = 'personal-1on1'
TB = 'theta-basic'
p1 = OFF[P1]
tb = OFF[TB]
hero = D['heroContent']
needs = D['needEntries']
members = C['partners']['partnersContent']['team']['members']
team = C['partners']['partnersContent']['team']
join = C['partners']['partnersContent'].get('join', {})
links = D['siteLinks']
labels = D['offeringsContent']['detail']
svc_names = {s['id']: s['name'] for s in D['services']}
blurbs = D['serviceBlurbs']
