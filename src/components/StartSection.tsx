import Link from 'next/link';
import { ArrowRight, ArrowUpRight, Plus } from 'lucide-react';
import PageHero from './page/PageHero';
import PageSection from './page/PageSection';
import { cardClass, summaryClass } from './PageHeader';
import { siteLinks } from '../data';
import { startContent, type StartLink } from '../content/start';

// 新手入門指南（/start，三修確認稿 N01）。所有文字逐字取自 src/content/start.ts。
// 版面沿用內頁的元件：第一個畫面（PageHero）、三種情境各一張卡、免費體驗、常見問題（原生收合）。
const external = (href: string) => href.startsWith('http');
const resolve = (href: string) => (href === 'community' ? siteLinks.community : href);

function TextLink({ link, className = '' }: { link: StartLink; className?: string }) {
  const href = resolve(link.href);
  const Icon = external(href) ? ArrowUpRight : ArrowRight;
  const inner = (
    <>
      <span>{link.label}</span>
      <Icon className="size-4 shrink-0" aria-hidden="true" />
    </>
  );
  return external(href) ? (
    <a href={href} target="_blank" rel="noopener noreferrer" className={`btn-text text-base ${className}`}>
      {inner}
    </a>
  ) : (
    <Link href={href} className={`btn-text text-base ${className}`}>
      {inner}
    </Link>
  );
}

export default function StartSection() {
  const c = startContent;
  return (
    <>
      <PageHero title={c.title} lead={c.lead} />

      <PageSection id="start-welcome" title={c.welcome.title} width="narrow">
        <div className="space-y-4 text-base leading-relaxed text-muted-foreground">
          <p>{c.welcome.intro}</p>
          <ul className="space-y-2">
            {c.welcome.questions.map((q) => (
              <li key={q} className="flex gap-2.5">
                <span aria-hidden="true" className="mt-[0.7em] size-1.5 shrink-0 rounded-full bg-gold-to" />
                <span className="text-card-foreground">{q}</span>
              </li>
            ))}
          </ul>
          <p>{c.welcome.answer}</p>
        </div>
      </PageSection>

      <PageSection id="start-scenarios" title={c.scenariosTitle} lead={c.scenariosLead} width="narrow" tone="tint">
        <ol className="grid gap-5">
          {c.scenarios.map((s) => (
            <li key={s.id} id={s.id} className={`${cardClass} scroll-mt-24 px-5 py-6 md:px-7`}>
              <h3 className="font-serif text-lg font-bold leading-snug text-card-foreground md:text-xl">{s.title}</h3>
              <p className="mt-3 text-base leading-relaxed text-muted-foreground">
                <span className="font-bold text-accent-foreground">{s.situation.label}</span>
                {s.situation.text}
              </p>
              <p className="mt-4 text-sm font-bold tracking-[0.04em] text-accent-foreground">{s.picksLabel}</p>
              <ul className="mt-2 divide-y divide-border/70">
                {s.picks.map((pick) => (
                  <li key={pick.name} className="py-3 text-base leading-relaxed text-muted-foreground">
                    {pick.href ? (
                      <TextLink link={{ label: pick.name, href: pick.href }} className="font-bold" />
                    ) : (
                      <p className="font-bold text-card-foreground">{pick.name}</p>
                    )}
                    <p className="mt-1">{pick.text}</p>
                    {pick.links && (
                      <ul className="mt-1">
                        {pick.links.map((link) => (
                          <li key={link.href}>
                            <TextLink link={link} />
                          </li>
                        ))}
                      </ul>
                    )}
                  </li>
                ))}
              </ul>
            </li>
          ))}
        </ol>
      </PageSection>

      <PageSection id="start-free" eyebrow={c.free.title} title={c.free.heading} lead={c.free.intro} width="narrow">
        <ul className="grid gap-4">
          {c.free.items.map((item) => (
            <li key={item.label} className={`${cardClass} px-5 py-5 md:px-6`}>
              <p className="font-bold text-card-foreground">{item.label}</p>
              <p className="mt-1 text-base leading-relaxed text-muted-foreground">{item.text}</p>
              <TextLink link={item.link} className="mt-1" />
            </li>
          ))}
        </ul>
      </PageSection>

      <PageSection id="start-faq" title={c.faq.title} width="narrow" tone="tint">
        <div className="divide-y divide-border/70 border-y border-border/70">
          {c.faq.items.map((item) => (
            <details key={item.q} name="start-faq" className="disclosure">
              <summary className={summaryClass}>
                <h3 className="font-sans text-base font-bold leading-relaxed">{item.q}</h3>
                <Plus className="disclosure-icon size-4 shrink-0 text-ring" aria-hidden="true" />
              </summary>
              <p className="pb-5 text-base leading-relaxed text-muted-foreground">{item.a}</p>
            </details>
          ))}
        </div>
      </PageSection>
    </>
  );
}
