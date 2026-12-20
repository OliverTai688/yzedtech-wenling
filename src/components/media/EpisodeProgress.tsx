'use client';

import { clock } from './useEpisodeAudio';

// 播放進度：可拖曳的進度條＋已播／總長（只有數字，沒有文字）。名稱用單集標題，讀屏器才知道是哪一集。
export default function EpisodeProgress({
  title,
  time,
  duration,
  seek,
  className = '',
}: {
  title: string;
  time: number;
  duration: number;
  seek: (t: number) => void;
  className?: string;
}) {
  const max = duration || 0;
  const pct = max ? Math.min(100, (time / max) * 100) : 0;
  return (
    <span className={`ep-prog ${className}`}>
      <input
        type="range"
        min={0}
        max={max || 1}
        step={1}
        value={Math.min(time, max || 1)}
        disabled={!max}
        aria-label={title}
        aria-valuetext={`${clock(time)} / ${clock(max)}`}
        onChange={(e) => seek(Number(e.target.value))}
        style={{ ['--p' as string]: `${pct}%` }}
      />
      <span className="ep-prog__t" aria-hidden="true">
        {clock(time)} / {clock(max)}
      </span>
    </span>
  );
}
