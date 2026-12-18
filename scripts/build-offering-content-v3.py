#!/usr/bin/env python3
"""三修（2026-12）：把客戶確認稿 v5 附件裡 7 項服務、6 門課程與工作坊的完整文案，逐字轉成結構化資料。

用法：python3 scripts/build-offering-content-v3.py
來源：docs/網站文案集-三修.md（本機，不上傳）。由「三修附件｜完整網站文案.docx」轉出：
      刪除線的字已刪除、紅字（客戶新增）已保留、「資料核對」標記已移除。
輸出：src/content/offerings.ts（不要手動修改；確認稿更新後重新執行本腳本）

規則（docx 的段落樣式就是結構，不靠猜）：
- 標題 4 是頁名；標題 4 到第一個標題 5 之間是開場。
- 標題 5 是段落；「見證」段落裡的標題 5（案例分類）改成小標，直到「常見問題」。
- 標題 6 是小標；以「Q1：」開頭的是問答；超過 40 字或以句號結尾的是一般段落。
- 條列、表格（docx 表格）各自成為一個區塊；「↓」只是流程箭頭，不放進文字。
- 帶網址的行成為連結（顯示文字逐字保留，網址不顯示）；沒有網址的社群與 LINE 入口使用 siteLinks 的現行網址。
- 服務頁的見證依確認書「放入 2–3 個已提供案例」，各取前 3 則（課程與工作坊照原文全部放入）。
- 文字只移除表情符號；最後逐字檢查每一段都能在來源找到。
"""
import json, re, sys, unicodedata, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DECK = ROOT / 'docs' / '網站文案集-三修.md'
OUT = ROOT / 'src' / 'content' / 'offerings.ts'

CODES = {
    'S01': 'personal-1on1', 'S02': 'spiritual-reading', 'S03': 'spiritual-massage', 'S04': 'group-healing',
    'S05': 'smoke-prayer', 'S06': 'five-elements-perfume', 'S07': 'abundance-reiki',
    'T01': 'theta-basic', 'T02': 'theta-advanced-dna', 'T03': 'theta-dig-deeper',
    'T04': 'money-reiki-cert', 'T05': 'love-reiki-cert', 'T06': 'mermaid-reiki-cert',
    'W01': 'workshop',
}
PROOF_LIMIT = {code: 3 for code in CODES if code.startswith('S')}
# siteLinks（src/data.ts）的現行網址：docx 只寫「點此加入」而沒有網址的入口
COMMUNITY = 'https://reurl.cc/8DDd1M'
LINE = 'https://lin.ee/N7QHCND'
# 確認稿原文的明顯錯字（2026-12-18 使用者決定修正）：先在讀進來的文字上替換，再解析與逐字比對
TYPO_FIXES = [
    ('精神精神醫療', '精神醫療'),
    ('伴侶清單與與信念校準', '伴侶清單與信念校準'),
]

GROUPS = [  # 順序即判斷優先序
    ('proof', r'見證|轉化案例'),
    ('faq', r'常見問題'),
    ('notes', r'注意事項|免責'),
    ('plans', r'方案|費用|規格|挑選指南|總覽|近期主打'),
    ('process', r'步驟|流程|預約|報名|開課資訊|通道|立即'),
]


def strip_emoji(s):
    out = []
    for ch in s:
        o = ord(ch)
        if o >= 0x1F000 or o in (0xFE0F, 0x20E3, 0x200D) or 0x2600 <= o <= 0x27BF or 0x2B00 <= o <= 0x2BFF or ch in '▍':
            continue
        out.append(ch)
    return re.sub(r'[ 　]{2,}', ' ', ''.join(out)).strip()


def clean(s):
    s = re.sub(r'〔[^〕]*〕', '', s)
    s = re.sub(r'\*{2,}', '', s)
    return strip_emoji(s)


def url_of(s):
    m = re.search(r'〔(https?://[^〕]*)〕', s)
    if m:
        return m.group(1)
    if '點此加入' in s and 'LINE 社群' in s:
        return COMMUNITY
    if '點此加入官方 LINE' in s:
        return LINE
    return None


def group_of(title):
    for gid, pat in GROUPS:
        if re.search(pat, title):
            return gid
    return 'intro'


def level(line):
    m = re.match(r'^(#{1,6}) ', line)
    return len(m.group(1)) if m else 0


def body_of(line):
    return re.sub(r'^#{1,6} ', '', line)


def is_sentence(text):
    return len(text) > 40 or text.endswith(('。', '！', '」'))


def parse_blocks(lines):
    blocks, i = [], 0
    while i < len(lines):
        raw = lines[i]
        lv = level(raw)
        text = body_of(raw)
        if re.match(r'^\s*Q\d+\s*[：:]', text):
            qa = []
            while i < len(lines) and re.match(r'^\s*Q\d+\s*[：:]', body_of(lines[i])):
                q = clean(re.sub(r'^\s*Q\d+\s*[：:]\s*', '', body_of(lines[i])))
                i += 1
                answer = []
                while i < len(lines) and not re.match(r'^\s*Q\d+\s*[：:]', body_of(lines[i])) and level(lines[i]) == 0 and '‖' not in lines[i]:
                    if lines[i].lstrip().startswith('•'):
                        a = clean(lines[i].lstrip()[1:])
                    else:
                        a = clean(re.sub(r'^\s*A\s*[：:]\s*', '', lines[i]))
                    if a:
                        answer.append(a)
                    i += 1
                qa.append({'q': q, 'a': answer})
            blocks.append({'type': 'qa', 'items': qa})
            continue
        if lv == 0 and re.match(r'^\s*•', raw):
            items = []
            while i < len(lines) and level(lines[i]) == 0 and re.match(r'^\s*•', lines[i]):
                item_raw = re.sub(r'^\s*•\s?', '', lines[i])
                url = url_of(item_raw)
                if url:
                    if items:
                        blocks.append({'type': 'list', 'items': items})
                        items = []
                    blocks.append({'type': 'link', 'text': clean(item_raw), 'href': url})
                else:
                    item = clean(item_raw)
                    if item:
                        items.append(item)
                i += 1
            if items:
                blocks.append({'type': 'list', 'items': items})
            continue
        if '‖' in raw:
            rows = []
            while i < len(lines) and '‖' in lines[i]:
                rows.append([clean(c) for c in lines[i].split('‖')])
                i += 1
            width = max(len(r) for r in rows)
            rows = [r + [''] * (width - len(r)) for r in rows]
            blocks.append({'type': 'table', 'header': rows[0], 'rows': rows[1:]})
            continue
        i += 1
        t = clean(text)
        if not t or t == '↓':
            continue
        url = url_of(text)
        if url:
            blocks.append({'type': 'link', 'text': t, 'href': url})
        elif lv >= 5 and not is_sentence(t):
            blocks.append({'type': 'h', 'text': t})
        else:
            blocks.append({'type': 'p', 'text': t})
    return blocks


def limit_proof(blocks, n):
    """只留前 n 則案例（以「──」開頭的署名行為一則的結尾），去掉之後沒有案例的分類小標。"""
    out, count = [], 0
    for b in blocks:
        if count >= n:
            break
        out.append(b)
        if b['type'] == 'p' and b['text'].startswith('──'):
            count += 1
    while out and out[-1]['type'] == 'h':
        out.pop()
    return out


def parse(code, oid, lines):
    lines = [l for l in lines if l.strip()]
    t_idx = next(i for i, l in enumerate(lines) if level(l) == 4)
    title = clean(body_of(lines[t_idx]))
    body = lines[t_idx + 1:]
    starts, in_proof = [], False
    for i, l in enumerate(body):
        if level(l) != 5:
            continue
        t = clean(body_of(l))
        if in_proof and not re.search(r'常見問題', t):
            continue  # 見證裡的分類標題
        if t.startswith('Ep.') or url_of(body_of(l)) or is_sentence(t):
            continue
        starts.append(i)
        in_proof = group_of(t) == 'proof'
    lead = parse_blocks(body[:starts[0]] if starts else body)
    sections = []
    for n, s in enumerate(starts):
        e = starts[n + 1] if n + 1 < len(starts) else len(body)
        heading = clean(body_of(body[s]))
        blocks = parse_blocks(body[s + 1:e])
        group = group_of(heading)
        if group == 'proof' and code in PROOF_LIMIT:
            blocks = limit_proof(blocks, PROOF_LIMIT[code])
        sections.append({'id': f'{oid}-{n + 1}', 'group': group, 'title': heading, 'blocks': blocks})
    return {'title': title, 'lead': lead, 'sections': sections}


def texts(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, list):
        for x in o:
            yield from texts(x)
    elif isinstance(o, dict):
        for k, v in o.items():
            if k not in ('type', 'id', 'group', 'href'):
                yield from texts(v)


def main():
    text = DECK.read_text(encoding='utf-8')
    for wrong, right in TYPO_FIXES:
        text = text.replace(wrong, right)
    deck = text.split('\n')
    marks = {}
    for i, l in enumerate(deck):
        m = re.match(r'^## ([A-Z]\d\d)｜', l)
        if m:
            marks[m.group(1)] = i
    order = sorted(marks.items(), key=lambda kv: kv[1])
    norm = lambda s: re.sub(r'\s+', '', s)
    deck_norm = norm(strip_emoji(re.sub(r'〔[^〕]*〕', '', '\n'.join(deck)).replace('*', '')))
    data, problems = {}, []
    for code, oid in CODES.items():
        a = marks[code]
        b = next((v for k, v in order if v > a), len(deck))
        data[oid] = parse(code, oid, deck[a + 1:b])
        for t in texts(data[oid]):
            if len(t) > 6 and norm(t) not in deck_norm:
                problems.append((oid, t[:50]))
    body = json.dumps(data, ensure_ascii=False, indent=2)
    OUT.write_text(
        "// 由 scripts/build-offering-content-v3.py 從 docs/網站文案集-三修.md（三修確認稿 v5 附件）產生，請勿手動修改。\n"
        "// 內容為 7 項服務、6 門課程與主題工作坊的完整文案（逐字，僅移除表情符號）。\n"
        "import type { OfferingContent } from '../types';\n\n"
        f"export const offeringContent = ({body}) as Record<string, OfferingContent>;\n", encoding='utf-8')
    for oid, o in data.items():
        print(f"{oid:22s} " + ' | '.join(f"{s['group'][:2]}:{s['title'][:12]}" for s in o['sections']))
    print('not verbatim:', len(problems), problems[:8])
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
