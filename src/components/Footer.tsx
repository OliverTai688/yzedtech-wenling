import { MessageCircle, Mail, MessageSquare, Users, ArrowUpRight } from 'lucide-react';
import Link from 'next/link';
import KeilaLogo from './brand/KeilaLogo';
import { footerContent, footerNavigation, siteLinks } from '../data';

// 頁尾（2026-10-06 精簡）：內容仍是文案集「網站下方區塊調整」的全部項目（PRD-003 §4.13），
// 只改呈現方式，對齊金、銀、暖白的設計系統：
// - 淺色底，一條細線與上方的深色行動區塊分開；不再用深色底、外框與方塊。
// - 三欄等寬：品牌、導覽（每組一行）、聯繫管道。
// - 三修（2026-12）：顯示文字以確認稿 F01 為準（加新手入門、合作夥伴；移除 IG 與免責聲明小字）。
// - 全站只留一顆實心按鈕給主要行動，所以「訂購」在這裡是文字連結。

const link = 'inline-flex min-h-10 items-center gap-2 transition-colors hover:text-card-foreground';
const heading = 'text-sm font-bold tracking-[0.08em] text-accent-foreground';

export default function Footer() {
  const contacts = [
    { href: `mailto:${siteLinks.email}`, label: footerContent.contacts.email, Icon: Mail, external: false },
    { href: siteLinks.line, label: footerContent.contacts.line, Icon: MessageCircle, external: true },
    { href: siteLinks.facebook, label: footerContent.contacts.facebook, Icon: MessageSquare, external: true },
  ];

  return (
    <footer className="border-t border-border bg-popover text-base text-muted-foreground">
      <div className="mx-auto max-w-[1180px] px-6 py-12 lg:px-10 lg:py-14">
        <div className="grid grid-cols-1 gap-10 lg:grid-cols-3 lg:gap-12">

          {/* 品牌 */}
          <div>
            <Link href="/" className="inline-flex min-h-10 items-center gap-2.5">
              <KeilaLogo className="h-12 w-auto" />
              <span className="font-serif text-lg font-bold tracking-wide text-card-foreground">豐盛之翼學苑</span>
            </Link>
            <p className="mt-3 max-w-sm text-sm leading-relaxed">{footerContent.tagline}</p>
            <p className="mt-4 flex items-center gap-2 text-sm text-accent-foreground">
              <span aria-hidden="true" className="inline-block size-1.5 rounded-full bg-ring" />
              {footerContent.status}
            </p>
          </div>

          {/* 導覽：每組一行 */}
          <nav className="space-y-5">
            {footerNavigation.map((group) => (
              <div key={group.id}>
                <h3 className={heading}>{group.label}</h3>
                <ul className="mt-1 flex flex-wrap gap-x-5">
                  {group.items!.map((item) => (
                    <li key={item.id}>
                      <Link href={item.href} className={link}>
                        {item.label}
                      </Link>
                    </li>
                  ))}
                </ul>
              </div>
            ))}
          </nav>

          {/* 聯繫 */}
          <div>
            <h3 className={heading}>{footerContent.contactHeading}</h3>
            <p className="mt-2 text-sm leading-relaxed">{footerContent.contactIntro}</p>
            <ul className="mt-2">
              {contacts.map(({ href, label, Icon, external }) => (
                <li key={href}>
                  <a href={href} {...(external ? { target: '_blank', rel: 'noopener noreferrer' } : {})} className={link}>
                    <Icon className="size-4 shrink-0 text-ring" />
                    <span>{label}</span>
                  </a>
                </li>
              ))}
              <li>
                <a href={siteLinks.lineCommunity} target="_blank" rel="noopener noreferrer" className={`${link} items-start py-2`}>
                  <Users className="mt-1 size-4 shrink-0 text-ring" />
                  <span>{footerContent.communityNote}</span>
                </a>
              </li>
            </ul>
            <a
              href={siteLinks.shop}
              target="_blank"
              rel="noopener noreferrer"
              className={`${link} mt-2 font-bold text-accent-foreground`}
              id="footer-shop-link"
            >
              <span>{footerContent.shopLabel}</span>
              <ArrowUpRight className="size-4" />
            </a>
          </div>

        </div>

        {/* 版權與法律連結 */}
        <div className="mt-10 flex flex-col gap-x-6 border-t border-border pt-6 gap-y-1 text-sm sm:flex-row sm:items-center sm:justify-between">
          <p>© 2026 豐盛之翼學苑</p>
          <ul className="flex flex-wrap gap-x-5">
            {footerContent.legalLinks.map((item) => (
              <li key={item.href}>
                <Link href={item.href} className={link}>
                  {item.label}
                </Link>
              </li>
            ))}
          </ul>
        </div>
      </div>
    </footer>
  );
}
