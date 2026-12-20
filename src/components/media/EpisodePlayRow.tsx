'use client';

import { ArrowUpRight, Pause, Play } from 'lucide-react';
import EpisodeProgress from './EpisodeProgress';
import { useEpisodeAudio } from './useEpisodeAudio';

// 媒體專訪的單集（有音檔的）：左邊播放鍵在站內播放，右邊箭頭仍連到節目原頁。
export default function EpisodePlayRow({ title, top, href, audio }: { title: string; top?: string; href: string; audio: string }) {
  const p = useEpisodeAudio(audio, title);
  const Icon = p.playing ? Pause : Play;
  return (
    <div className="flex w-full items-start gap-3 py-3 text-base">
      <button
        type="button"
        onClick={p.toggle}
        aria-pressed={p.playing}
        aria-label={title}
        className="ep-play mt-0.5 shrink-0"
      >
        <Icon className="size-4" aria-hidden="true" />
      </button>
      <span className="grid min-w-0 flex-1 gap-0.5">
        {top && <span className="text-sm">{top}</span>}
        <span className="font-medium leading-normal text-card-foreground">{title}</span>
        {p.started && <EpisodeProgress title={title} time={p.time} duration={p.duration} seek={p.seek} className="mt-1" />}
      </span>
      <a href={href} target="_blank" rel="noopener noreferrer" aria-label={title} className="ep-out mt-0.5 shrink-0">
        <ArrowUpRight className="size-4" aria-hidden="true" />
      </a>
    </div>
  );
}
