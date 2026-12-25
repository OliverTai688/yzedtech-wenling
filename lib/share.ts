import { offeringCommerce } from '../src/content/commerce';
import { teacherName } from '../src/content/evidence';
import { BRAND, pageMeta } from '../src/data';

// 轉傳預覽（PRD-008 §3.3）：網址貼到聊天群組時顯示的圖片、標題、一句話。
// 標題與一句話不用另外寫：openGraph 沒有給 title、description 時，Next.js 會用該頁自己的
// title、description（src/data.ts 的 pageMeta、offeringMeta）。
// 圖片一律是 1200×630 的 JPEG，放在 public/share/，由 scripts/share/build-share-images.mjs 產生。

// 預覽圖要寫完整網址，聊天軟體才抓得到。正式網站用 Vercel 提供的正式網域，日後換成自有網域會自動跟著換；
// PR 的試看網址用它自己的網址，看到的才是那個版本的圖。
const previewHost = process.env.VERCEL_ENV === 'preview' ? process.env.VERCEL_BRANCH_URL || process.env.VERCEL_URL : '';
const host = previewHost || process.env.VERCEL_PROJECT_PRODUCTION_URL || 'yzedtech-wenling.vercel.app';
export const metadataBase = new URL(`https://${host}`);

/** 全站共用的圖：展開的金翼，和首頁第一個畫面相同 */
const wings = { url: '/share/wings.jpg', alt: pageMeta.home.title };

/** openGraph 的共用欄位。頁面自己設定 openGraph 時會整組取代全站的，所以每次都要帶 */
export const shareFields = (image = wings) => ({
  siteName: BRAND,
  locale: 'zh_TW',
  images: [{ ...image, width: 1200, height: 630 }],
});

/** 服務與課程詳細頁：頁面上有老師照片的用同一張照片，其他沿用全站的圖 */
export function offeringShare(id: string) {
  const photo = offeringCommerce[id]?.photo.mobile;
  return photo ? { openGraph: { type: 'website' as const, ...shareFields({ url: `/share/${photo}.jpg`, alt: teacherName }) } } : {};
}
