'use client';

// 提案 E 的購買狀態（PLN-009 §4 BuyBox／StickyBuyBar）：購買框、頂部精簡購買列、手機底部購買列、
// 方案對照表共用同一份狀態，不各自計算。選擇會寫進網址查詢字串（plan／qty 或 v／ppl），方便分享與量測。
// 預約按鈕的 booking_click 由 SiteInteractions 送出，這裡只在連結上標 data-offering／data-plan／data-qty。
import { createContext, useCallback, useContext, useEffect, useMemo, useState, type ReactNode } from 'react';
import Ic from './Ic';
import { coursePrice, formatNT, servicePrice } from '@/lib/price';

export interface Plan {
  /** 「方案 A」 */
  k: string;
  /** 「【微光啟航】」 */
  nm: string;
  /** 「主力推薦」 */
  badge: string;
  /** 「60 分鐘」 */
  min: string;
  price: number;
  /** 原文價格「NT$ 2,600」 */
  raw: string;
  who: string;
}

export interface Variant {
  label: string;
  price: number;
  gifts: number;
}

export interface People {
  label: string;
  /** 「每人現折 NT$ 200」；第一列（單人）不顯示 */
  note: string;
  people: number;
  off: number;
}

type ServiceModel = { kind: 'service'; id: string; plans: Plan[]; bundles: { label: string; times: number; factor: number }[]; defaultPlan: number };
type CourseModel = { kind: 'course'; id: string; variants: Variant[]; people: People[]; shown: number };
export type BuyModel = ServiceModel | CourseModel;

interface State {
  m: BuyModel;
  a: number; // 方案或報名類型
  b: number; // 次數或人數
  setA: (n: number) => void;
  setB: (n: number) => void;
}

const Ctx = createContext<State | null>(null);
const useBuy = () => {
  const s = useContext(Ctx);
  if (!s) throw new Error('BuyProvider missing');
  return s;
};

const KEYS = { service: ['plan', 'qty'], course: ['v', 'ppl'] } as const;

export function BuyProvider({ model, children }: { model: BuyModel; children: ReactNode }) {
  const [a, setA0] = useState(model.kind === 'service' ? model.defaultPlan : 0);
  const [b, setB0] = useState(0);
  const [ka, kb] = KEYS[model.kind];
  const maxA = model.kind === 'service' ? model.plans.length : model.variants.length;
  const maxB = model.kind === 'service' ? model.bundles.length + 1 : model.people.length;

  // 網址帶的選擇（例如 ?plan=2&qty=1）
  useEffect(() => {
    const q = new URLSearchParams(window.location.search);
    const pa = Number(q.get(ka));
    const pb = Number(q.get(kb));
    if (q.has(ka) && pa >= 0 && pa < maxA) setA0(pa);
    if (q.has(kb) && pb >= 0 && pb < maxB) setB0(pb);
  }, [ka, kb, maxA, maxB]);

  const write = useCallback((k: string, v: number) => {
    const u = new URL(window.location.href);
    u.searchParams.set(k, String(v));
    window.history.replaceState(window.history.state, '', u);
  }, []);
  const setA = useCallback((n: number) => (setA0(n), write(ka, n)), [ka, write]);
  const setB = useCallback((n: number) => (setB0(n), write(kb, n)), [kb, write]);

  // 方案對照表的「立即預約」：選那個方案並捲回購買框（對照表在伺服器元件裡，用 data-pick 委派）
  useEffect(() => {
    const on = (e: MouseEvent) => {
      const el = (e.target as Element | null)?.closest?.('[data-pick]') as HTMLElement | null;
      if (!el) return;
      e.preventDefault();
      setA(Number(el.dataset.pick));
      document.getElementById('buy')?.scrollIntoView({ behavior: 'smooth' });
    };
    document.addEventListener('click', on);
    return () => document.removeEventListener('click', on);
  }, [setA]);

  const value = useMemo(() => ({ m: model, a, b, setA, setB }), [model, a, b, setA, setB]);
  return <Ctx.Provider value={value}>{children}</Ctx.Provider>;
}

/** 目前的金額與選擇文字（所有顯示位置共用） */
function useQuote() {
  const { m, a, b } = useBuy();
  if (m.kind === 'service') {
    const p = m.plans[a];
    const times = b === 0 ? 1 : m.bundles[b - 1].times;
    const factor = b === 0 ? 1 : m.bundles[b - 1].factor;
    const { now, was } = servicePrice(p.price, times, factor);
    const x = times > 1 ? ` ×${times}` : '';
    return { now, was, sel: `${p.k}・${p.min}${x}`, totalSel: `${p.min}${x}`, plan: p.k, qty: times };
  }
  const v = m.variants[a];
  const pp = m.people[b];
  const { now, was, people } = coursePrice(v.price, pp.people, pp.off, a === 0);
  const x = people > 1 ? ` ×${people}` : '';
  return { now, was, sel: `${v.label}${x}`, totalSel: `${v.label}${x}`, plan: v.label, qty: people };
}

export function Now({ as = 'span', className = 'now' }: { as?: 'span' | 'b'; className?: string }) {
  const { now } = useQuote();
  const T = as;
  return <T className={className}>{formatNT(now)}</T>;
}

export function Sel({ as = 'span', className = 'sel' }: { as?: 'span' | 'small'; className?: string }) {
  const { sel } = useQuote();
  const T = as;
  return <T className={className}>{sel}</T>;
}

/** 預約連結：帶上目前的選擇，給量測用。連到預約頁（Boostime）時加上 booking=true，
 *  打開後直接是預約面板，不用再按一次「立即預約」（2026-12-20 客戶要求）。
 *  Boostime 的網址只能打開面板，方案與數量無法從網址預先選好（只支援 booking、period_uuid、promotion_link_id）。 */
export function withBookingPanel(href: string) {
  try {
    const u = new URL(href);
    if (u.hostname !== 'booking.wenling.tw') return href;
    u.searchParams.set('booking', 'true');
    return u.toString();
  } catch {
    return href;
  }
}

export function BookLink({ href, label, from, className = 'btn btn-gold' }: { href: string; label: string; from: string; className?: string }) {
  const { m } = useBuy();
  const q = useQuote();
  return (
    <a className={className} href={withBookingPanel(href)} target="_blank" rel="noopener" data-track-from={from} data-offering={m.id} data-plan={q.plan} data-qty={q.qty}>
      {label} ↗
    </a>
  );
}

function Total() {
  const q = useQuote();
  return (
    <div className="e-total" aria-live="polite">
      <span className="now">{formatNT(q.now)}</span>
      <s className="was">{q.was ? formatNT(q.was) : ''}</s>
      <span className="sel">{q.totalSel}</span>
    </div>
  );
}

/** 服務：方案單選＋次數（套票） */
export function ServiceChoices({ plansLabel }: { plansLabel: string }) {
  const { m, a, b, setA, setB } = useBuy();
  if (m.kind !== 'service') return null;
  return (
    <>
      <div className="e-lab" id="plans-label">
        {plansLabel}
      </div>
      <div className="e-opts" role="radiogroup" aria-labelledby="plans-label">
        {m.plans.map((p, n) => (
          <label key={p.k} className={`e-opt${n === a ? ' on' : ''}`}>
            <input type="radio" name="plan" checked={n === a} onChange={() => setA(n)} />
            <span className="dot" />
            <span className="nm">
              <small>{p.k}</small>
              {p.nm}
              {p.badge && <em>{p.badge}</em>}
            </span>
            <span className="mi">{p.min}</span>
            <span className="pr">{p.raw}</span>
            <span className="who">{p.who}</span>
          </label>
        ))}
      </div>
      <div className="e-qty rel" role="group">
        <button type="button" className={b === 0 ? 'on' : ''} aria-pressed={b === 0} onClick={() => setB(0)}>
          ×1
        </button>
        {m.bundles.map((x, n) => (
          <button key={x.label} type="button" className={b === n + 1 ? 'on' : ''} aria-pressed={b === n + 1} onClick={() => setB(n + 1)}>
            {x.label}
          </button>
        ))}
      </div>
      <Total />
    </>
  );
}

/** 課程：報名類型（先列 shown 個）＋人數（合報）＋連報加碼禮 */
export function CourseChoices({ label }: { label: string }) {
  const { m, a, b, setA, setB } = useBuy();
  const [all, setAll] = useState(false);
  if (m.kind !== 'course') return null;
  const expanded = all || a >= m.shown;
  return (
    <>
      <div className="e-lab" id="variants-label">
        {label}
      </div>
      <div className={`e-opts rows${expanded ? ' all' : ''}`} role="radiogroup" aria-labelledby="variants-label">
        {m.variants.map((v, n) => (
          <label key={v.label} className={`e-opt slim${n === a ? ' on' : ''}`}>
            <input type="radio" name="v" checked={n === a} onChange={() => setA(n)} />
            <span className="dot" />
            <span className="nm">{v.label}</span>
            <span className="pr">{formatNT(v.price)}</span>
          </label>
        ))}
      </div>
      <button type="button" className="e-optmore" aria-expanded={expanded} hidden={expanded} onClick={() => setAll(true)}>
        <span>+{m.variants.length - m.shown}</span>
        <i>
          <Ic n="chevron-down" />
        </i>
      </button>
      <div className={`e-ppl rel${a === 0 ? '' : ' off'}`} role="group">
        {m.people.map((p, n) => (
          <button key={p.label} type="button" className={n === b ? 'on' : ''} aria-pressed={n === b} onClick={() => setB(n)}>
            <b>{p.label}</b>
            <small>{p.note}</small>
          </button>
        ))}
      </div>
      <Total />
    </>
  );
}

/** 依報名類型解鎖的連報加碼禮（文案集原文） */
export function Gifts({ items }: { items: { k: string; v: string }[] }) {
  const { m, a } = useBuy();
  if (m.kind !== 'course') return null;
  const g = m.variants[a].gifts;
  return (
    <ul className="e-gifts" hidden={!g}>
      {items.map((x, n) => (
        <li key={n} data-g={n + 1} hidden={n + 1 > g}>
          <i>
            <Ic n="gift" />
          </i>
          <span>
            <b>{x.k}</b>
            {x.v}
          </span>
        </li>
      ))}
    </ul>
  );
}
