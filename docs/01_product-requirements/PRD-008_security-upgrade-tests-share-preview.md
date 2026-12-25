# PRD-008：升級到沒有已知漏洞的版本、補基本測試、轉傳預覽圖

**版本：** 1.0
**日期：** 2026-12-25
**狀態：** Implemented（待驗收，見 ACC-011）
**相關文件：** [RPT-001](../05_audits-and-reports/RPT-001_content-asset-and-motion-gap-proposal.md)（G4 社群分享圖、S2 正式網域）、[RPT-002](../05_audits-and-reports/RPT-002_site-experience-evaluation-and-next-steps.md)（K4 沒有分享預覽）、[PRD-005](./PRD-005_blog-admin-cms-mongodb.md)、[ARC-002](../02_architecture-and-rules/ARC-002_ui-and-interaction-rules.md) §1、[PLN-011](../04_execution-plans/PLN-011_security-upgrade-tests-share-preview.md)、[ACC-011](../07_acceptance-and-qa/ACC-011_security-upgrade-tests-share-preview-acceptance.md)

---

## 1. 概觀

網站已經有真的訪客。這一次不加新功能，只做三件基礎工作：把用到的套件升到沒有已知漏洞的版本、補一組每次改動都能自己跑的測試、讓網址貼到聊天群組時看得到圖片、標題和一句話。**訪客看到與用到的一切要和以前一樣**：版面、文案、價格、首頁動畫、預約、後台都不變。

---

## 2. 異動摘要

| # | 需求 | 現況 | 目標狀態 |
| --- | --- | --- | --- |
| 1 | 升級 | Next.js 15.5.23；`pnpm audit --prod` 99 個已知漏洞 | Next.js 15.5.31（留在 15）、`eslint-config-next` 同版；`pnpm audit --prod` 為 0 |
| 2 | 基本測試 | 沒有測試 | `pnpm test`：不連外、不碰真的資料庫 |
| 3 | 轉傳預覽 | 只有部落格文章有標題與說明，全站都沒有圖片 | 每一頁都有圖片、標題、一句話，圖片網址打得開 |

---

## 3. 詳細需求

### 3.1 升級

- `next`、`eslint-config-next` 固定在 15.5.31，不跳到 16。
- `shadcn` 移除：它是產生元件用的指令工具，網站沒有引用它，99 個已知漏洞裡卻有 69 個是它帶進來的。之後要新增元件時用 `pnpm dlx shadcn@latest add <元件>`，不必裝進專案。
- 其他直接相依的套件（資料庫驅動、圖片壓縮、產生文章 HTML 的 `happy-dom` 與編輯器 Tiptap）升到有修正的版本；不跳大版號，除非修正只在大版號裡。
- 間接相依的套件用鎖定檔更新處理；上游寫死舊版的，才在 `package.json` 的 `pnpm.overrides` 指定。
- 處理不掉的要寫明套件與原因。

### 3.2 基本測試

- 指令是 `pnpm test`，用 Node 內建的 `node --test`，不加新套件。
- 測的是正式建置後的網站（`next start`），和訪客看到的是同一份。沒有建置過、或程式比上次建置新，就先自動建置。
- 範圍：主要頁面打得開而且有標題、不存在的網址回 404、從服務總覽走到預約連結、後台沒登入進不去、轉傳預覽圖打得開。
- 部落格的資料庫用 `tests/helpers/fake-mongo.mjs`：在本機說 MongoDB 的通訊格式，資料放在記憶體。跑的是真正的連線程式與驅動，但不可能連到真的資料庫。另外測「連不上資料庫」時網站照常打得開。
- 測試時的資料庫位址、後台密碼一律由測試指定（隨機產生），開發者電腦上的 `.env.local` 不會被用到。

### 3.3 轉傳預覽

- 每一頁都輸出圖片、標題、一句話：標題與一句話沿用該頁原有的 `<title>` 與描述（`src/data.ts` 的 `pageMeta`、`offeringMeta`），不寫新的說法。
- 圖片一律是 1200×630 的 JPEG：LINE 官方沒有說明支援 WebP，JPEG 最保險。

| 頁面 | 圖片 | 來源 |
| --- | --- | --- |
| 首頁與其他頁 | 展開的金翼、「成為你豐盛之路上的翅膀」、「豐盛之翼學苑」 | `public/brand/emblem-open.svg`、`heroContent.eyebrow`、學苑名稱 |
| 心靈引渡人、希塔基礎 DNA | 該頁原本就有的老師照片 | `public/images/offerings/` |
| 部落格文章 | 文章封面；沒有封面用內文第一張圖；都沒有就用全站那一張 | 後台上傳的圖 |

- 部落格文章的一句話：後台填的摘要；沒填就用文章的第一段原文，超過 120 字才截短。只用在轉傳預覽，給搜尋引擎看的描述不變。
- 部落格的圖存在資料庫、格式是 WebP，另外開一個圖片網址 `/api/blog/images/[id]/share.jpg` 輸出 JPEG。這是 PRD-004「路由不變」以外的新增，只輸出圖片，不是頁面。
- 圖片要用完整網址：正式網站用 Vercel 提供的正式網域（日後換成自有網域會自動跟著換），PR 的試看網址用它自己的網址。

---

## 4. 不在本次範圍內

- 不改任何文案、價格、版面、動畫。
- 不改 Vercel 或任何雲端設定。
- 網站地圖、`robots.txt`、結構化資料、瀏覽器分頁圖示（RPT-002 K4 的其餘部分、RPT-001 G5）。
- `next lint` 換成 ESLint 指令（Next.js 16 才會拿掉）。

---

## 5. 實作檢查清單

- [x] `pnpm audit --prod` 為 0
- [x] `pnpm lint`、`pnpm build`、`pnpm test`、`pnpm content:check` 通過
- [x] 升級前後截圖逐張比對（手機 390、桌機 1440）
- [x] 首頁、服務、部落格文章的預覽圖打得開
- [x] 更新 `AGENTS.md`、ARC-001、ARC-002、MAN-001

---

## 6. 測試／驗證方式

見 [ACC-011](../07_acceptance-and-qa/ACC-011_security-upgrade-tests-share-preview-acceptance.md)。
