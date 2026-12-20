# PLN-009 換上正式 Logo 與首次載入動畫

> 對應需求：[PRD-006](../01_product-requirements/PRD-006_official-logo-and-loading-animation.md)。
> 驗收：[ACC-009](../07_acceptance-and-qa/ACC-009_official-logo-and-loading-animation-acceptance.md)。
> 日期：2026-12-20。

## 1. 批次

| 批次 | 內容 | 檔案 | 狀態 |
| --- | --- | --- | --- |
| A | 從 Drive 取得 Logo 原檔（經使用者同意下載） | `scripts/logo/keila-original.svg` | ✅ |
| B | 產生網站用 Logo：白橢圓改遮罩、裁切 viewBox、各部位加 class | `scripts/logo/build-keila.mjs` → `public/brand/keila-logo.svg`、`src/components/brand/keilaLogoData.ts` | ✅ |
| C | Logo 元件，換掉五個 Logo 位置 | `src/components/brand/KeilaLogo.tsx`、`Header.tsx`、`MobileNav.tsx`、`Footer.tsx`、`admin/AdminShell.tsx`、`admin/LoginForm.tsx` | ✅ |
| D | 載入動畫 | `src/components/brand/SiteLoader.tsx`、`siteLoader.css`、`app/layout.tsx` | ✅ |
| E | 檢查與截圖 | ACC-009 | ✅ |

## 2. 做法

- **靜態 Logo 用 `<img>`（`next/image`，`unoptimized`）**：12 KB 的 SVG 由瀏覽器快取，頁首、頁尾共用一個檔案；不把整段圖形塞進每頁的 HTML 與 JavaScript。
- **載入動畫用行內 SVG**：動畫要分別控制外圈、花瓣、字樣，必須行內。`SiteLoader` 是伺服器元件，圖形只出現在 HTML，不進用戶端 JavaScript（已確認 `.next/static` 沒有這段標記）。
- **放在頁首旁邊**：由 `SiteChrome` 的 `header` 一起輸出，所以 `/admin` 自然不顯示。
- **只播一次**：`app/layout.tsx` 原本就有在首次繪製前加 `js` 類別的行內指令，同一處用 sessionStorage 判斷，看過就加 `kl-seen`，CSS 讓載入層 `display: none`。
- **花瓣的原點**：每片花瓣外包一層 `<g class="kl-petal">`，原本的 `transform` 屬性留在內層，CSS 的 `transform` 才不會蓋掉它；花朵群組的座標原點就是花心，所以 `transform-origin: 0 0`。

## 3. 風險與處理

| 風險 | 處理 |
| --- | --- |
| 載入層蓋住內容，最大內容繪製被延後 | 底下頁面照常繪製；正式建置實測最大內容繪製＝首次繪製（首頁 H1，460ms，本機） |
| 動畫拖慢進站 | 全長 1.35 秒；不攔點擊；同一分頁只播一次 |
| 沒有 JavaScript 時卡在載入層 | 純 CSS 動畫，結束時 `visibility: hidden` |
| 減少動態效果 | 媒體查詢直接 `display: none` |
| 原檔改版 | 換掉 `keila-original.svg` 後重跑 `node scripts/logo/build-keila.mjs`；腳本會檢查第一層群組數（7）與花瓣數（6），結構不同就停止 |

## 4. 執行紀錄

- 2026-12-20：A–E 完成。`pnpm lint`、`pnpm build`、`pnpm content:check` 通過。
