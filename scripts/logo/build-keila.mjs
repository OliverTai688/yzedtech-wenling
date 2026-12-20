// 由客戶提供的 Logo 原檔（keila-original.svg，Drive「Logo/logo/48631241.svg」）產生網站用的版本。
// 執行：node scripts/logo/build-keila.mjs（PRD-006）
//
// 原檔是 Fabric.js 匯出，有兩個問題要處理，圖形本身不改：
// 1. 花朵其實有六片花瓣，設計者用兩個「白色實心橢圓」蓋住右側兩片，讓出 Keila 字樣的位置。
//    網站底色是米色，白色橢圓會露出來，所以改成遮罩（mask）：在白底上看起來與原檔相同，背景則是透明的。
// 2. 畫布是 500×500，圖形四周有大片空白；依實際繪出的範圍裁切 viewBox。
//
// 產出：
// - public/brand/keila-logo.svg：靜態 Logo，頁首、頁尾、手機選單、後台以 <img> 引用
// - src/components/brand/keilaLogoData.ts：同一份圖形的內層標記，給載入動畫（SiteLoader）行內使用；
//   各部位加上 class（kl-ring、kl-petal、kl-word、kl-sub），動畫只改 transform、opacity 與描邊。
import { readFileSync, writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import path from 'node:path';
import sharp from 'sharp';

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, '../..');
const src = readFileSync(path.join(here, 'keila-original.svg'), 'utf8');

// 取出 <svg> 底下第一層的 <g> 區塊（依序：外圈 A、花朵、白橢圓 ×2、Keila、HEALING、外圈 B）
function topGroups(svg) {
  const body = svg.slice(svg.indexOf('<svg'));
  const re = /<\/?g\b[^>]*>/g;
  const out = [];
  let depth = 0;
  let start = -1;
  let m;
  while ((m = re.exec(body))) {
    if (m[0].startsWith('</')) {
      depth -= 1;
      if (depth === 0) out.push(body.slice(start, re.lastIndex));
    } else if (!m[0].endsWith('/>')) {
      if (depth === 0) start = m.index;
      depth += 1;
    }
  }
  return out;
}

const groups = topGroups(src);
if (groups.length !== 7) throw new Error(`預期 7 個第一層 <g>，實際 ${groups.length} 個；原檔結構變了，請檢查`);
let [ringA, flower, cutA, cutB, word, sub, ringB] = groups;

// 精簡：數字取到小數三位、拿掉 Fabric 的預設樣式
const tidy = (s) =>
  s
    .replace(/-?\d+\.\d{4,}/g, (n) => String(Number(Number(n).toFixed(3))))
    .replace(/stroke-dasharray: [^;]*; /g, '')
    .replace(/stroke-dashoffset: 0; /g, '')
    .replace(/stroke-linejoin: miter; /g, '')
    .replace(/stroke-miterlimit: 4; /g, '')
    .replace(/fill-rule: nonzero; /g, '')
    .replace(/ opacity: 1;/g, '')
    .replace(/ opacity="1"/g, '')
    .replace(/ style=""/g, '')
    .replace(/transform="matrix\(1 0 0 1 0 0\)" /g, '')
    .replace(/\s*\n\s*/g, '')
    .replace(/\s{2,}/g, ' ')
    .replace(/\s+>/g, '>');

// 外圈：描邊的橢圓加上 pathLength，動畫用 stroke-dashoffset 畫出來
// 原檔的 CLIPPATH_xxx 改成短 id；同一個原 id 對到同一個新 id（clipPath 與引用它的 clip-path 要一致）
const clipIds = new Map();
const renameClips = (g) => g.replace(/CLIPPATH_\d+/g, (id) => {
  if (!clipIds.has(id)) clipIds.set(id, `kl-c${clipIds.size + 1}`);
  return clipIds.get(id);
});
const ring = (g, cls) => {
  const out = renameClips(g)
    .replace(/<ellipse style=/, '<ellipse class="kl-ring-line" pathLength="1" style=');
  return `<g class="kl-ring ${cls}">${out}</g>`;
};
ringA = ring(ringA, 'kl-ring--a');
ringB = ring(ringB, 'kl-ring--b');

// 花瓣：每片外面包一層 <g class="kl-petal">（原本的 transform 屬性留在內層，CSS 的 transform 才不會蓋掉它）
let petalN = 0;
flower = flower.replace(/<g transform="matrix\(1 0 0 1 [^"]*"\s*>\s*<path[^>]*\/>\s*<\/g>/g, (p) => `<g class="kl-petal" style="--i:${petalN++}">${p}</g>`);
if (petalN !== 6) throw new Error(`預期 6 片花瓣，實際 ${petalN} 片`);

// 白橢圓 → 遮罩：白色（保留）的底，橢圓改成黑色（挖掉）
const toCut = (g) => renameClips(g).replaceAll('rgb(255,255,255)', 'rgb(0,0,0)');
const mask = `<mask id="kl-cut" maskUnits="userSpaceOnUse" x="0" y="0" width="500" height="500"><rect width="500" height="500" fill="#fff"/>${toCut(cutA)}${toCut(cutB)}</mask>`;

const content = [
  ringA,
  `<g class="kl-flower" mask="url(#kl-cut)">${flower}</g>`,
  `<g class="kl-word">${word}</g>`,
  `<g class="kl-sub">${sub}</g>`,
  ringB,
].join('');

// 先以原畫布繪出，量實際範圍後裁切
const full = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 500" width="1000" height="1000"><defs>${tidy(mask)}</defs>${tidy(content)}</svg>`;
const { info } = await sharp(Buffer.from(full)).trim({ threshold: 1 }).toBuffer({ resolveWithObject: true });
const pad = 2;
const x0 = Math.floor(-info.trimOffsetLeft / 2) - pad;
const y0 = Math.floor(-info.trimOffsetTop / 2) - pad;
const w = Math.ceil(info.width / 2) + pad * 2;
const h = Math.ceil(info.height / 2) + pad * 2;

const inner = `<defs>${tidy(mask)}</defs><g transform="translate(${-x0} ${-y0})">${tidy(content)}</g>`;
const viewBox = `0 0 ${w} ${h}`;

const staticSvg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${viewBox}" width="${w}" height="${h}" role="img" aria-label="Keila Healing">${inner}</svg>\n`;
writeFileSync(path.join(root, 'public/brand/keila-logo.svg'), staticSvg);

const ts = `// 由 scripts/logo/build-keila.mjs 產生，不要手改。原檔：scripts/logo/keila-original.svg
/** public/brand/keila-logo.svg 的原始寬高（<img> 的 width／height 用） */
export const KEILA_LOGO_SIZE = { width: ${w}, height: ${h} } as const;

/** 行內用的 Logo（只有 SiteLoader 用）。花朵群組的原點就是花心，花瓣以 transform-origin: 0 0 綻放 */
export const KEILA_LOGO_SVG = {
  viewBox: ${JSON.stringify(viewBox)},
  inner: ${JSON.stringify(inner)},
};
`;
writeFileSync(path.join(root, 'src/components/brand/keilaLogoData.ts'), ts);

console.log(`viewBox ${viewBox}；靜態檔 ${staticSvg.length} bytes`);
