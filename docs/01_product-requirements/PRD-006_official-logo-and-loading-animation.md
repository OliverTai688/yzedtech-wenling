# PRD-006：換上正式 Logo，加入首次載入的 Logo 動畫

**版本：** 1.0
**日期：** 2026-12-20
**狀態：** Ready for Implementation
**相關文件：** [RPT-001](../05_audits-and-reports/RPT-001_content-asset-and-motion-gap-proposal.md)（G1 學苑 Logo、M3 載入動效）、[ARC-002](../02_architecture-and-rules/ARC-002_ui-and-interaction-rules.md) §6 §8、[PLN-009](../04_execution-plans/PLN-009_official-logo-and-loading-animation.md)、[ACC-009](../07_acceptance-and-qa/ACC-009_official-logo-and-loading-animation-acceptance.md)

---

## 1. 概觀

客戶提供正式 Logo，要求「換掉網站最上面的」，並要一個以這個 Logo 做的網站載入動畫。原話：

> 另外網站的主要logo會是（Drive 連結）幫我換掉網站最上面的，已經設計一個網站loading動畫是這個logo的，相關素材可參考（Drive 資料夾）

- 主要 Logo：Drive「Logo／logo」資料夾的 `48631241`（PDF 與 SVG）：雙層金色圓圈、六瓣蜜桃色花（右側兩瓣被字樣遮住）、手寫「Keila」與「HEALING」。
- 同資料夾另有粉、磚紅、深藍三種底色版本與 PNG，沒有動畫檔、Lottie、影片或動畫規格。所以「已經設計一個網站loading動畫」解讀為「要做一個以這個 Logo 為主的載入動畫」，由開發端設計（已向使用者說明這個解讀，使用者同意下載素材後開工）。

---

## 2. 異動摘要

| # | 需求 | 現況 | 目標狀態 |
| --- | --- | --- | --- |
| 1 | 頁首 Logo | 金翼羅盤小標誌（`WingsMark`，替代圖） | 正式 Logo，旁邊仍是「豐盛之翼學苑」文字 |
| 2 | 其他「當 Logo 用」的位置 | 頁尾、手機選單、後台登入與後台頁首都是 `WingsMark` | 一併換成正式 Logo |
| 3 | 載入動畫 | 無 | 首次載入播放約 1.35 秒的 Logo 動畫 |

---

## 3. 詳細需求

### 3.1 Logo 檔案

- 原檔是 Fabric.js 匯出：畫布 500×500，四周大片空白；右側兩片花瓣用兩個白色實心橢圓蓋住。網站底色是米色，白色橢圓會露出來。
- 由 `scripts/logo/build-keila.mjs` 產生網站用檔：白橢圓改成遮罩、依繪出範圍裁切 viewBox。圖形、顏色、比例都不改。
- 產出 `public/brand/keila-logo.svg`（靜態，12 KB）與 `src/components/brand/keilaLogoData.ts`（行內版，給載入動畫）。

### 3.2 Logo 的位置與尺寸

| 位置 | 檔案 | 高度 |
| --- | --- | --- |
| 頁首 | `src/components/Header.tsx` | 44px（桌機與手機相同，頁首高度不變） |
| 手機選單抽屜 | `src/components/MobileNav.tsx` | 40px |
| 頁尾 | `src/components/Footer.tsx` | 48px |
| 後台頁首、登入 | `src/components/admin/AdminShell.tsx`、`LoginForm.tsx` | 36px、64px |

- 圖片旁都有「豐盛之翼學苑」文字，圖片本身 `alt=""`。
- Logo 是圓形徽章、內含小字；44px 時「Keila」可辨識，「HEALING」只是紋理。若客戶另給橫式或單獨圖形版本，再替換。

### 3.3 載入動畫

- 時間軸：金色外圈畫出（0–0.7 秒）→ 六片花瓣由花心依序綻放（0.12–0.97 秒）→ 字樣淡入（0.5–0.85 秒）→ 整層淡出（0.95–1.35 秒）。
- 純 CSS，伺服器輸出的 HTML 一到就開始播，不等 JavaScript；沒有 JavaScript 時也會自己結束。
- 不擋內容：底下的頁面照常繪製（最大內容繪製不延後），遮罩不攔點擊。
- 同一個分頁只播一次（sessionStorage）；站內換頁不會再播。
- 開啟「減少動態效果」的訪客完全不顯示。
- 後台 `/admin` 不顯示。

---

## 4. 不在本次範圍內

- 金翼羅盤（`WingsCompass`）在首頁故事舞台當主角，以及 `WingsMark` 在分頁頁首、行動區塊、合作夥伴、書封等處的裝飾用途：不換。它們是插圖，不是 Logo；要不要改成新 Logo 的花朵，需另外決定。
- 瀏覽器分頁圖示、社群分享圖（RPT-001 G4、G5）：本次不做。
- 粉、磚紅、深藍三種底色版本：本次不用。

---

## 5. 實作檢查清單

- [x] 下載 `48631241.svg`（14 KB）與 `keila_transparent.png`（340 KB，用來比對顏色）
- [x] 產生網站用 Logo 檔，比對原檔繪出結果一致
- [x] 換掉五個 Logo 位置
- [x] 載入動畫、只播一次、減少動態效果時不顯示
- [x] `pnpm lint`、`pnpm build`、`pnpm content:check`
- [x] 桌機與手機截圖（ACC-009）
