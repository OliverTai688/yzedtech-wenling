'use client';

// 提案 E 頁面的外框與頁面行為（照設計稿第十八版的 COMMON_JS／LB_JS，PRD-006）：
// - .dir-e：樣式範圍（commerce.css 只作用在這裡面）
// - 購買框離開畫面時出現頂部精簡購買列（show-bar）、目前章節、閱讀進度線、重點句金線
// - 桌機打開章末補充區塊（手機維持收合）、「+N」展開、見證圖組左右切換、燈箱
// 沒有 JavaScript 時內容照樣完整（只是沒有這些行為）；減少動態、?static、LINE 內建瀏覽器不跑動畫。
import { useEffect, useRef, useState, type ReactNode } from 'react';
import './commerce.css';

export default function CommerceShell({ page, children }: { page: string; children: ReactNode }) {
  const ref = useRef<HTMLDivElement>(null);
  const [cls, setCls] = useState<string[]>([]);

  useEffect(() => {
    const root = ref.current;
    if (!root) return;
    const add = (c: string, on = true) => setCls((x) => (on ? (x.includes(c) ? x : [...x, c]) : x.filter((y) => y !== c)));
    const q = new URLSearchParams(window.location.search);
    const isStatic = q.has('static') || window.matchMedia('(prefers-reduced-motion: reduce)').matches || /Line\//.test(navigator.userAgent);
    if (isStatic) add('static');
    const off: (() => void)[] = [];

    // 桌機：章末補充區塊預設展開
    if (window.matchMedia('(min-width: 768px)').matches) root.querySelectorAll<HTMLDetailsElement>('details[data-mfold]').forEach((d) => (d.open = true));

    // 購買框離開畫面時，頂部出現精簡購買列
    const buy = root.querySelector('#buy');
    if (buy) {
      const io = new IntersectionObserver(([e]) => add('show-bar', !e.isIntersecting && e.boundingClientRect.top < 0));
      io.observe(buy);
      off.push(() => io.disconnect());
    }

    // 目前章節
    const nav = root.querySelector('.e-chnav');
    if (nav) {
      const links = [...nav.querySelectorAll('a')];
      const no = nav.querySelector('.no');
      const em = nav.querySelector('em');
      const io = new IntersectionObserver(
        (es) =>
          es.forEach((e) => {
            if (!e.isIntersecting) return;
            const i = Number((e.target as HTMLElement).dataset.ch) - 1;
            links.forEach((a, j) => a.classList.toggle('on', i === j));
            if (no) no.textContent = String(i + 1).padStart(2, '0');
            if (em) em.textContent = links[i]?.lastChild?.textContent ?? '';
          }),
        { rootMargin: '-40% 0px -55% 0px' },
      );
      root.querySelectorAll('.e-ch').forEach((c) => io.observe(c));
      off.push(() => io.disconnect());
    }

    // 「+N」展開、見證圖組左右切換、燈箱（事件委派：觸發元素在伺服器元件裡）
    const dlg = root.querySelector<HTMLDialogElement>('dialog.e-lb');
    const img = dlg?.querySelector('img');
    const no = dlg?.querySelector('.no');
    const sets: Record<string, string[]> = dlg ? JSON.parse(dlg.dataset.sets ?? '{}') : {};
    let k = 0;
    let src: string[] = [];
    const show = (n: number) => {
      if (!dlg || !img || !src.length) return;
      k = (n + src.length) % src.length;
      dlg.scrollTop = 0;
      img.src = src[k];
      if (no) no.textContent = `${k + 1}／${src.length}`;
    };
    const onClick = (e: MouseEvent) => {
      const t = e.target as Element;
      const more = t.closest('.e-mmore, .e-tmore') as HTMLElement | null;
      if (more) {
        more.previousElementSibling?.classList.add('all');
        more.hidden = true;
        return;
      }
      const step = t.closest('.e-wall .pv, .e-wall .nx');
      if (step) {
        const ul = step.closest('.e-wall')?.querySelector('ul');
        const w = (ul?.querySelector('li')?.offsetWidth ?? 0) + 20;
        ul?.scrollBy({ left: step.classList.contains('pv') ? -w : w, behavior: 'smooth' });
        return;
      }
      if (!dlg || !img) return;
      if (t.closest('.e-lb .prev')) return show(k - 1);
      if (t.closest('.e-lb .next')) return show(k + 1);
      if (t.closest('.e-lb .cls') || t === dlg) return dlg.close();
      const b = t.closest('[data-lb]') as HTMLElement | null;
      if (!b) return;
      const set = b.dataset.lbSet ?? 't';
      const proofs = root.querySelector<HTMLElement>('#proofs');
      if (set === 'v') sets.v = JSON.parse(root.querySelector<HTMLElement>('.e-wall')?.dataset.files ?? '[]');
      if (set === 'r') sets.r = JSON.parse(proofs?.dataset.raws ?? '[]');
      dlg.classList.toggle('raw', set === 'r');
      dlg.classList.toggle('tall', set === 'v' || set === 'r');
      const dc = dlg.querySelector('.disc');
      if (dc) dc.textContent = set === 'r' ? (proofs?.dataset.disc ?? '') : '';
      src = sets[set] ?? [];
      img.alt = b.getAttribute('aria-label') || img.alt;
      show(Number(b.dataset.lb));
      dlg.showModal();
    };
    const onKey = (e: KeyboardEvent) => {
      if (!dlg?.open) return;
      if (e.key === 'ArrowLeft') show(k - 1);
      if (e.key === 'ArrowRight') show(k + 1);
    };
    root.addEventListener('click', onClick);
    document.addEventListener('keydown', onKey);
    off.push(() => root.removeEventListener('click', onClick), () => document.removeEventListener('keydown', onKey));

    // 動畫只有兩種（第十六版減量）：閱讀進度線、重點句金線
    if (!isStatic) {
      let killed = false;
      (async () => {
        const { gsap } = await import('gsap');
        const { ScrollTrigger } = await import('gsap/ScrollTrigger');
        if (killed) return;
        gsap.registerPlugin(ScrollTrigger);
        add('js-motion');
        const ctx = gsap.context(() => {
          const prog = root.querySelector('.e-progress');
          if (prog) gsap.fromTo(prog, { scaleX: 0 }, { scaleX: 1, ease: 'none', scrollTrigger: { trigger: root.querySelector('.e-story'), start: 'top 70%', end: 'bottom bottom', scrub: true } });
          gsap.utils.toArray<HTMLElement>(root.querySelectorAll('.e-pull')).forEach((el) =>
            gsap.fromTo(el, { '--u': '0%' }, { '--u': '100%', ease: 'none', scrollTrigger: { trigger: el, start: 'top 72%', end: 'top 42%', scrub: 0.6 } }),
          );
        }, root);
        off.push(() => ctx.revert());
      })();
      off.push(() => (killed = true));
    }
    return () => off.forEach((f) => f());
  }, []);

  return (
    <div ref={ref} className={['dir-e', ...cls].join(' ')} data-page={page}>
      {children}
    </div>
  );
}
