// 課程詳細頁（提案 E，PRD-006）：希塔療癒基礎 DNA。照設計稿第十八版 e-course.html（gen_e.py 的 e_course）。
// 文字全部來自 offerings.ts（文案集）、data.ts，以及 commerce.ts 的 Boostime 原文（待客戶同意）。
import Link from 'next/link';
import Ic from './Ic';
import CommerceShell from './CommerceShell';
import { BookLink, BuyProvider, CourseChoices, Gifts, Now, Sel, type People } from './Buy';
import { Chapter, ChapterNav, CertM, Cover, DataTable, Facts, Faq, Lightbox, MiniProof, Photo, Postcards, PullQuote, RevealIcons, Route, Solo, Trust } from './parts';
import { blocksOf, kv, ntNumber, sec, texts } from '@/lib/offering-select';
import { offeringContent } from '@/src/content/offerings';
import { offeringCommerce } from '@/src/content/commerce';
import { teacherName } from '@/src/content/evidence';
import { testimonialsV3 } from '@/src/content/testimonials-v3';
import { offeringsContent, thetaTrainingCourses } from '@/src/data';

export default function CourseCommerce({ id }: { id: string }) {
  const o = offeringContent[id];
  const c = offeringCommerce[id];
  const course = thetaTrainingCourses.find((x) => x.id === id)!;
  const tc = offeringsContent.training;
  const labels = offeringsContent.detail;
  const [t1, t2] = o.title.split('｜').map((x) => x.trim());
  const leadItems = blocksOf({ blocks: o.lead }, 'list')[0].items;
  const testi = testimonialsV3[c.proofKey];
  const href = course.ctaLink ?? '';

  const info = sec(o, '課程資訊');
  const priceTbl = blocksOf(info, 'table')[0];
  const inst = texts(info, 'p').find((t) => t.includes('分期'))!;
  const instShort = inst.match(/支援無卡分期.+?分期/)?.[0] ?? inst;
  const syl = sec(o, '課綱');
  const sylLists = blocksOf(syl, 'list');
  const deliver = sylLists[0].items;
  const gifts = sylLists[1].items;
  const people: People[] = priceTbl.rows.map((r, n) => ({ label: r[0], note: n ? r[1] : '', people: [1, 2, 4][n], off: n ? (ntNumber(r[1]) ?? 0) : 0 }));
  const end = sec(o, '立即報名');
  const endPs = texts(end, 'p');
  const endNote = endPs.find((t) => t.startsWith('('))!;
  const trial = sec(o, '先行體驗');
  const trialLabel = trial.title.split('：')[0];

  // 章 1：困擾 + 從業者
  const s1 = o.sections[0];
  const l1 = blocksOf(s1, 'list');
  const p1 = texts(s1, 'p');
  const c1 = (
    <>
      <RevealIcons items={l1[0].items} icons={['wallet', 'heart-crack', 'battery-low', 'compass']} />
      <Solo title={texts(s1, 'h')[0]}>
        <p className="e-sub">{p1[1]}</p>
        <RevealIcons items={l1[1].items} icons={['scroll-text', 'flame', 'trophy']} cls="e-icons three" />
        <PullQuote text={p1[p1.length - 1]} />
      </Solo>
    </>
  );
  // 章 2：導師故事 → 時間軸
  const s2 = o.sections[1];
  const p2 = texts(s2, 'p');
  const l2 = blocksOf(s2, 'list');
  const h2 = texts(s2, 'h');
  const c2 = (
    <>
      <Solo>
        <PullQuote text={p2[0]} />
        <div className="e-tl">
          <div className="yr">2019</div>
          <details>
            <summary>{h2[0]}</summary>
            {p2.slice(1).map((x, i) => (
              <p key={i}>{x}</p>
            ))}
          </details>
          <RevealIcons items={l2[0].items} icons={['wallet', 'users-round', 'radio']} cls="e-icons three" />
        </div>
      </Solo>
      <h3>{h2[1]}</h3>
      <RevealIcons items={l2[1].items} icons={['brain', 'shield-check', 'sunrise']} cls="e-icons three" />
    </>
  );
  // 章 3：原理 → θ 波 + 升級對照
  const s3 = o.sections[2];
  const p3 = texts(s3, 'p');
  const h3 = texts(s3, 'h');
  const up = blocksOf(s3, 'table')[0];
  const wave = 'M0 60 ' + Array.from({ length: 10 }, (_, i) => `Q ${i * 60 + 30} ${i % 2 === 0 ? 10 : 110} ${i * 60 + 60} 60`).join(' ');
  const c3 = (
    <>
      <div className="e-theta">
        <div className="hz">
          <b>θ</b>
          <span>4–7 Hz</span>
        </div>
        <svg viewBox="0 0 600 120" className="wave" aria-hidden="true">
          <path d={wave} fill="none" stroke="#B5762A" strokeWidth="2" />
        </svg>
      </div>
      <p>{p3[0]}</p>
      <details className="e-more">
        <summary>{h3[0]}</summary>
        <p>{p3[1]}</p>
      </details>
      <h3>{h3[1]}</h3>
      <DataTable header={up.header} rows={up.rows} />
    </>
  );
  // 章 4：10 單元 → 書的目錄
  const units = texts(syl, 'p').filter((t) => t.startsWith('單元'));
  const c4 = (
    <>
      <p className="e-lede">{texts(syl, 'p')[0]}</p>
      <ol className="e-toc rel">
        {units.map((u, n) => {
          const v = u.slice(u.indexOf('：') + 1);
          const m = v.match(/^(\S{4,}|\S+ \S+?)\s(.+)$/);
          const [tt, dd] = m ? [m[1], m[2]] : [v, ''];
          return (
            <li key={n} tabIndex={0} className={`f-item${n >= 4 ? ' mf' : ''}`}>
              <span className="n">{String(n + 1).padStart(2, '0')}</span>
              <b>{tt}</b>
              <p>{dd}</p>
            </li>
          );
        })}
      </ol>
      <button type="button" className="e-mmore">
        +{units.length - 4}
        <Ic n="chevron-down" />
      </button>
      <Solo title={texts(syl, 'h')[0]}>
        <RevealIcons items={deliver} icons={['award', 'book-open', 'leaf', 'infinity', 'play']} cls="e-icons five" />
        <h3>{texts(syl, 'h')[1]}</h3>
        <RevealIcons items={gifts} icons={['gift', 'gift', 'gift']} cls="e-icons three" />
      </Solo>
    </>
  );
  const c5 = <Postcards items={testi} proofKey={c.proofKey} count={c.proofImages} name={t1} />;
  const c6 = <Faq items={blocksOf(sec(o, '常見問題'), 'qa')[0].items} />;
  const pol = blocksOf(info, 'list');
  const c7 = (
    <>
      <RevealIcons items={pol[0].items.slice(0, 2)} icons={['map-pin', 'clock']} cls="e-icons two" />
      <DataTable header={priceTbl.header} rows={priceTbl.rows} />
      <p className="e-sub">{inst}</p>
      <div className="e-qa">
        <details>
          <summary>{texts(info, 'h')[0]}</summary>
          <ul className="e-checks">
            {pol[1].items.map((x, i) => (
              <li key={i}>{x}</li>
            ))}
          </ul>
        </details>
      </div>
    </>
  );
  // 章 8：先行體驗（岔路）
  const tl = blocksOf(trial, 'list');
  const links = blocksOf(trial, 'link');
  const trItems: [string, string, string | undefined][] = [
    [tl[0].items[0], 'radio', undefined],
    [links[0].text, 'users', links[0].href],
    [tl[1].items[0], 'play', undefined],
    [tl[1].items[1], 'headphones', undefined],
  ];
  const c8 = (
    <>
      <Solo>
        <PullQuote text={texts(trial, 'p')[0]} />
      </Solo>
      <ol className="e-path rel">
        {trItems.map(([t, icn, h], i) => {
          const [k, v] = kv(t);
          const inner = (
            <>
              <i>
                <Ic n={icn} />
              </i>
              <b>{k ?? t}</b>
              <p>{k ? v : ''}</p>
            </>
          );
          return (
            <li key={i}>
              {h ? (
                <a href={h} target="_blank" rel="noopener">
                  {inner}
                </a>
              ) : (
                inner
              )}
            </li>
          );
        })}
      </ol>
      <ul className="e-pods">
        {links.slice(1).map((l) => (
          <li key={l.href}>
            <a href={l.href} target="_blank" rel="noopener">
              {l.text}
            </a>
          </li>
        ))}
      </ul>
    </>
  );
  const titles = [...o.sections.slice(0, 7).map((x) => x.title), trial.title];
  const icons = ['compass', 'feather', 'brain', 'book-marked', 'users-round', 'book-open', 'scroll-text', 'map-pin'];
  const contents = [c1, c2, c3, c4, c5, c6, c7, c8];
  const model = { kind: 'course' as const, id, variants: c.variants ?? [], people, shown: c.variantsShown ?? 3 };

  return (
    <CommerceShell page="course">
      <BuyProvider model={model}>
        <div className="e-sbar">
          <div className="wrap">
            <span className="t">
              <b>{course.name}</b>
              <Sel />
            </span>
            <ChapterNav titles={titles} />
            <Now />
            <BookLink href={href} label={tc.enrollLabel} from="sticky-bar" />
          </div>
          <i className="e-progress" />
        </div>
        <main data-line-text={t1}>
          <nav className="e-crumb rel">
            <Link href="/training">{labels.courseBack}</Link> / <Link href="/training">{tc.thetaTrack}</Link> / <span>{course.level}</span>
          </nav>
          <section className="e-pdp">
            <Photo name={c.photo.mobile} cls="m" alt={teacherName} sizes="100vw" />
            <CertM set={c.certSet} cred={tc.credential} />
            <div className="e-left">
              <Cover photo={c.photo.desktop} alt={teacherName} set={c.certSet} cred={tc.credential} voice={c.voice} stat={false} />
            </div>
            <aside className="e-buy rel" id="buy">
              <div className="eyebrow">{tc.thetaTrack}</div>
              <h1 className="long">{t1}</h1>
              <div className="sub">{t2}</div>
              <div className="e-cred">
                <i>
                  <Ic n="badge-check" />
                </i>
                {tc.credential}
              </div>
              <CourseChoices label={priceTbl.header[0]} />
              <div className="e-inst">
                <i>
                  <Ic n="credit-card" />
                </i>
                {instShort}
              </div>
              <div className="e-ctas">
                <BookLink href={href} label={tc.enrollLabel} from="buybox" className="btn btn-gold e-cta" />
                <a className="btn btn-silver" href="#ch8">
                  {trialLabel}
                </a>
              </div>
              <div className="rel">
                <Route sentence={endNote} />
              </div>
              <Gifts items={gifts.map((x) => ({ k: kv(x)[0] ?? '', v: kv(x)[1] }))} />
              <MiniProof items={testi} head={c.miniProofHead} />
              <Facts items={leadItems} icons={['map-pin', 'clock', 'award', 'infinity']} />
            </aside>
          </section>
          <Trust />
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
            <p>{endPs[0]}</p>
            <BookLink href={href} label={tc.enrollLabel} from="end" className="btn btn-gold e-cta" />
            <Route sentence={endNote} />
          </section>
        </main>
        <div className="m-bar">
          <span>
            <Sel as="small" />
            <Now as="b" />
          </span>
          <BookLink href={href} label={tc.enrollLabel} from="mobile-bar" />
        </div>
      </BuyProvider>
    </CommerceShell>
  );
}
