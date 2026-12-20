# ACC-010 正式 Logo 與首次載入動畫驗收

> 適用範圍：[PRD-007](../01_product-requirements/PRD-007_official-logo-and-loading-animation.md)、[PLN-010](../04_execution-plans/PLN-010_official-logo-and-loading-animation.md)。
> 測試日期：2026-12-20。環境：本機開發版（互動、逐格）與正式建置（`pnpm build` → `next start`，速度與截圖）。
> 截圖：`docs/07_acceptance-and-qa/screenshots/ACC-010/`。

## 1. 自動檢查

- [x] `pnpm lint`：無警告
- [x] `pnpm build`：通過
- [x] `pnpm content:check`：全部規則通過
- [x] 行內 Logo 標記沒有進用戶端 JavaScript（`.next/static` 搜尋 `kl-cut` 為 0 筆）

## 2. Logo

- [x] 網站用 Logo 在白底上與原檔繪出一致；在米色底上沒有白色色塊（原檔的白橢圓已改為遮罩）
- [x] 頁首（桌機 1440px、手機 375px）：44px 高，旁邊是「豐盛之翼學苑」，頁首高度不變 — `desktop-header-zoom.png`、`desktop-home-reduced-motion.png`、`mobile-375-home-header.jpg`
- [x] 手機選單抽屜 — `mobile-375-drawer.jpg`
- [x] 頁尾（實測 51×48px）
- [x] 後台登入頁（實測顯示）；後台頁首同一元件
- [x] 分頁頁首 — `desktop-about.png`（頁首換了；頁首下方的金翼小標誌是裝飾，依 PRD-007 §4 不換）

## 3. 載入動畫

- [x] 逐格檢查（暫停動畫後設定時間）：0.3 秒外圈畫到一半、花瓣開始綻放；0.6 秒「Keila」出現；0.9 秒完整 Logo — `desktop-loader-0.3s.jpg`、`desktop-loader-0.6s.jpg`、`desktop-loader-0.9s.jpg`、`mobile-375-loader-0.88s.jpg`
- [x] 1.35 秒後載入層 `opacity: 0`、`visibility: hidden`
- [x] 同一分頁再次載入：`<html>` 有 `kl-seen`，載入層 `display: none`
- [x] 減少動態效果：CSS 規則存在；以 `--force-prefers-reduced-motion` 截圖，畫面直接是頁面 — `desktop-home-reduced-motion.png`
- [x] `/admin/login` 沒有載入層
- [x] 正式建置首次載入：首次繪製 460ms、最大內容繪製 460ms（首頁 H1），最大內容繪製沒有被載入層延後（本機、未限速）

## 4. 待人工確認

- [ ] 客戶看過載入動畫的節奏與長度（1.35 秒）
- [ ] 實機（iPhone Safari、Android Chrome）首次進站各看一次
- [ ] 慢速 4G 下量一次首次繪製與最大內容繪製（ARC-002 §9 的速度底線）
- [ ] Logo 字樣是「Keila HEALING」，與品牌主體「豐盛之翼學苑」並列是否符合客戶期待
- [ ] 金翼羅盤在首頁與分頁的裝飾用途是否保留（PRD-007 §4）
