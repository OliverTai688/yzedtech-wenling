'use client';

// 服務總覽的「依需求篩選」：不符合的卡片變淡（不隱藏），網址帶 ?need=N 可預選。
// 卡片在伺服器元件裡，用 data-need 標出對應的需求短名；沒有 JavaScript 時全部卡片照常顯示。
import { useEffect, useState } from 'react';
import Ic from './Ic';

export default function NeedChips({ all, chips }: { all: string; chips: { key: string; title: string; icon: string }[] }) {
  const [on, setOn] = useState('');

  useEffect(() => {
    const n = Number(new URLSearchParams(window.location.search).get('need'));
    if (n > 0 && chips[n - 1]) setOn(chips[n - 1].key);
  }, [chips]);

  useEffect(() => {
    document.querySelectorAll<HTMLElement>('.e-tile[data-need]').forEach((t) => t.classList.toggle('dim', !!on && !(t.dataset.need ?? '').split(' ').includes(on)));
  }, [on]);

  return (
    <div className="e-chips rel" role="group">
      <button type="button" className={on === '' ? 'on' : ''} aria-pressed={on === ''} onClick={() => setOn('')}>
        {all}
      </button>
      {chips.map((c) => (
        <button key={c.key} type="button" className={on === c.key ? 'on' : ''} aria-pressed={on === c.key} onClick={() => setOn(c.key)}>
          <i>
            <Ic n={c.icon} />
          </i>
          {c.title}
        </button>
      ))}
    </div>
  );
}
