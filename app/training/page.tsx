import { TrainingCatalog } from '../../src/components/commerce/Catalog';
import JourneyNext from '../../src/components/page/JourneyNext';
import CtaBand from '../../src/components/CtaBand';
import { pageMeta } from '../../src/data';

// 培訓課程總覽頁（PLN-006 P2；提案見 proposals/pages-v2/training）：希塔療癒三階課程與靈氣認證三門
// 以分頁切換，另有即將推出的直覺力培訓。
// <title> 與 description 是文案集原文，集中在 src/data.ts 的 pageMeta。
// 提案 E（PRD-006）：改用經典商品目錄版面（每項有價格與預約按鈕）；舊的 TrainingSection 保留到試行結束。
export const metadata = pageMeta.training;

export default function Page() {
  return (
    <>
      <TrainingCatalog />
      <JourneyNext route="/training" />
      <CtaBand />
    </>
  );
}
