import PartnersSection from '../../src/components/PartnersSection';
import JourneyNext from '../../src/components/page/JourneyNext';
import CtaBand from '../../src/components/CtaBand';
import { pageMeta } from '../../src/data';

// 三修（2026-12）新增：合作夥伴（確認稿 A03 療癒師團隊、A04 加入我們）。
export const metadata = pageMeta.partners;

export default function Page() {
  return (
    <>
      <PartnersSection />
      <JourneyNext route="/partners" />
      <CtaBand />
    </>
  );
}
