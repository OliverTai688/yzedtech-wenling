'use client';

import { ArrowUpRight, Mic, Pause, Play, Video } from 'lucide-react';
import EpisodeProgress from '../media/EpisodeProgress';
import { useEpisodeAudio } from '../media/useEpisodeAudio';

// 首頁媒體 slide 的精選單集。有音檔的：整列是播放鍵（站內播放），右邊箭頭連到節目原頁；沒有音檔的照舊往外連。
export default function StageEpisode({ show, kind, title, href, audio }: { show: string; kind: string; title: string; href: string; audio?: string }) {
  const Kind = kind === 'podcast' ? Mic : Video;
  if (!audio) {
    return (
      <a href={href} target="_blank" rel="noopener noreferrer" className="st-ep">
        <span className="st-ep__ic" aria-hidden="true">
          <Kind />
        </span>
        <span className="st-ep__tx">
          <span className="st-ep__show">{show}</span>
          <span className="st-ep__t">{title}</span>
        </span>
        <ArrowUpRight className="st-ep__go" aria-hidden="true" />
      </a>
    );
  }
  return <Playable show={show} title={title} href={href} audio={audio} />;
}

function Playable({ show, title, href, audio }: { show: string; title: string; href: string; audio: string }) {
  const p = useEpisodeAudio(audio, title);
  const Icon = p.playing ? Pause : Play;
  return (
    <div className={`st-ep st-ep--play${p.playing ? ' is-on' : ''}`}>
      <button type="button" className="st-ep__ic st-ep__btn" onClick={p.toggle} aria-pressed={p.playing} aria-label={title}>
        <Icon aria-hidden="true" />
      </button>
      <span className="st-ep__tx">
        <span className="st-ep__show">{show}</span>
        <span className="st-ep__t">{title}</span>
        {p.started && <EpisodeProgress title={title} time={p.time} duration={p.duration} seek={p.seek} className="mt-1" />}
      </span>
      <a href={href} target="_blank" rel="noopener noreferrer" aria-label={title} className="st-ep__out">
        <ArrowUpRight className="st-ep__go" aria-hidden="true" />
      </a>
    </div>
  );
}
