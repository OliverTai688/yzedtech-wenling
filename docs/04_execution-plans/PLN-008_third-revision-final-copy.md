# PLN-008 三修：依確認稿 v5 附件完成最後一輪文案替換

> 對應需求：客戶確認稿 v5 附件《三修附件｜完整網站文案》（2026/10/21）。範圍依附件說明：只限已提出的文案與區塊調整，不新增功能；未提出修改的部分維持原樣；不另寫未提供的案例。
> 驗收：[ACC-008](../07_acceptance-and-qa/ACC-008_third-revision-final-copy-acceptance.md)。
> 日期：2026-12-18。

## 1. 來源處理

- docx 的**紅字是客戶新增、刪除線是要刪除的字**。`textutil` 轉文字會看不到這兩種標記，所以另寫轉檔，把刪除線刪掉、紅字保留、「資料核對」標記移除，存成本機的 `docs/網站文案集-三修.md`（與舊文案集一樣不上傳，見 `.gitignore`）。
- docx 的段落樣式（標題 4／5／6）就是頁面結構，服務與課程頁依此轉出，不靠表情符號猜標題。
- 附件含 30 個代號：H01–H03、F01、L01–L03、N01、A01–A05、S01–S07、T01–T06、W01、M01、B01–B03。

## 2. 批次與檔案

| 批次 | 代號 | 做法 | 檔案 |
| --- | --- | --- | --- |
| 1 | S01–S07、T01–T06、W01 | 新產生器依標題層級轉出；段落照確認稿順序（不再依分組重排）；見證依確認稿放入（服務頁各取前 3 則，課程照原文全部）；預約與報名通道成為連結；工作坊依 W01 歸入培訓（`/services/workshop` 永久轉址到 `/training/workshop`）；課程頁首舊費用移除，費用在確認稿的方案表 | `scripts/build-offering-content-v3.py`、`src/content/offerings.ts`、`src/components/offering/*`、`app/services/[id]`、`app/training/[id]`、`src/components/TrainingSection.tsx`、`next.config.js`、`src/data.ts` |
| 2 | H01–H03 | 與現站逐句比對，只有卡片三一處數字不同（「最高業績四千萬」），已更正；H03 與現站一致 | `src/data.ts` |
| 3 | F01 | 導覽加「新手入門」「合作夥伴」；聯繫管道顯示文字照原文；移除不在 F01 的 IG 與免責聲明小字；法律連結改為「隱私權政策｜服務條款｜免責聲明」 | `src/components/Footer.tsx`、`src/data.ts` |
| 4 | L01–L03 | 三份文件換成確認稿全文，頁面安排不變 | `src/data.ts`、`src/components/LegalSection.tsx` |
| 5 | A01、A02、A05 | 逐句比對：A01 人生推進器定義與社群段落有紅字修改，已更新（資源頁同一段社群文字一併更新）；A02、A05 與現站一致 | `src/content/pages.ts`、`src/data.ts` |
| 6 | N01、A03、A04 | 新增 `/start`（新手入門指南，PRD-003 預留的路由）與 `/partners`（合作夥伴：七位師資＋兩類合作招募）；主導覽與頁尾加入口 | `src/content/start.ts`、`src/content/partners.ts`、`src/components/StartSection.tsx`、`src/components/PartnersSection.tsx`、`app/start`、`app/partners` |

## 3. 未處理與原因

| 代號 | 原因 |
| --- | --- |
| H03「刪除線標註的首頁舊區塊依主確認書移除」 | 附件的 H01–H03 沒有刪除線，要移除哪些首頁區塊寫在主確認書，主確認書不在手上 |
| A03 師資照片 | 附件沒有圖片；照片位置先放金翼小標誌，`src/content/partners.ts` 的 `photo` 欄位填路徑即可換上 |
| M01 | 附件註明是參考清單，不是本次建文或上稿清單；媒體頁維持原樣 |
| B01–B03 | 依既有部落格方式處理＝經後台 API 發布到正式資料庫（見 §5 批次 9），2026-12-18 使用者同意發布 |

## 4. 風險

- 服務頁見證取前 3 則（2026-12-18 使用者確認）；日後要換案例，改產生器的 `PROOF_LIMIT` 或指定案例即可。
- 舊產生器 `scripts/build-offering-content.py` 若直接執行會用舊文案集覆蓋 `offerings.ts`，檔頭已加註。

## 5. 第二輪：使用者對待決事項的決定（2026-12-18）

| 批次 | 決定 | 做法 | 檔案 |
| --- | --- | --- | --- |
| 7 | 「8 大服務系統」改成 7（工作坊移到培訓後服務剩 7 項） | 服務頁切換鈕與 `/services` 的頁面說明改成「7 大服務系統」。「8 大靈氣」「8 種以上靈氣」「8 大經典挖掘路徑」數的是靈氣與挖掘路徑，不是服務，維持原文 | `src/data.ts` |
| 8 | 免費資源頁直播時間照確認稿 | 「每週一 21:30-22:30」改成「每月連續3-11天 21:30」（A01 社群段落的說法） | `src/data.ts` |
| 9 | 部落格 B01–B03 發布 | `scripts/blog/build-b01-b03.py` 把三篇全文轉成後台文章 JSON（逐字檢查 0 缺漏）；`scripts/blog/import-posts.mjs` 經後台 API 發布（走和編輯器一樣的驗證與 HTML 產生，已存在的網址代稱會略過）。分類、封面、標籤、摘要留空 | `scripts/blog/*` |
| 10 | 修正確認稿原文錯字 | 見下表；服務課程頁的修正寫在產生器 `TYPO_FIXES`，重新產生不會被蓋回 | `src/data.ts`、`scripts/build-offering-content-v3.py`、`src/content/offerings.ts`、`scripts/blog/build-b01-b03.py` |
| — | 首頁舊區塊 | 先不改，整理首頁區塊清單供討論：[ACC-008 §4](../07_acceptance-and-qa/ACC-008_third-revision-final-copy-acceptance.md#4-首頁區塊清單供討論-h03-舊區塊) | — |

錯字修正：

| 位置 | 原文 | 改成 |
| --- | --- | --- |
| L01 隱私權政策 第四節標題 | 網網站 | 網站 |
| L02 服務條款 會員帳號段落 | 必要的必要的 | 必要的 |
| S01、S02、S07 注意事項 | 精神精神醫療 | 精神醫療 |
| T05 愛情靈氣 學員案例 | 伴侶清單與與信念校準 | 伴侶清單與信念校準 |
| B01 部落格 | 換然一新 | 煥然一新 |
| B02 部落格 | Netfflix | Netflix |

掃描方式：全站內容檔逐一找連續重複的字詞與標點（「，，」「的的」等）及常見錯別字，逐筆人工判斷；「一對一對談」「安排排程」「果斷斷捨離」這類合法用法不改。
