// 服務總覽與課程總覽（提案 E，PRD-006）：每項顯示一句說明、適合對象、價格與預約按鈕。
// 照設計稿第十八版 e-services.html／e-training.html（gen_e.py 的 e_services／e_training）。
import Link from 'next/link';
import Ic from './Ic';
import CommerceShell from './CommerceShell';
import NeedChips from './NeedChips';
import { fitLine, kv, ntNumber } from '@/lib/offering-select';
import { formatNT } from '@/lib/price';
import { offeringContent } from '@/src/content/offerings';
import { bookingPriceRange, offeringCommerce } from '@/src/content/commerce';
import {
  certificationCourses,
  courseBlurbs,
  healerCertificationAddOn,
  needEntries,
  offeringsContent,
  pageMeta,
  serviceBlurbs,
  services,
  serviceTypes,
  thetaTrainingCourses,
  workshopCourses,
} from '@/src/data';

/** 服務：方案最低～最高價；課程：第一列（正式學費）。折扣列（含「折」）不算。沒有金額就用「依當期梯次」等原文。 */
function priceRange(id: string, firstOnly: boolean) {
  const o = offeringContent[id];
  if (!o) return '';
  for (const s of o.sections) {
    for (const b of s.blocks) {
      if (b.type !== 'table' || !b.header.some((h) => h.includes('費') || h.includes('價'))) continue;
      const vals: number[] = [];
      let txt = '';
      for (const r of b.rows) {
        const c = r.slice(1, 3).find((x) => x.includes('NT$')) ?? '';
        if (!c) {
          if (!txt && r.length > 2 && (r[2].includes('定價') || r[2].includes('標示'))) txt = r[2];
          continue;
        }
        if (c.includes('折')) continue;
        const n = ntNumber(c);
        if (n !== null) vals.push(n);
      }
      if (vals.length) {
        if (firstOnly || vals.length === 1) return formatNT(vals[0]);
        return `${formatNT(Math.min(...vals))} – ${Math.max(...vals).toLocaleString('en-US')}`;
      }
      return txt;
    }
  }
  return '';
}

function Tile({
  id,
  name,
  cta,
  ctaLabel,
  infoHref,
  firstOnly,
  need,
}: {
  id: string;
  name: string;
  cta: string;
  ctaLabel: string;
  infoHref: string;
  firstOnly: boolean;
  need?: string;
}) {
  const o = offeringContent[id];
  const [t1, t2] = o ? o.title.split('｜').map((x) => x.trim()) : [name, ''];
  let pr = priceRange(id, firstOnly);
  if (bookingPriceRange[id] && !pr.startsWith('NT$')) pr = bookingPriceRange[id];
  const fit = fitLine(o);
  const blurb = serviceBlurbs[id] ?? courseBlurbs[id] ?? '';
  const { itemLabel } = offeringsContent.services;
  return (
    <li className="e-tile nocover" data-id={id} data-need={need}>
      <i className="rule" />
      <div className="bd">
        <b>{t1}</b>
        <small>{t2}</small>
        <p>{blurb}</p>
        {fit && (
          <p className="fit">
            <i>
              <Ic n="user-round" />
            </i>
            {fit}
          </p>
        )}
        <div className="pr">{pr}</div>
        <div className="act">
          <a className="btn btn-gold sm" href={cta} target="_blank" rel="noopener" data-track-from="overview" data-offering={id}>
            {ctaLabel} ↗
          </a>
          <Link className="d-link" href={infoHref}>
            {itemLabel} →
          </Link>
        </div>
      </div>
    </li>
  );
}

export function ServicesCatalog() {
  const oc = offeringsContent.services;
  const needMap: Record<string, string[]> = {};
  for (const x of needEntries) {
    for (const c of x.ctas) {
      const m = c.href.match(/^\/services\/(.+)$/);
      if (m) (needMap[m[1]] ??= []).push(x.shortLabel);
    }
  }
  const chips = needEntries.filter((x) => x.shortLabel !== '新手');
  return (
    <CommerceShell page="services">
      <main>
        <header className="e-intro rel">
          <div className="eyebrow">{oc.allLabel}</div>
          <h1>{oc.title}</h1>
          <p>{pageMeta.services.description}</p>
          <div className="e-lab">{offeringsContent.helper.needs}</div>
          <NeedChips all={oc.allLabel} chips={chips.map((x, n) => ({ key: x.shortLabel, title: x.title, icon: ['users-round', 'heart-crack', 'trophy', 'sparkles'][n] }))} />
        </header>
        {serviceTypes.map((g, n) => (
          <section key={g.id} className="e-shelf rel">
            <h2>
              <small>{String(n + 1).padStart(2, '0')}</small>
              {g.label}
            </h2>
            <ul className="e-grid">
              {g.serviceIds.map((sid) => {
                const s = services.find((x) => x.id === sid);
                if (!s) return null;
                return <Tile key={sid} id={sid} name={s.name} cta={s.ctaLink} ctaLabel={s.ctaText} infoHref={`/services/${sid}`} firstOnly={false} need={(needMap[sid] ?? []).join(' ')} />;
              })}
            </ul>
          </section>
        ))}
        <div style={{ height: 80 }} />
      </main>
    </CommerceShell>
  );
}

export function TrainingCatalog() {
  const tc = offeringsContent.training;
  const oc = offeringsContent.services;
  const basic = offeringContent['theta-basic'];
  const sylLists = basic.sections.find((s) => s.title.includes('課綱'))!.blocks.filter((b) => b.type === 'list');
  const gifts = (sylLists[1] as { items: string[] }).items;
  const variants = offeringCommerce['theta-basic'].variants ?? [];
  const [a1, a2] = healerCertificationAddOn.name.split('｜');
  return (
    <CommerceShell page="training">
      <main>
        <header className="e-intro rel">
          <div className="eyebrow">{tc.title}</div>
          <h1>{tc.heading}</h1>
          <p>{tc.description}</p>
        </header>
        <section className="e-shelf rel">
          <h2>
            <small>01</small>
            {tc.thetaTrack}
          </h2>
          <div className="e-map">
            <ol>
              {thetaTrainingCourses.map((c, n) => (
                <li key={c.id}>
                  <span className="dot">{n + 1}</span>
                  <div className="lv">{c.level}</div>
                  <b>{c.name}</b>
                  <p>{courseBlurbs[c.id]}</p>
                  <div className="pr">{priceRange(c.id, true)}</div>
                  <div className="act">
                    <a className="btn btn-gold sm" href={c.ctaLink} target="_blank" rel="noopener" data-track-from="overview" data-offering={c.id}>
                      {tc.enrollLabel} ↗
                    </a>
                    <Link className="d-link" href={`/training/${c.id}`}>
                      {oc.itemLabel} →
                    </Link>
                  </div>
                </li>
              ))}
            </ol>
            <div className="e-cred2">
              <i>
                <Ic n="badge-check" />
              </i>
              {tc.credential}
            </div>
            <ul className="e-bundles rel">
              {variants.slice(1, 5).map((v) => {
                const [gk, gv] = kv(gifts[v.gifts - 1] ?? '');
                return (
                  <li key={v.label} tabIndex={0} className={v.gifts === 3 ? 'on' : ''}>
                    <i>
                      <Ic n="gift" />
                    </i>
                    <b>{v.label}</b>
                    <div className="pr">{formatNT(v.price)}</div>
                    <p>
                      <small>{gk}</small>
                      {gv}
                    </p>
                  </li>
                );
              })}
            </ul>
          </div>
        </section>
        <section className="e-shelf rel">
          <h2>
            <small>02</small>
            {tc.reikiTrack}
          </h2>
          <ul className="e-grid">
            {certificationCourses.map((c) => (
              <Tile key={c.id} id={c.id} name={c.name} cta={c.ctaLink ?? ''} ctaLabel={tc.enrollLabel} infoHref={`/training/${c.id}`} firstOnly />
            ))}
          </ul>
        </section>
        <section className="e-shelf">
          <h2>
            <small>03</small>
            {tc.workshopTrack}・{tc.intuitionTrack}
          </h2>
          <ul className="e-grid">
            {workshopCourses.map((c) => (
              <Tile key={c.id} id={c.id} name={c.name} cta={c.ctaLink} ctaLabel={tc.enrollLabel} infoHref={`/training/${c.id}`} firstOnly />
            ))}
            <li className="e-tile soon nocover">
              <i className="rule" />
              <div className="bd">
                <b>{a1}</b>
                <small>{a2}</small>
                <p>{healerCertificationAddOn.objective}</p>
                <div className="act">
                  <span className="o-soon">{tc.comingSoon}</span>
                  <a className="d-link" href={healerCertificationAddOn.ctaLink} target="_blank" rel="noopener">
                    {tc.notifyLabel} ↗
                  </a>
                </div>
              </div>
            </li>
          </ul>
        </section>
        <div style={{ height: 80 }} />
      </main>
    </CommerceShell>
  );
}
