'use client';

import Ic from './Ic';
import EpisodeProgress from '../media/EpisodeProgress';
import { useEpisodeAudio } from '../media/useEpisodeAudio';

// 詳細頁第一屏「她的聲音」：按圓形按鈕在站內播放，右邊的耳機圖示仍連到節目原頁。
export default function VoicePlayer({ show, title, href, audio }: { show: string; title: string; href: string; audio: string }) {
  const p = useEpisodeAudio(audio, title);
  return (
    <div className={`e-voice is-player${p.playing ? ' is-on' : ''}`}>
      <button type="button" className="pl" onClick={p.toggle} aria-pressed={p.playing} aria-label={title}>
        <Ic n={p.playing ? 'pause' : 'play'} />
      </button>
      <span>
        <small>{show}</small>
        <b>{title}</b>
        {p.started && <EpisodeProgress title={title} time={p.time} duration={p.duration} seek={p.seek} />}
      </span>
      <a className="ar" href={href} target="_blank" rel="noopener" aria-label={show}>
        <Ic n="headphones" />
      </a>
    </div>
  );
}
