# PLN-011：升級、基本測試、轉傳預覽圖實作計畫

**狀態：** In Progress
**日期：** 2026-12-25
**前置 PRD：** [PRD-008](../01_product-requirements/PRD-008_security-upgrade-tests-share-preview.md)
**驗收：** [ACC-011](../07_acceptance-and-qa/ACC-011_security-upgrade-tests-share-preview-acceptance.md)

---

## 1. 批次

| 批次 | 內容 | 檔案 | 狀態 |
| --- | --- | --- | --- |
| A | 升級前留底：檢查結果、每頁內容、手機與桌機截圖、實際點一遍預約與後台 | 不進版控 | ✅ |
| B | 升級 Next.js 與其他套件，處理到 `pnpm audit --prod` 為 0 | `package.json`、`pnpm-lock.yaml` | |
| C | 基本測試 | `tests/site.test.mjs`、`tests/helpers/*` | |
| D | 轉傳預覽 | `src/data.ts`、`app/layout.tsx`、詳細頁與部落格文章頁、`public/share/*`、`scripts/share/` | |
| E | 升級前後比對、文件、草稿 PR | `docs/**`、`AGENTS.md` | |

---

## 2. 做法

- **比對方法**：升級前的網站另外留一份，和升級後的用同一支程式、同一份假資料截圖。先讓升級前的自己和自己比一次，知道哪些差異是動畫本來就會有的。
- **假資料庫而不是假的模組**：測試跑的是 `next start`，沒辦法從外面替換程式裡的模組；改在通訊那一層假造，連驅動升級也一起測到。
- **預覽圖是靜態檔**：全站那一張與兩張照片由 `scripts/share/build-share-images.mjs` 產生後放進版控，由網站直接輸出，不需要在執行時運算，也不會失敗。只有部落格的圖需要即時轉檔。
- **不動 PR #9 改的段落**：PR #9（預約面板、站內播 Podcast）也會改 `src/data.ts`，預覽圖的改動只放在 `pageMeta` 附近。

---

## 3. 風險與處理

| 風險 | 處理 |
| --- | --- |
| 驅動、圖片壓縮、編輯器升級後行為改變，影響後台發文 | 升級前後用同一份內容各發一次文，比對產生的 HTML；實際點一遍登入、上傳、編輯 |
| 覆寫間接相依的版本造成建置問題 | 只覆寫同一個大版號內的修正版；建置與截圖都要過 |
| 測試誤連真的資料庫 | 測試自己指定資料庫位址；以放了假位址的 `.env.local` 實測過不會被讀到 |
| 每一頁都用到的設定（`app/layout.tsx`）改壞 | 只加 `<head>` 裡的預覽資訊，內文不動；用每頁內容逐字比對確認 |
| 部落格圖片網址被大量要求轉檔 | 和原本的圖片網址一樣由 Vercel CDN 快取一天 |

---

## 4. 執行紀錄

- 2026-12-25：批次 A 完成。升級前 `pnpm lint`、`pnpm build`、`pnpm content:check` 都通過。
