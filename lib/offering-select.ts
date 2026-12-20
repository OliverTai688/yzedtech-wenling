// 從 offerings.ts（文案集逐字轉出）挑出段落的小工具，只截取、不改寫（PRD-006）。
import type { ContentBlock, OfferingContent } from '@/src/types';

type Section = OfferingContent['sections'][number];

export function sec(o: OfferingContent, titlePart: string): Section {
  const s = o.sections.find((x) => x.title.includes(titlePart));
  if (!s) throw new Error(`section not found: ${titlePart}`);
  return s;
}

export function blocksOf<T extends ContentBlock['type']>(s: Section | { blocks: ContentBlock[] }, type: T) {
  return s.blocks.filter((b): b is Extract<ContentBlock, { type: T }> => b.type === type);
}

export const texts = (s: Section | { blocks: ContentBlock[] }, type: 'p' | 'h') =>
  s.blocks.filter((b) => b.type === type).map((b) => (b as { text: string }).text);

/** 「鍵：值」拆成兩段（鍵不超過 22 字才算），沒有冒號就整句當值 */
export function kv(s: string): [string | null, string] {
  const i = s.indexOf('：');
  if (i > 0 && i <= 22) return [s.slice(0, i), s.slice(i + 1)];
  return [null, s];
}

/** 文字裡的第一個 NT$ 金額 */
export function ntNumber(s: string): number | null {
  const m = s.match(/NT\$\s*([\d,]+)/);
  return m ? Number(m[1].replace(/,/g, '')) : null;
}

/** 「步驟 N：…」段落與其後一段說明 */
export function stepsOf(s: Section) {
  const ps = texts(s, 'p');
  const out: { t: string; d: string }[] = [];
  ps.forEach((p, i) => {
    if (/^步驟 ?\d/.test(p)) out.push({ t: p, d: ps[i + 1] ?? '' });
  });
  return { steps: out, intro: ps[0] };
}

/** 詳細頁「適合……：」清單的第一項（原文），放在總覽卡片上 */
export function fitLine(o: OfferingContent | undefined) {
  if (!o) return '';
  for (const s of [{ blocks: o.lead }, ...o.sections]) {
    const bl = s.blocks;
    for (let i = 0; i < bl.length; i++) {
      const b = bl[i];
      if (b.type === 'p' && (b.text.includes('適合') || b.text.includes('專為')) && b.text.trimEnd().endsWith('：')) {
        const nx = bl.slice(i + 1).find((x) => x.type === 'list');
        if (nx && nx.type === 'list') return nx.items[0];
      }
    }
  }
  return '';
}
