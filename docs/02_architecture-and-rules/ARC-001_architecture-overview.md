# ARC-001 架構總覽

**狀態：** Active
**日期：** 2026-08-18

---

## 1. 總覽

wenling-web 是一個 Next.js 15（App Router）品牌官網，頁面內容來自 `src/data.ts` 靜態資料；唯一的例外是**部落格**：文章與圖片存在 MongoDB，由後台 `/admin` 管理（PRD-005，見 §4.1）。

## 2. 資料夾結構

```text
app/                        # Next.js App Router 路由（每個路由一個資料夾 + page.tsx）
├── layout.tsx               # Root layout：Noto Sans/Serif TC 字體（`lib/fonts.ts`）、Header/Footer、ClientLayoutWrapper
├── page.tsx / HomeClientPage.tsx
├── ClientLayoutWrapper.tsx
├── not-found.tsx
├── globals.css
└── about/ blog/ contact/ faq/ legal/ resources/ services/ testimonials/
    （各自為 page.tsx，部分搭配 <Route>ClientPage.tsx 拆出 client component）

pages/                      # 只有 500 錯誤頁（500.tsx）和它的外框；新頁面一律放 app/

src/
├── components/               # 版面區塊元件（PascalCase 命名，對應區塊功能）
├── data.ts                   # 全站靜態內容（services、courses、blog posts、testimonials、FAQ、resources）
├── types.ts                  # 對應型別定義
└── index.css

assets/                       # 靜態資源
```

## 3. 路由與 Client/Server 拆分模式

- `app/<route>/page.tsx` 預設為 server component。
- 若頁面需要互動（state、事件處理），拆出 `app/<route>/<Route>ClientPage.tsx` 作為 client component，由 `page.tsx` 引入渲染。範例：`blog/BlogClientPage.tsx`、`services/ServicesClientPage.tsx`。
- `ClientLayoutWrapper.tsx` 掛在 root layout，處理需要在所有頁面套用的 client-side 邏輯。

## 4. 資料層

- 沒有資料庫、沒有 CMS。內容集中在 `src/data.ts`，依 `src/types.ts` 定義的型別（`Service`、`ReikiCourse`、`Testimonial`、`BlogPost`、`FAQItem`、`ResourceItem`）組織。
- 元件透過 import `src/data.ts` 取得內容，不應該在元件內寫死文案或另開本地資料檔。
- 若日後需要 CMS 或資料庫，應先在 `docs/01_product-requirements` 建立 PRD 說明資料來源與遷移方式，並在本文件補充架構異動。

### 4.1 部落格（MongoDB，PRD-005／PLN-007）

| 層 | 位置 | 說明 |
| --- | --- | --- |
| 連線 | `lib/db/mongo.ts` | 官方 `mongodb` 驅動；連線存在 `globalThis` 重用；未設定 `MONGODB_URI` 時前台視為沒有文章 |
| 資料 | `lib/blog/repo.ts` | `blogPosts` collection（slug 唯一）；圖片在 GridFS bucket `blogImages` |
| 內容 | `lib/blog/extensions.ts`、`validate.ts`、`render.ts` | 編輯器與伺服器共用同一組 Tiptap 擴充；伺服器清理 JSON（節點、連結、圖片、YouTube 白名單）後產生 HTML |
| 登入 | `middleware.ts`、`lib/admin/session.ts`、`lib/admin/guard.ts` | 單一管理密碼＋HMAC 簽章 cookie；middleware 與每個 API／頁面各檢查一次；寫入 API 限同源 |
| API | `app/api/admin/*`、`app/api/blog/images/[id]` | 後台 CRUD 與上傳；上傳的圖一律經 `lib/blog/compress.ts`（sharp）壓成 ≤ 1 MB 的 WebP 並移除 EXIF 才存；圖片公開輸出，瀏覽器快取 1 小時、Vercel CDN 1 天（刪除的圖最晚一天後失效）；網址後面加 `/share.jpg` 是同一張圖的 1200×630 JPEG，給轉傳預覽用（PRD-008） |
| 畫面 | `app/admin/**`、`src/components/admin/**`；前台 `app/blog/**`、`src/components/blog/**` | 後台不顯示頁首頁尾（`SiteChrome`）；前台靜態快取，儲存時 `revalidatePath` |

環境變數：`MONGODB_URI`、`MONGODB_DB`、`ADMIN_PASSWORD`、`ADMIN_SESSION_SECRET`（見 `.env.example`）。

**資料庫連不上時**（BUG-001）：前台的讀取函式一律丟出錯誤，不能回傳空的結果，否則空的列表和 404 會被存起來，蓋掉原本看得到的文章。

| 情況 | 訪客看到 |
| --- | --- |
| 列表或文章頁已經產生過 | 上一次的內容；約 30 秒後再試著更新 |
| 文章頁還沒產生過，或後台剛存檔、舊內容已清掉 | 中文的 500 頁（`pages/500.tsx`），最多等 8 秒；不會存下來，恢復後就正常 |
| 建置時 | 列表先當成沒有文章，部署照樣成功；上線後的下一次更新補回來 |
| 沒有設定 `MONGODB_URI` | 當成沒有文章，文章頁是 404 |

## 5. 樣式與動畫

- Tailwind CSS 4（`@tailwindcss/postcss`），全域樣式在 `app/globals.css`（`src/index.css` 內容需與其核對是否重複，如發現不一致請在 PRD/PLN 中處理，不要各自修改造成漂移）。
- 動畫使用 `motion`（Framer Motion 後繼套件）。
- 圖示使用 `lucide-react`。

## 6. AI（Gemini）相依現況

- `@google/genai` 已列在 `dependencies`，但目前**沒有任何 `app/api` route 或元件呼叫它**。
- 若要導入 AI 功能（例如聊天諮詢、內容輔助生成），必須：
  1. 先在 `docs/01_product-requirements` 建立 PRD，說明使用情境、輸入輸出、隱私與金鑰管理方式。
  2. API 金鑰只能在 server-side（`app/api/*` route）使用，不可以在 client component 中直接呼叫 Gemini SDK 曝露金鑰。
  3. 依 `.env.example` 的慣例新增對應環境變數說明。

## 7. 其他相依套件（待釐清）

`express`、`dotenv`、`tsx` 目前在 `devDependencies`，但 repo 內沒有看到對應的 server 進入點或腳本使用它們。若確認未使用，建議在對應的稽核文件（`docs/05_audits-and-reports`）記錄並考慮移除；若有用途（例如本地腳本、SSR 前的資料抓取），請補充說明並移到適當的 `dependencies`/`devDependencies` 分類。

## 8. 路徑別名

```json
{ "@/*": ["./*"] }
```

`@/*` 對應 repo 根目錄（非 `src/`），import 時請留意這與許多其他 Next.js 專案「`@/*` 對應 `src/*`」的慣例不同。

## 9. 型別、Lint 與測試

- TypeScript `strict: false`（見 `tsconfig.json`），新增程式碼仍建議盡量寫出明確型別，不要依賴寬鬆設定省略型別。
- `pnpm lint` 為 `next lint`，提交前必須跑過。
- `pnpm test`（PRD-008 §3.2）：Node 內建的 `node --test`，啟動正式建置後的網站（`next start`）來測，不加測試套件。資料庫由 `tests/helpers/fake-mongo.mjs` 在本機模擬 MongoDB 的通訊格式，所以連線程式與驅動都是真的；它只認得網站用到的查詢，遇到沒寫過的會直接報錯，屆時在那裡補上。

## 10. 轉傳預覽（PRD-008 §3.3）

- `app/layout.tsx` 設定全站共用的圖片與正式網址（`lib/share.ts`）；各頁沒有自己設定 `openGraph` 時，Next.js 會用該頁的 `title`、`description` 加上全站的圖。
- 頁面自己設定 `openGraph` 會整組取代全站的設定，所以要帶上 `shareFields()`。
- 網址的主機名稱在建置時由 Vercel 的環境變數決定，沒有就用 `yzedtech-wenling.vercel.app`。
