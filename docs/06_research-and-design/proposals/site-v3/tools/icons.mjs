// 從 lucide-react 原始檔取出圖示節點，存成 SVG 字串（設計稿用，正式站直接用 lucide-react）
import fs from 'node:fs';
const DIR = new URL('../../../../../node_modules/lucide-react/dist/esm/icons/', import.meta.url).pathname;
const names = process.argv.slice(2);
const out = {};
for (const n of names) {
  const src = fs.readFileSync(DIR + n + '.js', 'utf8');
  const m = src.match(/const __iconNode = (\[[\s\S]*?\]);\nconst /);
  const node = Function('return ' + m[1])();
  const inner = node.map(([tag, attrs]) => '<' + tag + ' ' + Object.entries(attrs).filter(([k]) => k !== 'key').map(([k, v]) => `${k}="${v}"`).join(' ') + '/>').join('');
  out[n] = `<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${inner}</svg>`;
}
fs.writeFileSync('icons.json', JSON.stringify(out));
console.log(Object.keys(out).length);
