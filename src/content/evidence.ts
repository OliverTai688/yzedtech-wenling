// 信任證據（PLN-009 §3.2）：證書、出版品與第一屏用到的原文短句。
// 圖檔來自客戶雲端素材庫（證書們、首頁出版品圖），轉成 public/images/offerings/*.webp；
// 用在官網前要客戶確認授權（PRD-006 §5 第 6 項）。

export interface CertSet {
  /** 顯示用（約 600px）與燈箱用（1400px）的檔名，不含副檔名 */
  thumbs: string[];
  full: string[];
}

export const certSets: Record<'t' | 'p', CertSet> = {
  // 希塔導師：基礎 DNA、進階 DNA、深度挖掘、神與我、顯化與豐盛
  t: { thumbs: [1, 2, 3, 4, 5].map((n) => `cert-theta-${n}-m`), full: [1, 2, 3, 4, 5].map((n) => `cert-theta-${n}`) },
  // 希塔療癒師：基礎 DNA、進階 DNA、深度挖掘（原文「官方認證療癒師 (基礎/進階/深度挖掘/)」）
  p: { thumbs: [1, 2, 3].map((n) => `cert-thp-${n}-m`), full: [1, 2, 3].map((n) => `cert-thp-${n}`) },
};

export const books = [
  { img: 'book-7weeks', alt: '《七週遇見對的人》' },
  { img: 'book-goodwoman', alt: '《好女人的情場攻略》' },
];

/** 原文子字串（媒體頁介紹），作為形象照的替代文字 */
export const teacherName = '文齡 Keila';
/** 原文（心靈引渡人頁對首席療癒師的介紹） */
export const healerCredential = '具備美國官方認證希塔療癒師資格';
/** 原文子字串（靈性按摩頁對首席療癒師的介紹）；「500+」在第一屏放大顯示 */
export const caseStat = '具備 500+ 人次個案經驗與教學資歷';
