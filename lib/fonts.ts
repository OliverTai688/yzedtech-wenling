import { Noto_Sans_TC, Noto_Serif_TC } from 'next/font/google';

// 全站字體，由 app/layout.tsx 與 pages/_app.tsx（500 錯誤頁）共用。
// 不指定 weight＝使用可變字型：一組 @font-face 涵蓋所有粗細。
// 原本兩套字各載 5 種粗細，光字型樣式表就有 2 × 515KB 且會擋住首次繪製（ACC-003 §5）。
export const notoSansTC = Noto_Sans_TC({
  subsets: ['latin'],
  variable: '--font-noto-sans',
  display: 'swap',
});

export const notoSerifTC = Noto_Serif_TC({
  subsets: ['latin'],
  variable: '--font-noto-serif',
  display: 'swap',
});
