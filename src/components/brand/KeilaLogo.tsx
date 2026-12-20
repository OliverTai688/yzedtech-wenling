import Image from 'next/image';
import { KEILA_LOGO_SIZE } from './keilaLogoData';

// 正式 Logo（客戶提供，2026-12-20 換上；取代頁首、頁尾、手機選單、後台的金翼小標誌）。
// 圖檔 public/brand/keila-logo.svg 由 scripts/logo/build-keila.mjs 產生，不要手改。
// 旁邊都有「豐盛之翼學苑」文字，所以圖片本身不另外報讀（alt 空字串）。
// SVG 不經 next/image 壓縮（unoptimized），瀏覽器直接快取同一個檔案。
export default function KeilaLogo({ className, priority = false }: { className?: string; priority?: boolean }) {
  return (
    <Image
      src="/brand/keila-logo.svg"
      alt=""
      width={KEILA_LOGO_SIZE.width}
      height={KEILA_LOGO_SIZE.height}
      className={className}
      priority={priority}
      unoptimized
      draggable={false}
    />
  );
}
