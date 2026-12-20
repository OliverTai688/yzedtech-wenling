# 把設計稿的 _base.css + e.css 轉成只作用在 .dir-e 底下的 commerce.css
import re, sys, pathlib
V = pathlib.Path('/private/tmp/claude-501/s/012959542033/scratchpad/v3/mocks')
src = (V / '_base.css').read_text() + '\n' + (V / 'e.css').read_text()
src = re.sub(r'/\*.*?\*/', '', src, flags=re.S)
STATE = ('.show-bar', '.static', '.js-motion', '.noshots')
SKIP = ('.site-head', '.brand', '.nav', '.head-cta', '.site-foot', '.pin', '.ph', '.note-new', '.tag-asset', 'html', '*')

def pre(sel):
    s = sel.strip()
    if not s: return None
    if s.startswith(':root'): return '.dir-e'
    s = s.replace('body.dir-e', '.dir-e')
    if s == 'body': return '.dir-e'
    if s.startswith('.dir-e'):
        rest = s[6:]
        if any(rest.lstrip().startswith(k) for k in SKIP): return None
        return s
    for k in SKIP:
        if s == k or s.startswith(k + ' ') or s.startswith(k + ',') or s.startswith(k + ':') or s.startswith(k + '.') or s.startswith(k + '{'):
            if not (k == 'html' and s.startswith('html {')): return None
    for k in STATE:
        if s.startswith(k):
            m = re.match(r'^((?:\.(?:show-bar|static|js-motion|noshots))+)(.*)$', s)
            return '.dir-e' + m.group(1) + m.group(2)
    return '.dir-e ' + s

def walk(css):
    out, i = [], 0
    while i < len(css):
        j = css.find('{', i)
        if j < 0: break
        head = css[i:j].strip()
        if head.startswith('@media') or head.startswith('@supports'):
            depth, k = 1, j + 1
            while depth:
                if css[k] == '{': depth += 1
                elif css[k] == '}': depth -= 1
                k += 1
            out.append(head + ' {\n' + walk(css[j + 1:k - 1]) + '}\n')
            i = k; continue
        if head.startswith('@keyframes') or head.startswith('@font-face'):
            depth, k = 1, j + 1
            while depth:
                if css[k] == '{': depth += 1
                elif css[k] == '}': depth -= 1
                k += 1
            out.append(css[i:k].strip() + '\n'); i = k; continue
        k = css.find('}', j)
        body = css[j + 1:k].strip()
        sels = [pre(x) for x in head.split(',')]
        sels = [x for x in sels if x]
        if sels and body:
            out.append(', '.join(sels) + ' { ' + body + ' }\n')
        i = k + 1
    return ''.join(out)

res = walk(src)
# 版面數值：頁首高度改用變數（正式站頁首高度不同）
res = res.replace('top: 68px', 'top: var(--head-h)').replace('top:68px', 'top:var(--head-h)')
res = res.replace('top: 132px', 'top: calc(var(--head-h) + 64px)')
hdr = '/* 由 scripts 外的設計稿 CSS（proposals/site-v3/e.css、_base.css）轉出，只作用在 .dir-e 底下（PRD-006）。\n   狀態類別 show-bar／static／js-motion／noshots 放在 .dir-e 元素本身。請改設計稿後重新轉出，或直接在這裡修改並記錄於 PLN-009。 */\n'
pathlib.Path(sys.argv[1]).write_text(hdr + res)
print(len(res.splitlines()), 'rules')
