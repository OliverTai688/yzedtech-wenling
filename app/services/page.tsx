import { ServicesCatalog } from '../../src/components/commerce/Catalog';
import JourneyNext from '../../src/components/page/JourneyNext';
import CtaBand from '../../src/components/CtaBand';
import { pageMeta } from '../../src/data';

// 服務項目總覽頁（PLN-006 P2；提案見 proposals/pages-v2/services）：8 項能量療癒服務，可依類型篩選。
// <title> 與 description 是文案集原文，集中在 src/data.ts 的 pageMeta。
// 提案 E（PRD-006）：改用經典商品目錄版面（每項有價格與預約按鈕）；舊的 ServicesSection 保留到試行結束。
export const metadata = pageMeta.services;

export default function Page() {
  return (
    <>
      <ServicesCatalog />
      <JourneyNext route="/services" />
      <CtaBand />
    </>
  );
}
