// 把設計稿素材（docs/06_research-and-design/proposals/site-v3/assets）轉成正式站用的 WebP（PRD-006、PLN-009 §5）。
// 用法：node scripts/offerings/convert-assets.mjs
// 顯示用的小圖（-m、-t）與燈箱用的大圖分開存；檔名去掉 -m／-t 以外不改。
import sharp from 'sharp';
import { mkdirSync, readdirSync, existsSync } from 'node:fs';
import path from 'node:path';

const SRC = 'docs/06_research-and-design/proposals/site-v3/assets';
const OUT = 'public/images/offerings';
const want = [
  /^keila-(offer-[acd]|bell)\.jpg$/,
  /^cert-(theta-[1-5]|thp-[1-3])(-m)?\.jpg$/,
  /^book-(7weeks|goodwoman)\.jpg$/,
  /^proof-(soul-healing|basicdna)-\d\d(-m)?\.jpg$/,
  /^raw-(soul-healing|basicdna)-\d\d(-t)?\.jpg$/,
];
// 大圖（燈箱）限制寬度，顯示圖保留原尺寸
const maxW = (f) => (/-(m|t)\.jpg$/.test(f) || f.startsWith('keila') || f.startsWith('book') ? null : 1400);

mkdirSync(OUT, { recursive: true });
let n = 0;
for (const f of readdirSync(SRC)) {
  if (!want.some((r) => r.test(f))) continue;
  const out = path.join(OUT, f.replace(/\.jpg$/, '.webp'));
  if (existsSync(out)) continue;
  let img = sharp(path.join(SRC, f));
  const w = maxW(f);
  if (w) img = img.resize({ width: w, withoutEnlargement: true });
  await img.webp({ quality: 80 }).toFile(out);
  n++;
}
console.log('converted', n);
