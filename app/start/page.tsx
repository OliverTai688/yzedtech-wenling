import StartSection from '../../src/components/StartSection';
import JourneyNext from '../../src/components/page/JourneyNext';
import CtaBand from '../../src/components/CtaBand';
import { pageMeta } from '../../src/data';

// 三修（2026-12）新增：新手入門指南（確認稿 N01）。
export const metadata = pageMeta.start;

export default function Page() {
  return (
    <>
      <StartSection />
      <JourneyNext route="/start" />
      <CtaBand />
    </>
  );
}
