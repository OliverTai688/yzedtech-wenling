// 產生轉傳預覽圖（PRD-008 §3.3）：網址貼到聊天群組時顯示的圖片，1200×630 的 JPEG，放在 public/share/。
// 執行：node scripts/share/build-share-images.mjs
//
// 要用到 Playwright 與 Google Fonts（畫金翼那一張的字）。Playwright 不是專案的相依套件，需要時才裝，
// 做法和 scripts/visual-qa.mjs 相同。
//
// 換圖時檔名也要換（並改 lib/share.ts）：聊天軟體會把同一個網址的舊圖記住好幾天。
import { mkdirSync, readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import sharp from 'sharp';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const out = path.join(root, 'public/share');
const SIZE = { width: 1200, height: 630 };
const jpeg = (image, name) => image.jpeg({ quality: 86, mozjpeg: true, chromaSubsampling: '4:4:4' }).toFile(path.join(out, name));
mkdirSync(out, { recursive: true });

// 1. 老師照片：詳細頁原本就在用的橫式照片（src/content/commerce.ts 的 photo.mobile），只裁切，靠上才不會切到頭
for (const name of ['keila-offer-c', 'keila-bell']) {
  await jpeg(sharp(path.join(root, `public/images/offerings/${name}.webp`)).resize({ ...SIZE, position: 'top' }), `${name}.jpg`);
}

// 2. 全站用的金翼：文字是 src/data.ts 的 heroContent.eyebrow 與學苑名稱。
// 重要的內容都放在正中間 630 寬以內，有些聊天軟體會裁成正方形縮圖。
const emblem = readFileSync(path.join(root, 'public/brand/emblem-open.svg')).toString('base64');
const html = `<!doctype html><html lang="zh-Hant-TW"><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+TC:wght@700&display=block" rel="stylesheet">
<style>
  body { margin: 0; width: 1200px; height: 630px; overflow: hidden; position: relative; text-align: center;
    font-family: 'Noto Serif TC'; font-weight: 700; color: #3A2A18;
    background:
      radial-gradient(ellipse 46% 60% at 50% 40%, #fffefa 0, rgba(255,254,250,.85) 40%, rgba(255,254,250,0) 100%),
      repeating-conic-gradient(from 0deg at 50% 46%, rgba(245,217,138,.20) 0deg 5deg, rgba(245,217,138,0) 5deg 14deg),
      radial-gradient(circle at 50% 46%, #FCE7A8 0, #FBF1DD 62%, #F8E6BE 100%); }
  img { position: absolute; left: 50%; top: 22px; height: 408px; transform: translateX(-50%); }
  p { position: absolute; left: 0; right: 0; margin: 0; line-height: 1; }
  .line { top: 468px; font-size: 52px; letter-spacing: .05em; text-indent: .05em; }
  .name { top: 552px; font-size: 32px; letter-spacing: .24em; text-indent: .24em; color: #8A5415; }
</style>
<img src="data:image/svg+xml;base64,${emblem}" alt="">
<p class="line">成為你豐盛之路上的翅膀</p>
<p class="name">豐盛之翼學苑</p>`;

const { chromium } = createRequire(import.meta.url)('playwright');
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: SIZE, deviceScaleFactor: 2 });
await page.setContent(html, { waitUntil: 'networkidle' });
if (!(await page.evaluate(() => document.fonts.ready.then(() => document.fonts.check("700 52px 'Noto Serif TC'", '翅膀'))))) {
  throw new Error('字體沒有載入，請確認可以連到 Google Fonts');
}
await jpeg(sharp(await page.screenshot()).resize(SIZE), 'wings.jpg');
await browser.close();
