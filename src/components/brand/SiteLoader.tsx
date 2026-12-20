import { KEILA_LOGO_SVG } from './keilaLogoData';
import './siteLoader.css';

// 首次載入的 Logo 動畫（PRD-007）。
// - 純 CSS：伺服器輸出的 HTML 一到就開始播，不等 JavaScript；約 1.35 秒後自己淡出，沒有 JavaScript 也會結束。
// - 不擋內容：底下的頁面照常繪製，遮罩不攔點擊（pointer-events: none）。
// - 同一個分頁只播一次：app/layout.tsx 的行內指令用 sessionStorage 判斷，看過就在 <html> 加上 kl-seen。
// - 開啟「減少動態效果」的訪客完全不顯示。
export default function SiteLoader() {
  return (
    <div className="site-loader" aria-hidden="true">
      <svg
        className="site-loader__logo"
        viewBox={KEILA_LOGO_SVG.viewBox}
        focusable="false"
        // 內容是建置時由自家腳本產生的固定字串
        dangerouslySetInnerHTML={{ __html: KEILA_LOGO_SVG.inner }}
      />
    </div>
  );
}
