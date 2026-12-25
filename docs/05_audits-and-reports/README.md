# 05_audits-and-reports

存放盤點、稽核、完成度報告與問題紀錄。

- 文件號格式：`AUD-NNN_<kebab-case-title>.md`（盤點／稽核）、`RPT-NNN_<kebab-case-title>.md`（報告）、`BUG-NNN_<kebab-case-title>.md`（問題紀錄）
- 小型 bug fix 若省略了 PRD/PLN，建議至少在此留一則簡短的 `BUG-NNN` 紀錄問題與修法。

完整規則見 [`docs/00_manual-and-index/MAN-000_docs-usage-manual.md`](../00_manual-and-index/MAN-000_docs-usage-manual.md)。

## 既有文件

- [`AUD-001_official-copy-vs-current-site-audit.md`](./AUD-001_official-copy-vs-current-site-audit.md) — 官方文案集 vs. 現有網站內容稽核。
- [`BUG-001_blog-disappears-when-database-is-unreachable.md`](./BUG-001_blog-disappears-when-database-is-unreachable.md) — 資料庫連不上時文章變成 404 的原因、修法與確認方式。
- [`RPT-002_site-experience-evaluation-and-next-steps.md`](./RPT-002_site-experience-evaluation-and-next-steps.md) — 整體網站體驗評估：框架、評分、缺口與下一步。
