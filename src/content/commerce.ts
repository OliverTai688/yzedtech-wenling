// 提案 E 的購買資料（PLN-009 §3.1、PRD-006）。
// 方案名稱、時長、價格來自文案集（offerings.ts 的方案表）；套票折扣、報名類型、各類型價格與
// 總覽的價格區間來自 Boostime 預約頁（booking.wenling.tw，2026-12-19／20 讀取），
// 這些不在文案集裡，上線前要客戶書面同意（PRD-006 §5 第 1、8 項）。
// 金額一律存數字，由 lib/price.ts 計算。

export interface Bundle {
  /** 預約頁原文，例如「3次9折」 */
  label: string;
  times: number;
  /** 0.9＝9 折 */
  factor: number;
}

export interface CourseVariant {
  /** 預約頁原文 */
  label: string;
  price: number;
  /** 解鎖幾項「進階連報超值加碼禮」（文案集課綱章的清單，依序） */
  gifts: number;
}

export interface OfferingCommerce {
  /** 見證資料夾名稱（客戶雲端「客戶見證圖檔」底下，也是 testimonialsV3 的 key） */
  proofKey: string;
  /** 三合一圖張數 */
  proofImages: number;
  /** 購買框裡的一則短見證：testimonialsV3 的 head（第 1 級） */
  miniProofHead: string;
  /** 形象照：桌機第一屏、手機最上方（public/images/offerings 的檔名，不含副檔名） */
  photo: { desktop: string; mobile: string };
  /** 第一屏的證書組：t＝導師證書、p＝療癒師證書 */
  certSet: 't' | 'p';
  /** 第一屏「她的聲音」：mediaShows 的節目名稱與第幾集 */
  voice: { show: string; episode: number };
  bundles?: Bundle[];
  variants?: CourseVariant[];
  /** 報名類型先列幾個，其餘收在「+N」 */
  variantsShown?: number;
}

export const offeringCommerce: Record<string, OfferingCommerce> = {
  'personal-1on1': {
    proofKey: 'soul-healing',
    proofImages: 6,
    miniProofHead: '你的希塔療癒很不一樣',
    photo: { desktop: 'keila-offer-d', mobile: 'keila-offer-c' },
    certSet: 'p',
    voice: { show: '美麗佳人 Podcast', episode: 0 },
    bundles: [
      { label: '3次9折', times: 3, factor: 0.9 },
      { label: '6次85折', times: 6, factor: 0.85 },
      { label: '12次8折', times: 12, factor: 0.8 },
    ],
  },
  'theta-basic': {
    proofKey: 'basicdna',
    proofImages: 2,
    miniProofHead: '理性、感性兼具的療癒師',
    photo: { desktop: 'keila-offer-a', mobile: 'keila-bell' },
    certSet: 't',
    voice: { show: '談芯時刻', episode: 0 },
    variants: [
      { label: '基礎班', price: 20000, gifts: 0 },
      { label: '三階', price: 52000, gifts: 1 },
      { label: '三階＋造物主與我（師資班必修）', price: 66600, gifts: 2 },
      { label: '三階+顯化與豐盛', price: 66600, gifts: 2 },
      { label: '五門課合報', price: 80000, gifts: 3 },
      { label: '基礎班複訓（其他老師學生）', price: 10000, gifts: 0 },
    ],
    variantsShown: 3,
  },
};

/** 文案集沒有標價（或只寫「依當期梯次」）的服務：總覽頁改用預約頁價目表的最低～最高價，待客戶確認。 */
export const bookingPriceRange: Record<string, string> = {
  'spiritual-massage': 'NT$ 4,580',
  'group-healing': 'NT$ 1,880 – 11,195',
  'abundance-reiki': 'NT$ 1,680 – 11,195',
  'smoke-prayer': 'NT$ 1,680 – 5,200',
  'five-elements-perfume': 'NT$ 2,680 – 12,680',
};

/** 做成提案 E 版面的詳細頁（兩頁試行，PRD-006）；其他頁維持 OfferingDetail。 */
export const commerceIds = Object.keys(offeringCommerce);
