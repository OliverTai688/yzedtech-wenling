'use client';

import { useCallback, useEffect, useRef, useState } from 'react';
import { track } from '@/lib/track';

// 站內播放 Podcast 單集（2026-12-20 客戶要求：不要跳出網站）。
// 音檔在第一次按下播放時才載入（不預先下載）；全站同時只播一集，按下另一集會先停掉正在播的。
let current: HTMLAudioElement | null = null;

export function useEpisodeAudio(src: string, title: string) {
  const ref = useRef<HTMLAudioElement | null>(null);
  const [playing, setPlaying] = useState(false);
  const [time, setTime] = useState(0);
  const [duration, setDuration] = useState(0);
  const [started, setStarted] = useState(false);

  useEffect(
    () => () => {
      const a = ref.current;
      if (a) {
        a.pause();
        if (current === a) current = null;
      }
    },
    [],
  );

  const audio = useCallback(() => {
    if (ref.current) return ref.current;
    const a = new Audio();
    a.preload = 'none';
    a.src = src;
    a.addEventListener('play', () => setPlaying(true));
    a.addEventListener('pause', () => setPlaying(false));
    a.addEventListener('ended', () => setPlaying(false));
    a.addEventListener('timeupdate', () => setTime(a.currentTime));
    a.addEventListener('loadedmetadata', () => setDuration(a.duration || 0));
    a.addEventListener('durationchange', () => setDuration(Number.isFinite(a.duration) ? a.duration : 0));
    ref.current = a;
    return a;
  }, [src]);

  const toggle = useCallback(() => {
    const a = audio();
    if (a.paused) {
      if (current && current !== a) current.pause();
      current = a;
      setStarted(true);
      a.play().catch(() => setPlaying(false));
      track('podcast_play', { title });
    } else {
      a.pause();
    }
  }, [audio, title]);

  const seek = useCallback(
    (t: number) => {
      const a = audio();
      a.currentTime = t;
      setTime(t);
    },
    [audio],
  );

  return { playing, started, time, duration, toggle, seek };
}

export function clock(s: number) {
  if (!Number.isFinite(s) || s <= 0) return '0:00';
  const h = Math.floor(s / 3600);
  const m = Math.floor((s % 3600) / 60);
  const sec = Math.floor(s % 60)
    .toString()
    .padStart(2, '0');
  return h ? `${h}:${m.toString().padStart(2, '0')}:${sec}` : `${m}:${sec}`;
}
