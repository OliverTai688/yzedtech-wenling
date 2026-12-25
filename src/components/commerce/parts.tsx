// 提案 E（PRD-006）共用的伺服器元件：結構與 class 名稱照設計稿第十八版（proposals/site-v3/tools/gen_e.py），
// 樣式在 commerce.css。畫面文字一律從 props 傳入（文案集、Boostime 原文、見證資料），元件裡不寫文字。
import Image, { getImageProps } from 'next/image';
import type { ReactNode } from 'react';
import { preload } from 'react-dom';
import Ic from './Ic';
import VoicePlayer from './VoicePlayer';
import { kv } from '@/lib/offering-select';
import { imageSizes, testimonialDisclaimer, type Testimonial } from '@/src/content/testimonials-v3';
import { books, certSets, caseStat } from '@/src/content/evidence';
import { mediaIntro, mediaPartners, mediaShows } from '@/src/data';

const SRC = (name: string) => `/images/offerings/${name}.webp`;

/** public/images/offerings 的圖，帶正確的 width／height（避免版面跳動）。 */
export function Pic({ name, alt, sizes, priority, className }: { name: string; alt: string; sizes: string; priority?: boolean; className?: string }) {
  const [w, h] = imageSizes[name] ?? [800, 800];
  return <Image src={SRC(name)} alt={alt} width={w} height={h} sizes={sizes} priority={priority} className={className} />;
}

export const fullSrc = SRC;

/** 章節裡：直排，原文一直在；購買框裡（mini）：短標常駐。 */
export function RevealIcons({ items, icons, cls = 'e-icons' }: { items: string[]; icons: string[]; cls?: string }) {
  const focus = !cls.includes('mini');
  return (
    <ul className={`${cls}${focus ? ' e-list' : ''}`}>
      {items.map((it, n) => {
        const [k, v] = kv(it);
        return (
          <li key={n} tabIndex={0} className={focus ? 'f-item' : ''}>
            <i>
              <Ic n={icons[n % icons.length]} />
            </i>
            <b>{k ?? ''}</b>
            <p>{v}</p>
          </li>
        );
      })}
    </ul>
  );
}

/** 補充區塊：手機收合（標題當開關），桌機預設展開（CommerceShell 在桌機打開）。 */
export function Solo({ title, children }: { title?: string; children: ReactNode }) {
  if (!title) return <div className="e-solo">{children}</div>;
  return (
    <details className="e-solo" data-mfold="">
      <summary>
        <h3>{title}</h3>
        <Ic n="chevron-down" />
      </summary>
      {children}
    </details>
  );
}

export function Chapter({ n, title, icon, children }: { n: number; title: string; icon: string; children: ReactNode }) {
  return (
    <section className="e-ch rel" id={`ch${n}`} data-ch={n} data-chapter={`ch${n}`}>
      <i className="e-ch-rule" />
      <header className="e-ch-hd">
        <div>
          <div className="e-ch-no">
            <i>
              <Ic n={icon} />
            </i>
            {String(n).padStart(2, '0')}
          </div>
          <h2 className="split">{title}</h2>
        </div>
      </header>
      {children}
    </section>
  );
}

/** 精簡購買列中間：目前章節（編號／總數＋章名），滑過或點開列出全部章節（CommerceShell 更新目前章節）。 */
export function ChapterNav({ titles }: { titles: string[] }) {
  return (
    <div className="e-chnav" tabIndex={0}>
      <span className="cur">
        <b className="no">01</b>
        <small>／{String(titles.length).padStart(2, '0')}</small>
        <em>{titles[0]}</em>
      </span>
      <ol>
        {titles.map((t, n) => (
          <li key={n}>
            <a href={`#ch${n + 1}`} className={n === 0 ? 'on' : ''}>
              <span>{String(n + 1).padStart(2, '0')}</span>
              {t}
            </a>
          </li>
        ))}
      </ol>
    </div>
  );
}

export function Route({ sentence, icons = ['calendar-check', 'credit-card', 'message-circle', 'check'] }: { sentence: string; icons?: string[] }) {
  return (
    <div className="e-route">
      <ol>
        {icons.map((x) => (
          <li key={x}>
            <i>
              <Ic n={x} />
            </i>
          </li>
        ))}
      </ol>
      <p>{sentence}</p>
    </div>
  );
}

/** 購買框：進行方式等基本資訊，一直顯示。 */
export function Facts({ items, icons }: { items: string[]; icons: string[] }) {
  return (
    <ul className="e-facts">
      {items.map((x, n) => {
        const [k, v] = kv(x);
        return (
          <li key={n}>
            <i>
              <Ic n={icons[n]} />
            </i>
            <span>
              <b>{k ?? ''}</b>
              {v}
            </span>
          </li>
        );
      })}
    </ul>
  );
}

/** 形象照：桌機（d）與手機（m）各一張、放在不同位置，用 <picture> 的 media 讓每種螢幕只下載自己那一張
 *（另一個位置拿到 1×1 透明圖）。第一屏的照片是 LCP，設 fetchPriority high。 */
const BLANK = 'data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==';
export function Photo({ name, cls, alt, sizes }: { name: string; cls: 'd' | 'm'; alt: string; sizes: string }) {
  const [w, h] = imageSizes[name] ?? [800, 800];
  const { props } = getImageProps({ src: SRC(name), alt, width: w, height: h, sizes });
  // 和 commerce.css 一致：1023px 以下顯示手機照（.e-photo.m）、隱藏桌機照（.e-photo.d）
  const media = cls === 'm' ? '(max-width: 1023px)' : '(min-width: 1024px)';
  // 在 <head> 預先載入（依 media 只載這種螢幕的那一張）：照片不必和之後才發現的中文字型分頻寬（慢速 4G 量測，ACC-009）
  preload(props.src, { as: 'image', imageSrcSet: props.srcSet, imageSizes: props.sizes, fetchPriority: 'high', media });
  return (
    <figure className={`e-photo ${cls}`}>
      <picture>
        <source media={media} srcSet={props.srcSet} sizes={props.sizes} />
        <img src={BLANK} alt={alt} width={w} height={h} fetchPriority="high" decoding="async" />
      </picture>
    </figure>
  );
}

/** 第一屏：一份看得清楚的證書（比照片小），右上角標出這一組共幾份，點了放大、可左右切換。 */
export function CertBig({ set, cred }: { set: 't' | 'p'; cred: string }) {
  const m = certSets[set].thumbs;
  return (
    <figure className={`e-certbig ${set === 'p' ? 'land' : ''}`}>
      <button type="button" data-lb-set={set} data-lb="0" aria-label={cred}>
        <span className="stack">
          <Pic name={m[0]} alt={cred} sizes="240px" />
        </span>
        <span className="cnt">
          <i>
            <Ic n="files" />
          </i>
          {m.length}
        </span>
        <i className="zm">
          <Ic n="zoom-in" />
        </i>
      </button>
      <figcaption>
        <i>
          <Ic n="badge-check" />
        </i>
        <span>{cred}</span>
      </figcaption>
    </figure>
  );
}

/** 手機：形象照下方一張橫的證書卡（縮圖＋資歷＋份數），點了放大。 */
export function CertM({ set, cred }: { set: 't' | 'p'; cred: string }) {
  const m = certSets[set].thumbs;
  return (
    <button type="button" className="e-certm" data-lb-set={set} data-lb="0">
      <Pic name={m[0]} alt={cred} sizes="96px" />
      <span>
        <i>
          <Ic n="badge-check" />
        </i>
        {cred}
      </span>
      <b>
        <i>
          <Ic n="files" />
        </i>
        {m.length}
      </b>
      <i className="zm">
        <Ic n="zoom-in" />
      </i>
    </button>
  );
}

/** 第一屏左側：形象照為主、證書為輔，下方是她的聲音（媒體專訪）。 */
export function Cover({ photo, alt, set, cred, voice, stat }: { photo: string; alt: string; set: 't' | 'p'; cred: string; voice: { show: string; episode: number }; stat: boolean }) {
  const ms = mediaShows.find((m) => m.show === voice.show);
  const ep = ms?.episodes[voice.episode];
  const i = caseStat.indexOf('500+');
  return (
    <div className="e-cover">
      <div className="e-who">
        <Photo name={photo} cls="d" alt={alt} sizes="420px" />
        <div className="side">
          {stat && (
            <p className="e-stat">
              {caseStat.slice(0, i)}
              <b>500+</b>
              {caseStat.slice(i + 4)}
            </p>
          )}
          <CertBig set={set} cred={cred} />
        </div>
      </div>
      {ms && ep && (ep.audio ? (
        <VoicePlayer show={ms.show} title={ep.title} href={ep.href ?? ep.audio} audio={ep.audio} />
      ) : (
        <a className="e-voice" href={ep.href} target="_blank" rel="noopener">
          <i className="pl">
            <Ic n="play" />
          </i>
          <span>
            <small>{ms.show}</small>
            <b>{ep.title}</b>
          </span>
          <i className="ar">
            <Ic n="headphones" />
          </i>
        </a>
      ))}
    </div>
  );
}

/** 第一屏下方的信任列：資歷（原文）＋出版品＋媒體節目名稱（原文）。 */
export function Trust({ skipExtra = false }: { skipExtra?: boolean }) {
  const mp = mediaPartners;
  let items: [string, string][] = [
    [mp[2], 'badge-check'],
    [caseStat, 'users-round'],
    [mp[0], 'book-open'],
    [mp[1], 'radio'],
  ];
  if (skipExtra) items = items.filter((x) => x[0] !== caseStat);
  const certs = (
    <span className="ev certs">
      {certSets.t.thumbs.map((c, n) => (
        <button key={c} type="button" data-lb-set="t" data-lb={n}>
          <Pic name={c} alt={mp[2]} sizes="64px" />
        </button>
      ))}
    </span>
  );
  const bookEl = (
    <span className="ev books">
      {books.map((b) => (
        <Pic key={b.img} name={b.img} alt={b.alt} sizes="64px" />
      ))}
    </span>
  );
  const ev: Record<number, ReactNode> = { 0: certs, [skipExtra ? 1 : 2]: bookEl };
  return (
    <section className="e-trust">
      <div className="wrap">
        <div className="eyebrow">{mediaIntro.label}</div>
        <ul className={`cred n${items.length}`}>
          {items.map(([t, i], n) => (
            <li key={n}>
              <i>
                <Ic n={i} />
              </i>
              <span>
                {t}
                {ev[n]}
              </span>
            </li>
          ))}
        </ul>
        <ul className="shows">
          {mediaShows.map((x) => (
            <li key={x.show}>{x.show}</li>
          ))}
        </ul>
      </div>
    </section>
  );
}

/** 燈箱：證書、三合一圖、原始截圖共用一個（CommerceShell 控制）。 */
export function Lightbox({ alt }: { alt: string }) {
  const sets = { t: certSets.t.full.map(SRC), p: certSets.p.full.map(SRC) };
  return (
    <dialog className="e-lb" data-sets={JSON.stringify(sets)} aria-label={alt}>
      {/* eslint-disable-next-line @next/next/no-img-element -- 燈箱的圖由點選決定，用原尺寸 WebP */}
      <img alt={alt} />
      <div className="bar">
        <button type="button" className="prev" aria-label="←">
          <Ic n="chevron-left" />
        </button>
        <span className="no" />
        <small className="disc" />
        <button type="button" className="next" aria-label="→">
          <Ic n="chevron-right" />
        </button>
        <button type="button" className="cls" aria-label="×">
          <Ic n="x" />
        </button>
      </div>
    </dialog>
  );
}

function ProofWall({ proofKey, count, name }: { proofKey: string; count: number; name: string }) {
  const files = Array.from({ length: count }, (_, n) => `proof-${proofKey}-${String(n + 1).padStart(2, '0')}`);
  const few = files.length <= 2;
  return (
    <div className={`e-wall${few ? ' few' : ''}`} data-files={JSON.stringify(files.map(SRC))}>
      <ul>
        {files.map((f, n) => (
          <li key={f}>
            <button type="button" data-lb-set="v" data-lb={n} aria-label={`${name} ${n + 1}`}>
              <Pic name={`${f}-m`} alt={`${name} ${n + 1}`} sizes="(max-width: 767px) 80vw, 640px" />
              <i>
                <Ic n="zoom-in" />
              </i>
            </button>
          </li>
        ))}
      </ul>
      {!few && (
        <div className="nav">
          <span className="ct">
            <Ic n="files" />
            {files.length}
          </span>
          <button type="button" className="pv" aria-label="←">
            <Ic n="chevron-left" />
          </button>
          <button type="button" className="nx" aria-label="→">
            <Ic n="chevron-right" />
          </button>
        </div>
      )}
    </div>
  );
}

const SHOW = 3; // 先列幾則，其餘收在 +N

/** 見證章：文字卡只放第 1 級，逐字照三合一圖；原始截圖當證據；最後是三合一圖組。 */
export function Postcards({ items, proofKey, count, name }: { items: Testimonial[]; proofKey: string; count: number; name: string }) {
  const t1 = items.filter((x) => x.tier === 1);
  const raws = t1.filter((x) => x.raw).map((x) => x.raw as string);
  return (
    <div id="proofs" data-raws={JSON.stringify(raws.map(SRC))} data-disc={testimonialDisclaimer}>
      <div className="e-cards t">
        {t1.map((x, n) => (
          <figure key={n} className={`e-card t${n >= SHOW ? ' more' : ''}`}>
            <div className="hd">{x.head}</div>
            <blockquote>{x.quote}</blockquote>
            {x.raw ? (
              <figcaption>
                <button type="button" className="src raw" data-lb-set="r" data-lb={raws.indexOf(x.raw)} aria-label={x.head}>
                  <Pic name={`${x.raw}-t`} alt={x.head} sizes="56px" />
                </button>
                <span>{x.sig}</span>
              </figcaption>
            ) : (
              <figcaption>
                {x.sig}
                <button type="button" className="src" data-lb-set="v" data-lb={x.img - 1} aria-label={`${name} ${x.img}`}>
                  <Ic n="image" />
                </button>
              </figcaption>
            )}
          </figure>
        ))}
      </div>
      {t1.length > SHOW && (
        <button type="button" className="e-tmore">
          +{t1.length - SHOW}
          <Ic n="chevron-down" />
        </button>
      )}
      <p className="e-disc">{testimonialDisclaimer}</p>
      <details className="e-wallbox">
        <summary>
          <Ic n="files" />
          {count}
          <Ic n="chevron-down" />
        </summary>
        <ProofWall proofKey={proofKey} count={count} name={name} />
      </details>
    </div>
  );
}

/** 購買框：決定的地方放一則短見證（第 1 級），點了跳到見證章。 */
export function MiniProof({ items, head }: { items: Testimonial[]; head: string }) {
  const x = items.find((t) => t.head === head);
  if (!x) return null;
  return (
    <a className="e-mproof" href="#proofs">
      <i>
        <Ic n="quote" />
      </i>
      <span>
        <b>{x.head}</b>
        <small>{x.sig}</small>
      </span>
    </a>
  );
}

export function Faq({ items }: { items: { q: string; a: string[] }[] }) {
  return (
    <div className="e-qa">
      {items.map((q, n) => (
        <details key={n}>
          <summary>{q.q}</summary>
          {q.a.map((a, i) => (
            <p key={i}>{a}</p>
          ))}
        </details>
      ))}
    </div>
  );
}

export function PullQuote({ text }: { text: string }) {
  return (
    <p className="e-pull">
      <span className="u">{text}</span>
    </p>
  );
}

export function Checks({ items, cls = 'e-checks' }: { items: string[]; cls?: string }) {
  return (
    <ul className={cls}>
      {items.map((x, n) => (
        <li key={n}>
          <i>
            <Ic n="check" />
          </i>
          {x}
        </li>
      ))}
    </ul>
  );
}

export function DataTable({ header, rows }: { header: string[]; rows: string[][] }) {
  return (
    <table className="e-table">
      <tbody>
        <tr>
          {header.map((h) => (
            <th key={h}>{h}</th>
          ))}
        </tr>
        {rows.map((r, i) => (
          <tr key={i}>
            {r.map((c, j) => (
              <td key={j}>{c}</td>
            ))}
          </tr>
        ))}
      </tbody>
    </table>
  );
}
