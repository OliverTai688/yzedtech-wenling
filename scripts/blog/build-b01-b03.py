#!/usr/bin/env python3
"""把三修確認稿 B01–B03 三篇文章轉成部落格後台的文章 JSON（Tiptap 文件）。

  python3 scripts/blog/build-b01-b03.py          # 讀 docs/網站文案集-三修.md，寫出 scripts/blog/b01-b03.json

規則（全文逐字，只轉換結構，不改寫）：
- 第一行是標題，其餘是內文
- `### 標題`（docx 標題樣式）與 B01 的 `<…>` 行 → 二級標題；B01 的 `#第一階段` → 三級標題（文字原樣保留）
- `* ` 開頭的行 → 條列
- `文字〔網址〕` → 把網址掛在前面那段文字上；內文直接寫出的網址本身就做成連結
- 分類、封面、標籤、摘要都留空（確認稿註明不另提出分類、封面、標籤調整）
匯入用 scripts/blog/import-posts.mjs。
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DECK = ROOT / 'docs' / '網站文案集-三修.md'
OUT = Path(__file__).with_name('b01-b03.json')

POSTS = [  # 代號、網址代稱
    ('B01', 'how-long-to-heal-beliefs'),
    ('B02', 'why-still-single-and-steps'),
    ('B03', 'definition-of-success'),
]
# 文章原文的明顯錯字（2026-12-18 使用者決定修正）
TYPO_FIXES = [
    ('換然一新', '煥然一新'),
    ('Netfflix', 'Netflix'),
]
SKIP = re.compile(r'^(套用說明|已提供文案|<a id=)')
LINKED = re.compile(r'〔(https?://[^〕]+)〕')
BARE_URL = re.compile(r'https?://[A-Za-z0-9._~:/?#\[\]@!$&\'()*+,;=%-]+')
# 連結文字的起點：前面有【或 Ep. 就從那裡開始（服務名稱、節目單集），否則找到這些符號為止，都沒有就是整行
LINK_START = '（(➔'


def text_node(text, href=None):
    node = {'type': 'text', 'text': text}
    if href:
        node['marks'] = [{'type': 'link', 'attrs': {'href': href}}]
    return node


def bare_urls(text):
    out, at = [], 0
    for m in BARE_URL.finditer(text):
        if m.start() > at:
            out.append(text_node(text[at:m.start()]))
        out.append(text_node(m.group(0), m.group(0)))
        at = m.end()
    if at < len(text):
        out.append(text_node(text[at:]))
    return out


def inline(line):
    """一行文字 → text 節點（含連結）"""
    nodes, at = [], 0
    for m in LINKED.finditer(line):
        before = line[at:m.start()]
        named = max(before.rfind('【'), before.rfind('Ep.'))
        if named >= 0:
            label_from = named
        else:
            cut = max(before.rfind(ch) for ch in LINK_START)
            label_from = cut + 1 if cut >= 0 else 0
        lead, label = before[:label_from], before[label_from:]
        # 連結文字前後的空白留在連結外
        stripped = label.strip()
        if lead:
            nodes += bare_urls(lead + label[:len(label) - len(label.lstrip())])
        elif label != label.lstrip():
            nodes.append(text_node(label[:len(label) - len(label.lstrip())]))
        if stripped:
            nodes.append(text_node(stripped, m.group(1)))
        tail = label[len(label.rstrip()):]
        if tail:
            nodes.append(text_node(tail))
        at = m.end()
    if at < len(line):
        nodes += bare_urls(line[at:])
    return [n for n in nodes if n['text']]


def build(lines):
    title, body = lines[0], lines[1:]
    doc, bullets = [], None
    for line in body:
        if line.startswith('* '):
            item = {'type': 'listItem', 'content': [{'type': 'paragraph', 'content': inline(line[2:])}]}
            if bullets is None:
                bullets = {'type': 'bulletList', 'content': []}
                doc.append(bullets)
            bullets['content'].append(item)
            continue
        bullets = None
        if line.startswith('### '):
            doc.append({'type': 'heading', 'attrs': {'level': 2}, 'content': inline(line[4:])})
        elif re.fullmatch(r'<[^<>]+>', line):
            doc.append({'type': 'heading', 'attrs': {'level': 2}, 'content': inline(line)})
        elif re.fullmatch(r'#\S.*', line):
            doc.append({'type': 'heading', 'attrs': {'level': 3}, 'content': inline(line)})
        else:
            doc.append({'type': 'paragraph', 'content': inline(line)})
    return title, {'type': 'doc', 'content': doc}


def plain(doc):
    out = []
    def walk(n):
        if n.get('type') == 'text':
            out.append(n['text'])
        for c in n.get('content', []):
            walk(c)
    walk(doc)
    return ''.join(out)


def main():
    text = DECK.read_text(encoding='utf-8')
    for wrong, right in TYPO_FIXES:
        text = text.replace(wrong, right)
    deck = text.split('\n')
    heads = [i for i, l in enumerate(deck) if re.match(r'^## [A-Z]\d\d｜', l)]
    posts, problems = [], []
    norm = lambda s: re.sub(r'\s+', '', s)
    for code, slug in POSTS:
        a = next(i for i in heads if deck[i].startswith(f'## {code}｜'))
        b = next((i for i in heads if i > a), len(deck))
        lines = [l.strip() for l in deck[a + 1:b] if l.strip() and not SKIP.match(l.strip())]
        title, doc = build(lines)
        # 逐字檢查：去掉網址標記與條列記號後，內文要和原文一字不差
        source = norm(''.join(LINKED.sub('', l).removeprefix('* ').removeprefix('### ') for l in lines[1:]))
        if norm(plain(doc)) != source:
            problems.append(code)
        posts.append({
            'code': code, 'title': title, 'slug': slug, 'summary': '', 'category': '', 'tags': [],
            'coverImageId': None, 'status': 'published', 'publishedAt': '', 'content': doc,
        })
        print(f'{code} {slug:28s} {title}  段落 {len(doc["content"])}')
    OUT.write_text(json.dumps(posts, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('not verbatim:', problems)
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
