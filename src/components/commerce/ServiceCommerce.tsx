// 服務詳細頁（提案 E，PRD-006）：心靈引渡人。照設計稿第十八版 e-service.html（gen_e.py 的 e_service）。
// 文字全部來自 offerings.ts（文案集）、data.ts，以及 commerce.ts 的 Boostime 原文（待客戶同意）。
import Link from 'next/link';
import Ic from './Ic';
import CommerceShell from './CommerceShell';
import { BookLink, BuyProvider, Now, Sel, ServiceChoices, type Plan } from './Buy';
import { Chapter, ChapterNav, Checks, Cover, CertM, Facts, Faq, Lightbox, MiniProof, Photo, Postcards, PullQuote, RevealIcons, Route, Solo, Trust } from './parts';
import { blocksOf, sec, stepsOf, texts } from '@/lib/offering-select';
import { offeringContent } from '@/src/content/offerings';
import { offeringCommerce } from '@/src/content/commerce';
import { healerCredential, teacherName } from '@/src/content/evidence';
import { testimonialsV3 } from '@/src/content/testimonials-v3';
import { offeringsContent, services, serviceTypes, siteLinks } from '@/src/data';

export default function ServiceCommerce({ id }: { id: string }) {
  const o = offeringContent[id];
  const c = offeringCommerce[id];
  const s = services.find((x) => x.id === id)!;
  const type = serviceTypes.find((t) => t.serviceIds.includes(id));
  const labels = offeringsContent.detail;
  const [t1, t2] = o.title.split('｜').map((x) => x.trim());
  const leadItems = blocksOf({ blocks: o.lead }, 'list')[0].items;
  const testi = testimonialsV3[c.proofKey];

  const planSec = sec(o, '方案');
  const tbl = blocksOf(planSec, 'table')[0];
  const plans: Plan[] = tbl.rows.map((r) => {
    const [k, nm0] = r[0].split('：');
    const badge = nm0.match(/\((.+?)\)/)?.[1] ?? '';
    return { k, nm: nm0.replace(/\s*\(.+?\)/, '').trim(), badge, min: r[1], price: Number(r[2].replace(/[^\d]/g, '')), raw: r[2], who: r[3] };
  });
  const dflt = Math.max(0, plans.findIndex((p) => p.badge));
  const end = sec(o, '立即預約');
  const endNote = texts(end, 'p').find((t) => t.startsWith('('))!;
  const endP = texts(end, 'p')[0];
  const guar = blocksOf(planSec, 'list')[0].items;

  // 章 1：困擾 → 圖示；適合對象
  const s1 = o.sections[0];
  const l1 = blocksOf(s1, 'list');
  const p1 = texts(s1, 'p');
  const c1 = (
    <>
      <RevealIcons items={l1[0].items} icons={['heart-crack', 'wallet', 'battery-low', 'cloud-rain']} />
      <Solo>
        <PullQuote text={p1[1]} />
        <h3>{p1[2]}</h3>
        <Checks items={l1[1].items} />
      </Solo>
    </>
  );
  // 章 2：冰山 + 三大轉變
  const s2 = o.sections[1];
  const p2 = texts(s2, 'p');
  const h2 = texts(s2, 'h');
  const trans = blocksOf(s2, 'list')[0].items;
  const c2 = (
    <>
      <div className="e-ice rel">
        <svg viewBox="0 0 420 360" className="berg" aria-hidden="true">
          <defs>
            <linearGradient id="sea" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0" stopColor="#3B5B73" />
              <stop offset="1" stopColor="#1C2C3A" />
            </linearGradient>
          </defs>
          <rect x="0" y="92" width="420" height="268" fill="url(#sea)" rx="6" />
          <path d="M0 92 Q 52 84 105 92 T 210 92 T 315 92 T 420 92" fill="none" stroke="#F0C875" strokeWidth="1.5" />
          <path className="tip" d="M168 92 L196 46 L208 58 L222 34 L250 92 Z" fill="#FFF8E8" />
          <path className="deep" d="M160 92 L258 92 L300 132 L332 212 L306 288 L236 334 L150 326 L96 262 L104 172 Z" fill="#E7D9BE" opacity=".9" />
          <text x="262" y="60" className="pct">
            5%
          </text>
          <text x="214" y="238" textAnchor="middle" className="pct big">
            95%
          </text>
        </svg>
        <div className="e-ice-t">
          <p>{p2[0]}</p>
          <details>
            <summary>{h2[0]}</summary>
            <p>{p2[1]}</p>
            <p>{p2[2]}</p>
          </details>
        </div>
      </div>
      <Solo title={h2[1]}>
        <RevealIcons items={trans} icons={['brain', 'sparkles', 'sunrise']} cls="e-icons three" />
      </Solo>
    </>
  );
  // 章 3：方案對照（重複一次購買入口）
  const c3 = (
    <>
      <p className="e-lede">{texts(planSec, 'p')[0]}</p>
      <div className="e-compare rel">
        {plans.map((p, n) => {
          const [num, unit] = p.min.split(' ');
          return (
            <div key={p.k} className={`e-col${n === dflt ? ' hot' : ''}`}>
              {p.badge ? <em>{p.badge}</em> : <em className="ghost">.</em>}
              <small>{p.k}</small>
              <h4>{p.nm}</h4>
              <div className="big">
                {num}
                <span>{unit}</span>
              </div>
              <div className="pr">{p.raw}</div>
              <p>{p.who}</p>
              <a className={`btn ${n === dflt ? 'btn-gold' : 'btn-ghost'}`} href="#buy" data-pick={n}>
                {s.ctaText} ↗
              </a>
            </div>
          );
        })}
      </div>
      <Solo title={texts(planSec, 'h')[0]}>
        <RevealIcons items={guar} icons={['file-text', 'shield-check', 'clock']} cls="e-icons three" />
      </Solo>
    </>
  );
  // 章 4：航線四步
  const stepSec = sec(o, '施作');
  const { steps, intro } = stepsOf(stepSec);
  const c4 = (
    <>
      <p className="e-lede">{intro}</p>
      <div className="e-voyage rel">
        <div className="line">
          <i className="fill" />
        </div>
        <ol>
          {steps.map((x, n) => (
            <li key={n}>
              <span className="n">{n + 1}</span>
              <b>{x.t}</b>
              <p>{x.d}</p>
            </li>
          ))}
        </ol>
      </div>
      <Solo title={texts(stepSec, 'h')[0]}>
        <RevealIcons items={blocksOf(stepSec, 'list')[0].items} icons={['headphones', 'sparkles', 'feather']} cls="e-icons three" />
      </Solo>
    </>
  );
  const c5 = <Postcards items={testi} proofKey={c.proofKey} count={c.proofImages} name={t1} />;
  const notes = sec(o, '注意事項');
  const c6 = (
    <ul className="e-checks e-safe">
      {blocksOf(notes, 'list')[0].items.map((x, n) => (
        <li key={n}>
          <i>
            <Ic n={['shield-check', 'calendar-check', 'user-round'][n % 3]} />
          </i>
          <span>{x}</span>
        </li>
      ))}
    </ul>
  );
  const c7 = <Faq items={blocksOf(sec(o, '常見問題'), 'qa')[0].items} />;
  const titles = [...o.sections.slice(0, 5).map((x) => x.title), notes.title, o.sections[5].title];
  const icons = ['compass', 'mountain', 'gift', 'ship', 'feather', 'shield-check', 'book-open'];
  const contents = [c1, c2, c3, c4, c5, c6, c7];
  const model = { kind: 'service' as const, id, plans, bundles: c.bundles ?? [], defaultPlan: dflt };

  return (
    <CommerceShell page="service">
      <BuyProvider model={model}>
        <div className="e-sbar">
          <div className="wrap">
            <span className="t">
              <b>{t1}</b>
              <Sel />
            </span>
            <ChapterNav titles={titles} />
            <Now />
            <BookLink href={s.ctaLink} label={s.ctaText} from="sticky-bar" />
          </div>
          <i className="e-progress" />
        </div>
        <main data-line-text={t1}>
          <nav className="e-crumb rel">
            <Link href="/services">{labels.serviceBack}</Link> / <Link href="/services">{type?.label}</Link> / <span>{t1}</span>
          </nav>
          <section className="e-pdp">
            <Photo name={c.photo.mobile} cls="m" alt={teacherName} sizes="100vw" />
            <CertM set={c.certSet} cred={healerCredential} />
            <div className="e-left">
              <Cover photo={c.photo.desktop} alt={teacherName} set={c.certSet} cred={healerCredential} voice={c.voice} stat />
            </div>
            <aside className="e-buy rel" id="buy">
              <div className="eyebrow">{type?.label}</div>
              <h1>{t1}</h1>
              <div className="sub">{t2}</div>
              <Facts items={leadItems} icons={['headphones', 'user-round', 'file-text']} />
              <ServiceChoices plansLabel={labels.groups.plans ?? ''} />
              <div className="e-ctas">
                <BookLink href={s.ctaLink} label={s.ctaText} from="buybox" className="btn btn-gold e-cta" />
                <a className="btn btn-silver" href={siteLinks.line} target="_blank" rel="noopener">
                  {labels.lineLabel}
                </a>
              </div>
              <div className="rel">
                <Route sentence={endNote} />
              </div>
              <MiniProof items={testi} head={c.miniProofHead} />
            </aside>
          </section>
          <Trust skipExtra />
          <Lightbox alt={t1} />
          <section className="e-leadp">
            <p>{(o.lead[1] as { text: string }).text}</p>
          </section>
          <div className="e-story">
            {contents.map((x, n) => (
              <Chapter key={n} n={n + 1} title={titles[n]} icon={icons[n]}>
                {x}
              </Chapter>
            ))}
          </div>
          <section className="e-end">
            {/* eslint-disable-next-line @next/next/no-img-element -- 裝飾用 SVG */}
            <img src="/brand/emblem-open.svg" alt="" width={120} height={120} />
            <h2>{end.title}</h2>
            <p>{endP}</p>
            <BookLink href={s.ctaLink} label={s.ctaText} from="end" className="btn btn-gold e-cta" />
            <Route sentence={endNote} />
          </section>
        </main>
        <div className="m-bar">
          <span>
            <Sel as="small" />
            <Now as="b" />
          </span>
          <BookLink href={s.ctaLink} label={s.ctaText} from="mobile-bar" />
        </div>
      </BuyProvider>
    </CommerceShell>
  );
}
