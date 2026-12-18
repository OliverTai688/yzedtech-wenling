import { Mail, MessageCircle, Plus } from 'lucide-react';
import PageHero from './page/PageHero';
import PageSection from './page/PageSection';
import WingsMark from './brand/WingsMark';
import { cardClass, summaryClass } from './PageHeader';
import { siteLinks } from '../data';
import { partnersContent, type TeamMember } from '../content/partners';

// 合作夥伴（/partners，三修確認稿 A03 療癒師團隊、A04 加入我們）。文字逐字取自 src/content/partners.ts。
// - 師資卡：照片位置（客戶提供前顯示金翼小標誌）、姓名、身分、一句話；介紹收在原生收合裡，七張卡不會太長。
// - 加入我們：兩類合作各一張卡，最後是應徵方式（Email 與官方 LINE 連結）。不加表單（確認稿：不另增加招募表單）。
const dot = <span aria-hidden="true" className="mt-[0.7em] size-1.5 shrink-0 rounded-full bg-gold-to" />;

function Bullets({ items }: { items: string[] }) {
  return (
    <ul className="space-y-2">
      {items.map((item) => (
        <li key={item} className="flex gap-2.5">
          {dot}
          <span>{item}</span>
        </li>
      ))}
    </ul>
  );
}

function MemberCard({ member, index }: { member: TeamMember; index: number }) {
  return (
    <li className={`${cardClass} flex flex-col px-5 py-6 md:px-6`}>
      <div className="flex items-center gap-4">
        {member.photo ? (
          // eslint-disable-next-line @next/next/no-img-element
          <img src={member.photo} alt={member.name} className="size-20 shrink-0 rounded-full object-cover" />
        ) : (
          <span aria-hidden="true" className="flex size-20 shrink-0 items-center justify-center rounded-full border border-border bg-popover">
            <WingsMark className="h-7 w-auto opacity-60" />
          </span>
        )}
        <div className="min-w-0">
          <h3 className="font-serif text-lg font-bold leading-snug text-card-foreground md:text-xl">{member.name}</h3>
          <p className="mt-1 text-sm font-semibold text-accent-foreground">{member.role}</p>
        </div>
      </div>
      <p className="mt-4 text-base leading-relaxed text-card-foreground">{member.quote}</p>
      <details name="partners-team" className="disclosure mt-3 border-t border-border/70" open={index === 0}>
        <summary className={summaryClass}>
          <span className="text-sm font-bold text-accent-foreground">{member.blocks.map((b) => b.label).join('・')}</span>
          <Plus className="disclosure-icon size-4 shrink-0 text-ring" aria-hidden="true" />
        </summary>
        <div className="space-y-4 pb-2 text-base leading-relaxed text-muted-foreground">
          {member.blocks.map((block) => (
            <div key={block.label} className="space-y-2">
              <p>
                <span className="font-bold text-card-foreground">【{block.label}】</span>
                {block.text}
              </p>
              {block.items.length > 0 && <Bullets items={block.items} />}
            </div>
          ))}
        </div>
      </details>
    </li>
  );
}

export default function PartnersSection() {
  const { team, join } = partnersContent;
  return (
    <>
      <PageHero title={team.title} lead={team.tagline} />

      <PageSection id="partners-team" lead={team.intro} width="wide">
        <ul className="grid items-start gap-5 md:grid-cols-2">
          {team.members.map((member, index) => (
            <MemberCard key={member.name} member={member} index={index} />
          ))}
        </ul>
      </PageSection>

      <PageSection id="partners-join" title={join.title} lead={join.tagline} width="narrow" tone="tint">
        <div className="space-y-4 text-base leading-relaxed text-muted-foreground">
          {join.intro.map((text) => (
            <p key={text}>{text}</p>
          ))}
        </div>
        <h3 className="mt-8 font-serif text-xl font-bold text-card-foreground">{join.rolesTitle}</h3>
        <ol className="mt-4 grid gap-5">
          {join.roles.map((role, index) => (
            <li key={role.title} className={`${cardClass} px-5 py-6 md:px-7`}>
              <h4 className="font-serif text-lg font-bold leading-snug text-card-foreground">
                {index + 1}. {role.title}
              </h4>
              <div className="mt-3 space-y-3 text-base leading-relaxed text-muted-foreground">
                {role.points.map((point) => (
                  <div key={point.label + point.text} className="space-y-2">
                    <p>
                      <span className="font-bold text-card-foreground">{point.label}</span>
                      {point.text}
                    </p>
                    {point.items.length > 0 && <Bullets items={point.items} />}
                  </div>
                ))}
              </div>
            </li>
          ))}
        </ol>

        <div className="mt-8">
          <h3 className="font-serif text-xl font-bold text-card-foreground">{join.apply.title}</h3>
          <div className="mt-3 space-y-3 text-base leading-relaxed text-muted-foreground">
            {join.apply.lines.map((line) =>
              line.bullet ? (
                <p key={line.text} className="flex items-start gap-2.5">
                  {line.text.startsWith('Email') ? (
                    <Mail className="mt-1 size-4 shrink-0 text-ring" aria-hidden="true" />
                  ) : (
                    <MessageCircle className="mt-1 size-4 shrink-0 text-ring" aria-hidden="true" />
                  )}
                  <a
                    href={line.text.startsWith('Email') ? `mailto:${siteLinks.email}` : siteLinks.line}
                    {...(line.text.startsWith('Email') ? {} : { target: '_blank', rel: 'noopener noreferrer' })}
                    className="text-card-foreground underline decoration-ring/50 underline-offset-4 hover:decoration-ring"
                  >
                    {line.text}
                  </a>
                </p>
              ) : (
                <p key={line.text}>{line.text}</p>
              )
            )}
          </div>
        </div>
      </PageSection>
    </>
  );
}
