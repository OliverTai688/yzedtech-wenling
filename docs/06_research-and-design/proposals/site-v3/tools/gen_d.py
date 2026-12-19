# 整合版 D：「沉浸＋閱讀」。總覽頁（首頁、夥伴）走體驗式捲動；長文頁（服務、課程）走 Medium 式閱讀欄。
# 規則：不做卡片包卡片（一個畫面最多一層表面）；分隔用細線與留白；卡片只留給重複項目，而且裡面不再有框。
# 文字全部從 content.py（網站現有原文）取，不新寫。
import re, pathlib
from content import *

OUT = pathlib.Path(__file__).parent / 'mocks'
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;500;700&family=Noto+Serif+TC:wght@400;600;700;900&display=swap" rel="stylesheet">'
GSAP = '<script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/gsap.min.js"></script><script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/ScrollTrigger.min.js"></script>'
EMB, OPEN = 'assets/emblem-mark.svg', 'assets/emblem-open.svg'
NAV = ['關於豐盛之翼學苑', '療癒與培訓', '見證與實用內容']

CSS = '''
:root { --paper: #FBF4E6; --ink: #2A2017; --ink-2: #5C4A36; --ink-3: #8C785F; --rule: #E6D3A8; --gold: #B5762A; --gold-d: #8A5415; --gold-l: #F0C875;
  --night: #1C120A; --night-2: #2B1C0F; --col: 680px; }
body.dir-d { background: var(--paper); color: var(--ink); }
.dir-d .site-head { background: rgba(251,244,230,.9); border-bottom: 1px solid var(--rule); }
.progress { position: fixed; top: 68px; left: 0; height: 2px; width: 100%; background: var(--gold); transform-origin: 0 50%; transform: scaleX(.18); z-index: 60; }
.d-btn { display: inline-flex; align-items: center; gap: 8px; min-height: 48px; padding: 0 26px; border-radius: 999px; font: 600 15px var(--sans); }
.d-link { color: var(--gold-d); border-bottom: 1px solid var(--gold-l); padding-bottom: 1px; font: 600 15px var(--sans); }

/* ── 閱讀頁（Medium 式） ── */
.r-hero { width: min(var(--col), calc(100% - 40px)); margin: 0 auto; padding: 72px 0 40px; }
.r-eyebrow { font: 600 13px var(--sans); letter-spacing: .2em; color: var(--gold-d); }
.r-hero h1 { font: 900 46px/1.3 var(--serif); margin: 18px 0 10px; letter-spacing: .01em; }
.r-hero .sub { font: 600 22px/1.6 var(--serif); color: var(--ink-2); }
.r-hero .lead { font: 400 21px/2 var(--serif); color: var(--ink); margin: 26px 0 0; }
.r-facts { display: grid; grid-template-columns: repeat(4, 1fr); border-top: 1px solid var(--rule); margin-top: 32px; }
.r-facts div { padding: 14px 16px 0 0; } .r-facts dt { font: 600 12px var(--sans); letter-spacing: .14em; color: var(--ink-3); } .r-facts dd { font: 500 15px/1.7 var(--sans); margin-top: 4px; }
.r-actions { display: flex; gap: 12px; align-items: center; margin-top: 30px; }
.r-feature { width: min(1200px, calc(100% - 40px)); margin: 24px auto 0; }
.r-feature .ph { min-height: 460px; border-radius: 4px; }
.r-layout { display: grid; grid-template-columns: 1fr var(--col) 1fr; gap: 56px; width: min(1320px, calc(100% - 40px)); margin: 72px auto 0; }
.r-toc { justify-self: end; width: 210px; position: sticky; top: 110px; align-self: start; font: 14px/1.6 var(--sans); }
.r-toc ol { list-style: none; } .r-toc li { padding: 6px 0 6px 14px; color: var(--ink-3); border-left: 1px solid var(--rule); }
.r-toc li.on { color: var(--ink); border-left: 2px solid var(--gold); font-weight: 600; }
.r-rail { width: 220px; position: sticky; top: 110px; align-self: start; font-family: var(--sans); }
.r-rail .k { font: 600 12px var(--sans); letter-spacing: .14em; color: var(--ink-3); }
.r-rail .v { font: 700 24px/1.3 var(--serif); margin: 6px 0 16px; }
.r-rail .d-btn { width: 100%; justify-content: center; margin-bottom: 12px; }
.r-col { min-width: 0; }
.r-sec { padding-bottom: 56px; margin-bottom: 56px; border-bottom: 1px solid var(--rule); }
.r-sec:last-child { border-bottom: 0; }
.r-no { font: 600 13px var(--sans); color: var(--gold); letter-spacing: .2em; }
.r-sec h2 { font: 900 32px/1.4 var(--serif); margin: 8px 0 24px; }
.r-sec h3 { font: 700 15px var(--sans); letter-spacing: .12em; color: var(--gold-d); margin: 34px 0 10px; }
.r-sec p { font: 400 19px/2 var(--serif); margin: 0 0 20px; }
.r-sec p.big { font-size: 23px; line-height: 1.85; font-weight: 600; }
.r-ul { list-style: none; margin: 8px 0 24px; } .r-ul li { font: 400 18px/1.9 var(--serif); padding: 12px 0 12px 22px; border-top: 1px solid var(--rule); position: relative; }
.r-ul li::before { content: ""; position: absolute; left: 2px; top: 25px; width: 7px; height: 7px; border-radius: 50%; background: var(--gold-l); }
.r-ul li b { font-weight: 700; }
.r-steps { list-style: none; margin: 10px 0 20px; } .r-steps li { position: relative; padding: 0 0 26px; }
.r-steps li .n { position: absolute; left: -84px; top: -6px; width: 64px; text-align: right; font: 900 40px/1 var(--serif); color: var(--gold-l); }
.r-steps li b { display: block; font: 700 20px/1.6 var(--serif); } .r-steps li span { font: 400 18px/1.9 var(--serif); color: var(--ink-2); }
.r-plans { display: grid; grid-template-columns: repeat(3, 1fr); margin: 10px -90px 24px; border-top: 1px solid var(--ink); }
.r-plan { padding: 22px 22px 0; border-left: 1px solid var(--rule); } .r-plan:first-child { border-left: 0; padding-left: 0; }
.r-plan.hot { border-top: 3px solid var(--gold); margin-top: -2px; }
.r-plan .k { font: 600 12px var(--sans); letter-spacing: .14em; color: var(--ink-3); } .r-plan h4 { font: 700 21px/1.4 var(--serif); margin: 6px 0 14px; }
.r-plan .m { font: 900 56px/1 var(--serif); color: var(--gold); } .r-plan .m small { font: 500 15px var(--sans); color: var(--ink-3); margin-left: 4px; }
.r-plan .p { font: 700 20px var(--serif); margin: 10px 0 10px; } .r-plan .t { font: 400 15px/1.85 var(--sans); color: var(--ink-2); }
.r-table { width: calc(100% + 180px); margin: 10px -90px 24px; border-collapse: collapse; font: 15px/1.8 var(--sans); }
.r-table th { text-align: left; font: 600 12px var(--sans); letter-spacing: .14em; color: var(--ink-3); padding: 10px 14px 10px 0; border-bottom: 1px solid var(--ink); }
.r-table td { padding: 16px 14px 16px 0; border-bottom: 1px solid var(--rule); vertical-align: top; } .r-table td:first-child { font: 700 17px var(--serif); }
.r-quote { margin: 30px -90px 40px; padding-left: 90px; position: relative; }
.r-quote .cat { font: 600 12px var(--sans); letter-spacing: .14em; color: var(--gold-d); }
.r-quote .hd { font: 700 17px var(--sans); margin: 6px 0 12px; }
.r-quote blockquote { font: 600 25px/1.8 var(--serif); border-left: 2px solid var(--gold); padding-left: 26px; margin-left: -28px; }
.r-quote .sig { font: 14px var(--sans); color: var(--ink-3); margin-top: 10px; }
.r-qa details { border-top: 1px solid var(--rule); } .r-qa details:last-child { border-bottom: 1px solid var(--rule); }
.r-qa summary { list-style: none; cursor: pointer; padding: 18px 40px 18px 0; font: 700 18px/1.6 var(--serif); position: relative; }
.r-qa summary::after { content: "+"; position: absolute; right: 4px; top: 14px; font: 400 26px var(--sans); color: var(--gold); }
.r-qa details[open] summary::after { content: "−"; } .r-qa details p { font-size: 17px; color: var(--ink-2); }
.r-links { list-style: none; } .r-links li { border-top: 1px solid var(--rule); } .r-links a { display: flex; justify-content: space-between; gap: 20px; padding: 14px 0; font: 500 16px/1.6 var(--sans); }
.r-links a::after { content: "↗"; color: var(--gold); }
.r-end { background: var(--night); color: #F5E4C8; text-align: center; padding: 110px 20px; margin-top: 40px; }
.r-end h2 { font: 900 40px/1.4 var(--serif); color: #FBE7BE; margin: 18px 0 28px; }
.m-bar { display: none; }

/* ── 體驗頁（首頁、夥伴） ── */
.x-hero { min-height: calc(100vh - 68px); display: grid; grid-template-columns: 1.1fr .9fr; align-items: center; width: min(1240px, calc(100% - 48px)); margin: 0 auto; }
.x-hero h1 { font: 900 72px/1.22 var(--serif); letter-spacing: .01em; }
.x-hero h1 em { font-style: normal; color: var(--gold); }
.x-hero p { font: 400 21px/1.9 var(--serif); color: var(--ink-2); margin: 26px 0 34px; max-width: 26em; }
.x-hero .emb { width: 100%; max-width: 520px; justify-self: center; filter: drop-shadow(0 30px 60px rgba(181,118,42,.35)); }
.x-trust { display: flex; gap: 0; margin-top: 46px; border-top: 1px solid var(--rule); max-width: 640px; }
.x-trust span { flex: 1; padding: 14px 18px 0 0; font: 500 14px/1.6 var(--sans); color: var(--ink-2); }
.x-cue { width: 26px; height: 42px; border: 1.5px solid var(--ink-3); border-radius: 14px; margin-top: 40px; position: relative; } .x-cue::after { content: ""; position: absolute; left: 11px; top: 8px; width: 3px; height: 8px; border-radius: 2px; background: var(--gold); }
.x-stage { background: radial-gradient(70% 60% at 70% 40%, rgba(240,200,117,.18), transparent 60%), var(--night); color: #F5E4C8; min-height: 100vh; display: grid; align-items: center; position: relative; overflow: hidden; }
.x-stage .in { width: min(1240px, calc(100% - 48px)); margin: 0 auto; display: grid; grid-template-columns: 1fr 1fr; gap: 60px; align-items: center; }
.x-kick { font: 600 13px var(--sans); letter-spacing: .2em; color: var(--gold-l); }
.x-stage h2 { font: 900 30px/1.5 var(--serif); color: #FBE7BE; margin: 14px 0 44px; max-width: 18em; }
.x-need { display: none; } .x-need.on { display: block; }
.x-need .num { font: 900 120px/1 var(--serif); color: transparent; -webkit-text-stroke: 1.5px var(--gold-l); }
.x-need h3 { font: 900 44px/1.35 var(--serif); color: #FFF1CF; margin: 18px 0 18px; }
.x-need p { font: 400 20px/1.9 var(--serif); color: #E7D3AE; max-width: 24em; }
.x-need .d-link { color: var(--gold-l); border-color: rgba(240,200,117,.5); display: inline-block; margin-top: 26px; }
.x-compass { position: relative; width: 520px; height: 520px; justify-self: center; }
.x-compass i { position: absolute; border-radius: 50%; border: 1px solid rgba(240,200,117,.3); } .x-compass i:nth-child(1) { inset: 0; } .x-compass i:nth-child(2) { inset: 70px; } .x-compass i:nth-child(3) { inset: 150px; border-style: dashed; }
.x-compass img { position: absolute; inset: 180px; width: 160px; }
.x-needle { position: absolute; left: 50%; top: 50%; width: 3px; height: 230px; background: linear-gradient(#FFE7B0, transparent); transform-origin: 50% 0; border-radius: 3px; }
.x-ticks { position: absolute; right: 40px; top: 50%; transform: translateY(-50%); list-style: none; font: 500 13px var(--sans); color: rgba(245,228,200,.5); text-align: right; }
.x-ticks li { padding: 10px 0; } .x-ticks li.on { color: #FFE7B0; } .x-ticks li.on::after { content: ""; display: inline-block; width: 22px; height: 1px; background: var(--gold-l); margin-left: 10px; vertical-align: middle; }
.x-sec { width: min(1240px, calc(100% - 48px)); margin: 0 auto; padding: 120px 0 40px; }
.x-sec .hd { display: grid; grid-template-columns: 1fr 1fr; gap: 60px; align-items: end; margin-bottom: 40px; }
.x-sec h2 { font: 900 40px/1.35 var(--serif); } .x-sec .hd p { font: 400 18px/1.9 var(--serif); color: var(--ink-2); }
.x-index { list-style: none; border-top: 1px solid var(--ink); position: relative; }
.x-index li { display: grid; grid-template-columns: 70px 1.1fr 1fr 40px; gap: 24px; align-items: baseline; padding: 26px 0; border-bottom: 1px solid var(--rule); }
.x-index .n { font: 600 14px var(--sans); color: var(--ink-3); } .x-index b { font: 700 26px/1.4 var(--serif); } .x-index span { font: 400 16px/1.8 var(--sans); color: var(--ink-2); } .x-index i { font-style: normal; color: var(--gold); font-size: 22px; text-align: right; }
.x-index li.hov b { color: var(--gold-d); }
.x-peek { position: absolute; width: 230px; height: 170px; min-height: 0 !important; border-radius: 4px; pointer-events: none; left: 33%; top: 70px; box-shadow: 0 30px 60px -20px rgba(42,32,23,.45); }
.x-peek figcaption { font-size: 10px !important; }
.x-voice { width: min(1000px, calc(100% - 48px)); margin: 0 auto; padding: 130px 0; text-align: center; }
.x-voice .cat { font: 600 13px var(--sans); letter-spacing: .2em; color: var(--gold-d); }
.x-voice blockquote { font: 700 36px/1.7 var(--serif); margin: 22px 0 18px; }
.x-voice .src { font: 15px var(--sans); color: var(--ink-3); } .x-voice .pg { margin-top: 30px; font: 600 13px var(--sans); color: var(--ink-3); letter-spacing: .3em; } .x-voice .pg b { color: var(--gold-d); }
.x-founder { border-top: 1px solid var(--rule); border-bottom: 1px solid var(--rule); }
.x-founder .in { width: min(1240px, calc(100% - 48px)); margin: 0 auto; display: grid; grid-template-columns: 440px 1fr; gap: 80px; align-items: center; padding: 90px 0; }
.x-founder .ph { min-height: 540px; border-radius: 4px; }
.x-founder h2 { font: 900 40px/1.4 var(--serif); margin: 14px 0 22px; } .x-founder p { font: 600 22px/1.9 var(--serif); color: var(--ink-2); margin-bottom: 26px; }
/* 夥伴 */
.p-intro { width: min(var(--col), calc(100% - 40px)); margin: 0 auto; padding: 90px 0 50px; }
.p-intro h1 { font: 900 52px/1.3 var(--serif); margin: 16px 0 22px; } .p-intro p { font: 400 20px/2 var(--serif); color: var(--ink-2); }
.p-row { width: min(1160px, calc(100% - 48px)); margin: 0 auto; display: grid; grid-template-columns: 440px 1fr; gap: 80px; padding: 70px 0; border-top: 1px solid var(--rule); align-items: start; }
.p-row.flip { grid-template-columns: 1fr 440px; } .p-row.flip .ph { order: 2; }
.p-row .ph { min-height: 540px; border-radius: 4px; position: sticky; top: 100px; }
.p-row .role { font: 600 13px var(--sans); letter-spacing: .14em; color: var(--gold-d); } .p-row h2 { font: 900 42px/1.3 var(--serif); margin: 8px 0 18px; }
.p-row blockquote { font: 600 24px/1.8 var(--serif); margin-bottom: 28px; }
.p-row h3 { font: 700 14px var(--sans); letter-spacing: .12em; color: var(--gold-d); margin: 22px 0 8px; } .p-row p, .p-row li { font: 400 17px/1.95 var(--serif); color: var(--ink-2); }
.p-row ul { list-style: none; } .p-row li { padding: 8px 0; border-top: 1px solid var(--rule); }
.p-row details { border-top: 1px solid var(--rule); } .p-row summary { list-style: none; padding: 16px 0; font: 700 16px var(--sans); color: var(--gold-d); cursor: pointer; display: flex; justify-content: space-between; } .p-row summary::after { content: "+"; }

/* 總覽頁（服務、課程）：閱讀欄開頭＋索引清單，不用卡片 */
.o-intro { width: min(var(--col), calc(100% - 40px)); margin: 0 auto; padding: 84px 0 30px; }
.o-intro h1 { font: 900 52px/1.3 var(--serif); margin: 14px 0 18px; } .o-intro p { font: 400 20px/2 var(--serif); color: var(--ink-2); }
.o-jump { display: flex; gap: 26px; margin-top: 30px; font: 600 15px var(--sans); border-top: 1px solid var(--rule); padding-top: 16px; }
.o-jump a { color: var(--ink-2); } .o-jump a b { color: var(--gold); font-weight: 600; margin-right: 6px; }
.o-group { width: min(1160px, calc(100% - 48px)); margin: 0 auto; padding: 56px 0 10px; display: grid; grid-template-columns: 240px 1fr; gap: 40px; }
.o-group > h2 { font: 900 26px/1.4 var(--serif); position: sticky; top: 100px; align-self: start; } .o-group > h2 small { display: block; font: 600 13px var(--sans); color: var(--gold); letter-spacing: .2em; margin-bottom: 8px; }
.o-group .x-index li { grid-template-columns: 50px 1fr 1.1fr 180px; } .o-group .x-index b small { display: block; font: 500 15px/1.6 var(--sans); color: var(--ink-3); margin-top: 4px; }
.o-act { display: flex; flex-direction: column; gap: 6px; align-items: flex-end; font: 600 14px var(--sans); } .o-act a { color: var(--gold-d); }
.o-ladder { list-style: none; display: grid; grid-template-columns: repeat(3, 1fr); position: relative; margin-top: 8px; }
.o-ladder::before { content: ""; position: absolute; left: 14px; right: 14px; top: 14px; height: 2px; background: linear-gradient(90deg, var(--gold), var(--gold-l)); transform: scaleX(var(--p, 1)); transform-origin: left; }
.o-ladder li { position: relative; padding: 50px 28px 0 0; }
.o-ladder li i { position: absolute; top: 0; left: 0; width: 30px; height: 30px; border-radius: 50%; background: var(--paper); border: 2px solid var(--gold); font: 700 14px/26px var(--serif); text-align: center; font-style: normal; color: var(--gold-d); }
.o-ladder .lv { font: 600 13px var(--sans); color: var(--gold-d); letter-spacing: .1em; } .o-ladder b { display: block; font: 700 22px/1.45 var(--serif); margin: 6px 0 10px; }
.o-ladder p { font: 400 16px/1.85 var(--sans); color: var(--ink-2); margin-bottom: 14px; } .o-ladder .o-act { align-items: flex-start; flex-direction: row; gap: 18px; }
.o-cred { margin-top: 26px; font: 500 14px var(--sans); color: var(--ink-3); } .o-cred::before { content: "◆"; color: var(--gold); margin-right: 8px; }
.o-soon { font: 600 12px var(--sans); color: var(--gold-d); border-bottom: 1px solid var(--gold-l); margin-right: 10px; }
@media (max-width: 767px) {
  .o-intro { padding: 44px 0 20px; } .o-intro h1 { font-size: 34px; } .o-intro p { font-size: 17px; } .o-jump { flex-wrap: wrap; gap: 14px; }
  .o-group { grid-template-columns: 1fr; gap: 14px; padding-top: 40px; } .o-group > h2 { position: static; font-size: 22px; }
  .o-group .x-index li { grid-template-columns: 30px 1fr; } .o-group .x-index span, .o-group .x-index .o-act { grid-column: 2; } .o-act { align-items: flex-start; flex-direction: row; gap: 16px; }
  .o-ladder { grid-template-columns: 1fr; } .o-ladder::before { left: 14px; right: auto; top: 14px; bottom: 14px; width: 2px; height: auto; } .o-ladder li { padding: 0 0 30px 50px; }
}

.pin { background: #2F5D8A; }
html.static .x-hero { min-height: 832px; } html.static .x-stage { min-height: 900px; }
@media (max-width: 767px) { html.static .x-hero, html.static .x-stage { min-height: 0; } }
@media (max-width: 767px) {
  .r-hero { padding: 36px 0 20px; } .r-hero h1 { font-size: 32px; } .r-hero .sub { font-size: 18px; } .r-hero .lead { font-size: 19px; }
  .r-facts { grid-template-columns: 1fr; } .r-facts div { padding: 12px 0; border-bottom: 1px solid var(--rule); }
  .r-actions .d-btn { flex: 1; justify-content: center; } .r-feature .ph { min-height: 240px; }
  .r-layout { grid-template-columns: 1fr; gap: 0; margin-top: 44px; } .r-toc, .r-rail { display: none; }
  .r-sec h2 { font-size: 26px; } .r-sec p { font-size: 17px; line-height: 1.95; } .r-sec p.big { font-size: 20px; }
  .r-steps li { padding-left: 48px; } .r-steps li .n { left: 0; width: 36px; text-align: left; font-size: 30px; }
  .r-plans { grid-template-columns: 1fr; margin: 10px 0 24px; } .r-plan, .r-plan:first-child { border-left: 0; padding: 20px 0; border-bottom: 1px solid var(--rule); } .r-plan.hot { border-top: 3px solid var(--gold); }
  .r-table { width: 100%; margin: 10px 0 24px; font-size: 13px; } .r-quote { margin: 26px 0 34px; padding-left: 0; } .r-quote blockquote { font-size: 20px; margin-left: 0; padding-left: 16px; }
  .r-end h2 { font-size: 28px; } .r-end { padding: 70px 20px 120px; }
  .m-bar { display: flex; position: fixed; left: 0; right: 0; bottom: 0; z-index: 70; background: rgba(251,244,230,.96); border-top: 1px solid var(--rule); padding: 10px 16px; gap: 12px; align-items: center; justify-content: space-between; }
  .m-bar .v { font: 700 15px var(--serif); } .m-bar .d-btn { min-height: 44px; padding: 0 20px; }
  .x-hero { grid-template-columns: 1fr; min-height: 0; padding: 30px 0 60px; } .x-hero .emb { order: -1; max-width: 240px; } .x-hero h1 { font-size: 38px; } .x-hero p { font-size: 18px; }
  .x-trust { flex-direction: column; } .x-trust span { padding: 10px 0; border-bottom: 1px solid var(--rule); }
  .x-stage { min-height: 0; padding: 70px 0; } .x-stage .in { grid-template-columns: 1fr; gap: 0; } .x-compass, .x-ticks { display: none; } .x-stage h2 { font-size: 22px; margin-bottom: 20px; }
  .x-need { display: block; padding: 30px 0; border-top: 1px solid rgba(240,200,117,.25); } .x-need .num { font-size: 64px; } .x-need h3 { font-size: 28px; } .x-need p { font-size: 17px; }
  .x-sec { padding: 70px 0 20px; } .x-sec .hd { grid-template-columns: 1fr; gap: 14px; } .x-sec h2 { font-size: 28px; }
  .x-index li { grid-template-columns: 34px 1fr 20px; gap: 12px; } .x-index span { grid-column: 2; } .x-index i { grid-column: 3; grid-row: 1; } .x-index b { font-size: 20px; } .x-peek { display: none; }
  .x-voice { padding: 80px 0; } .x-voice blockquote { font-size: 24px; }
  .x-founder .in { grid-template-columns: 1fr; gap: 30px; padding: 60px 0; } .x-founder .ph { min-height: 320px; } .x-founder h2 { font-size: 28px; } .x-founder p { font-size: 19px; }
  .p-intro { padding: 50px 0 30px; } .p-intro h1 { font-size: 34px; } .p-intro p { font-size: 17px; }
  .p-row, .p-row.flip { grid-template-columns: 1fr; gap: 24px; padding: 44px 0; } .p-row.flip .ph { order: 0; } .p-row .ph { position: static; min-height: 360px; } .p-row h2 { font-size: 30px; } .p-row blockquote { font-size: 20px; }
}
'''


def ph(code, note, cls='', img=EMB):
    return f'<figure class="ph {cls}"><img src="{img}" alt=""><figcaption>{code}｜{note}</figcaption></figure>'


def pin(n, top, left):
    return f'<span class="pin" style="top:{top};left:{left}">{n}</span>'


def head():
    nav = ''.join(f'<a>{esc(x)}</a>' for x in NAV)
    return f'<header class="site-head"><div class="wrap"><a class="brand"><img src="{EMB}" alt="">豐盛之翼學苑</a><nav class="nav">{nav}</nav><div class="head-cta"><a class="btn btn-silver">私訊諮詢</a><a class="btn btn-gold">商城</a></div></div></header>'


FOOT = '<footer class="site-foot"><div class="wrap"><span>© 2026 豐盛之翼學苑</span><span>隱私權政策｜服務條款｜免責聲明</span></div></footer>'


def page(name, body, js=''):
    html = f'''<!doctype html><html lang="zh-Hant-TW"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>D · {name}</title>{FONTS}<link rel="stylesheet" href="_base.css"><link rel="stylesheet" href="d.css"></head>
<body class="dir-d">{body}{FOOT}{GSAP}
<script>
const Q = new URLSearchParams(location.search);
const STATIC = Q.has('static') || matchMedia('(prefers-reduced-motion: reduce)').matches || /Line\\//.test(navigator.userAgent);
const STEP = +(Q.get('step') || 0);
if (STATIC) document.documentElement.classList.add('static');
{js}
</script></body></html>'''
    (OUT / f'd-{name}.html').write_text(html)


# ───────── 長文渲染：把原文 blocks 排成閱讀欄 ─────────
STEP_RE = re.compile(r'^(步驟|單元)\s*\d+')


def kv(s):
    k, sep, v = s.partition('：')
    return (k, v) if sep and len(k) <= 14 else (None, s)


def render_blocks(oid, s):
    title = s['title']
    out, bl, i = [], [b for b in s['blocks'] if b.get('text', '1') != '' or b['type'] != 'p'], 0
    if '見證' in title:
        for x in proofs(oid):
            out.append(f'<figure class="r-quote"><div class="cat">{esc(x["cat"])}</div><div class="hd">{esc(x["head"])}</div><blockquote>{esc(x["quote"])}</blockquote><figcaption class="sig">{esc(x["sig"])}</figcaption></figure>')
        return ''.join(out)
    firstp = True
    while i < len(bl):
        b = bl[i]
        t = b['type']
        if t == 'p' and STEP_RE.match(b['text']):
            items = []
            while i < len(bl) and bl[i]['type'] == 'p' and STEP_RE.match(bl[i]['text']):
                head_, desc = bl[i]['text'], ''
                if i + 1 < len(bl) and bl[i + 1]['type'] == 'p' and not STEP_RE.match(bl[i + 1]['text']) and len(head_) < 30:
                    desc = bl[i + 1]['text']; i += 1
                elif '：' in head_:
                    k, _, v = head_.partition('：'); tt, _, dd = v.partition(' ')
                    head_, desc = f'{k}：{tt}', dd
                items.append((head_, desc)); i += 1
            out.append('<ol class="r-steps">' + ''.join(f'<li><span class="n">{n + 1:02d}</span><b>{esc(h)}</b><span>{esc(d)}</span></li>' for n, (h, d) in enumerate(items)) + '</ol>')
            continue
        if t == 'p':
            out.append(f'<p class="{"big" if firstp else ""}">{esc(b["text"])}</p>'); firstp = False
        elif t == 'h':
            out.append(f'<h3>{esc(b["text"])}</h3>')
        elif t == 'list':
            lis = []
            for it in b['items']:
                k, v = kv(it)
                lis.append(f'<li><b>{esc(k)}</b>：{esc(v)}</li>' if k else f'<li>{esc(v)}</li>')
            out.append('<ul class="r-ul">' + ''.join(lis) + '</ul>')
        elif t == 'table':
            hdr, rows = b['header'], b['rows']
            if '方案' in title and len(rows) == 3:
                cells = ''
                for n, r in enumerate(rows):
                    k, _, nm = r[0].partition('：')
                    mm = r[1].split()
                    cells += f'<div class="r-plan{" hot" if n == 1 else ""}"><div class="k">{esc(k)}</div><h4>{esc(nm)}</h4><div class="m">{esc(mm[0])}<small>{esc(mm[1] if len(mm) > 1 else "")}</small></div><div class="p">{esc(r[2])}</div><div class="t">{esc(r[3])}</div></div>'
                out.append(f'<div class="r-plans rel">{cells}</div>')
            else:
                out.append('<table class="r-table"><tr>' + ''.join(f'<th>{esc(h)}</th>' for h in hdr) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{esc(c)}</td>' for c in r) + '</tr>' for r in rows) + '</table>')
        elif t == 'qa':
            out.append('<div class="r-qa">' + ''.join(f'<details{" open" if n == 0 else ""}><summary>{esc(q["q"])}</summary>' + ''.join(f'<p>{esc(a)}</p>' for a in q['a']) + '</details>' for n, q in enumerate(b['items'])) + '</div>')
        elif t == 'link':
            links = []
            while i < len(bl) and bl[i]['type'] == 'link':
                links.append(bl[i]); i += 1
            out.append('<ul class="r-links">' + ''.join(f'<li><a>{esc(l["text"])}</a></li>' for l in links) + '</ul>')
            continue
        i += 1
    return ''.join(out)


def reading(oid, back, cta, feat_code, feat_note, active):
    o = OFF[oid]
    t1, _, t2 = o['title'].partition('｜')
    lead_q, lead_p, facts = o['lead'][0]['text'], o['lead'][1]['text'], o['lead'][2]['items']
    secs = o['sections']
    body_secs = [s for s in secs if not s['title'].startswith('立即')]
    end = next((s for s in secs if s['title'].startswith('立即')), None)
    plans = None
    for s in secs:
        for b in s['blocks']:
            if b['type'] == 'table' and '費用' in ''.join(b['header']):
                plans = b
    prices = [r[2] if len(r) > 2 and 'NT$' in r[2] else r[1] for r in plans['rows']] if plans else []
    rng = f'{prices[0]} – {prices[-1]}' if len(prices) > 1 else (prices[0] if prices else '')
    fct = ''.join(f'<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>' for k, v in (kv(f) for f in facts[:3]))
    if rng:
        fct += f'<div><dt>{esc(labels["groups"]["plans"])}</dt><dd style="font:700 17px var(--serif);color:var(--gold-d)">{esc(rng)}</dd></div>'
    toc = ''.join(f'<li class="{"on" if n == active else ""}">{esc(s["title"])}</li>' for n, s in enumerate(body_secs))
    notes_kw = ('注意事項', '免責')
    sec_html = ''
    for n, s in enumerate(body_secs):
        inner = render_blocks(oid, s)
        if any(k in s['title'] for k in notes_kw):
            inner = f'<div class="r-qa"><details><summary>{esc(s["title"])}</summary>{inner}</details></div>'
            sec_html += f'<section class="r-sec">{inner}</section>'
            continue
        p = {0: pin(4, '0', '-50px'), 2: pin(5, '40px', '-130px'), 3: pin(6, '0', '-50px'), 4: pin(7, '0', '-50px')}.get(n, '') if oid == P1 else ({3: pin(4, '0', '-50px'), 2: pin(5, '0', '-50px')}.get(n, ''))
        sec_html += f'<section class="r-sec rel">{p}<div class="r-no">{n + 1:02d}</div><h2>{esc(s["title"])}</h2>{inner}</section>'
    end_html = ''
    if end:
        end_html = f'<section class="r-end"><img src="{EMB}" alt="" style="width:60px;margin:0 auto"><h2>{esc(end["title"])}</h2><a class="d-btn btn-gold">{esc(cta)} ↗</a></section>'
    body = f'''{head()}<div class="progress"></div>
<main>
<header class="r-hero rel">{pin(1, '70px', '-60px')}<div class="r-eyebrow">{esc(back)}</div><h1>{esc(t1.strip())}</h1><div class="sub">{esc(t2.strip())}</div>
<p class="lead">{esc(lead_q)}</p><p class="lead" style="font-size:18px;color:var(--ink-2);margin-top:12px">{esc(lead_p)}</p>
<dl class="r-facts">{fct}</dl><div class="r-actions"><a class="d-btn btn-gold">{esc(cta)} ↗</a><a class="d-link">{esc(labels['lineLabel'])}</a></div></header>
<div class="r-feature">{ph(feat_code, feat_note)}</div>
<div class="r-layout">
<aside class="r-toc rel">{pin(2, '-14px', '-34px')}<ol>{toc}</ol></aside>
<article class="r-col">{sec_html}</article>
<aside class="r-rail rel">{pin(3, '-14px', '-34px')}<div class="k">{esc(labels['groups']['plans'])}</div><div class="v">{esc(rng)}</div><a class="d-btn btn-gold">{esc(cta)} ↗</a><a class="d-link">{esc(labels['lineLabel'])}</a></aside>
</div>{end_html}</main>
<div class="m-bar"><span class="v">{esc(rng)}</span><a class="d-btn btn-gold">{esc(cta)} ↗</a></div>'''
    return body


READ_JS = '''
if (!STATIC && window.gsap) {
  gsap.registerPlugin(ScrollTrigger);
  // 閱讀進度條：唯一常駐的動態
  gsap.fromTo('.progress', { scaleX: 0 }, { scaleX: 1, ease: 'none', scrollTrigger: { trigger: 'main', start: 'top top', end: 'bottom bottom', scrub: true } });
  // 目錄跟隨
  const lis = gsap.utils.toArray('.r-toc li');
  gsap.utils.toArray('.r-col > .r-sec').forEach((s, i) => ScrollTrigger.create({ trigger: s, start: 'top 45%', end: 'bottom 45%', onToggle: st => st.isActive && lis.forEach((l, j) => l.classList.toggle('on', j === i)) }));
  // 只有三種東西進場：方案欄、步驟大數字、見證引言；內文不做動畫，讀字的地方不打擾
  gsap.from('.r-plan', { y: 24, opacity: 0, stagger: .07, duration: .5, ease: 'power2.out', scrollTrigger: { trigger: '.r-plans', start: 'top 80%' } });
  gsap.utils.toArray('.r-steps .n').forEach(n => gsap.from(n, { opacity: 0, x: -12, duration: .5, scrollTrigger: { trigger: n, start: 'top 85%' } }));
  gsap.utils.toArray('.r-quote blockquote').forEach(q => gsap.from(q, { opacity: 0, y: 16, duration: .6, scrollTrigger: { trigger: q, start: 'top 85%' } }));
} else { document.querySelector('.progress').style.transform = 'scaleX(.18)'; }
'''


def d_service():
    page('service', reading(P1, labels['serviceBack'], '立即預約', 'D-S01', '服務主視覺：渡口晨光，寬幅 21:9', 2), READ_JS)


def d_course():
    page('course', reading(TB, labels['courseBack'], labels['courseCta'], 'D-T01', '課程主視覺：晨光書桌與小羅盤，寬幅 21:9', 3), READ_JS)


def d_home():
    hl = hero['headlineLines']
    trust = ''.join(f'<span>{esc(t)}</span>' for t in hero['trustBadges'])
    nd = ''.join(f'<div class="x-need" data-i="{n}"><div class="num">0{n + 1}</div><h3>{esc(x["title"])}</h3><p>{esc(x["painPoint"])}</p><a class="d-link">{esc(x["ctas"][0]["label"])} →</a></div>' for n, x in enumerate(needs))
    ticks = ''.join(f'<li data-i="{n}">{esc(x["shortLabel"])}</li>' for n, x in enumerate(needs))
    sv = D['homeContent']['services']
    rows = ''.join(f'<li class="{"hov" if n == 1 else ""}"><span class="n">{n + 1:02d}</span><b>{esc(svc_names[k].split("｜")[0].strip())}</b><span>{esc(blurbs[k])}</span><i>→</i></li>' for n, k in enumerate(blurbs))
    courses = [k for k in OFF if k not in blurbs]
    crow = ''.join(f'<li><span class="n">{n + 1:02d}</span><b>{esc(OFF[k]["title"].split("｜")[0].strip())}</b><span>{esc(OFF[k]["title"].split("｜")[1].strip())}</span><i>→</i></li>' for n, k in enumerate(courses))
    tm = D['homeContent']['testimonials']
    t0 = tm['items'][0]
    fd = D['homeContent']['founder']
    body = f'''{head()}
<main>
<section class="x-hero rel">{pin(1, '120px', '-30px')}<div><div class="r-eyebrow">{esc(hero['eyebrow'])}</div><h1>{esc(hl[0])}<br><em>{esc(hl[1])}</em></h1><p>{esc(first(hero['description']))}</p>
<div class="r-actions"><a class="d-btn btn-gold">{esc(hero['primaryCta']['label'])} ↓</a><a class="d-link">{esc(hero['secondaryCta']['label'])}</a></div><div class="x-trust">{trust}</div><div class="x-cue"></div></div>
<img class="emb" src="{OPEN}" alt=""></section>
<section class="x-stage rel" id="stage">{pin(2, '90px', '3%')}<div class="in"><div><div class="x-kick">{esc(D['needEntriesIntro']['heading'])}</div>{nd}</div>
<div class="x-compass"><i></i><i></i><i></i><img src="{EMB}" alt=""><div class="x-needle"></div></div></div><ul class="x-ticks">{ticks}</ul></section>
<section class="x-sec rel">{pin(3, '120px', '-30px')}<div class="hd"><h2>{esc(sv['heading'])}</h2><p>{esc(sv['description'])}</p></div>
<ul class="x-index">{rows}{ph('D-H02', '服務封面，滑過時跟著游標出現', 'x-peek')}</ul></section>
<section class="x-sec"><div class="hd"><h2>{esc(labels['courseBack'])}</h2><p></p></div><ul class="x-index">{crow}</ul></section>
<section class="x-voice rel">{pin(4, '110px', '0')}<div class="cat">{esc(tm['eyebrow'])}・{esc(t0['category'])}</div><blockquote>「{esc(t0['quote'])}」</blockquote><div class="src">{esc(t0['source'])}</div><div class="pg"><b>1</b> ／ {len(tm['items'])}</div></section>
<section class="x-founder"><div class="in">{ph('D-H03', '創辦人照片（待提供）')}<div><div class="r-eyebrow">{esc(fd['eyebrow'])}・{esc(fd['missionLabel'])}</div><h2>{esc(fd['missionTitle'])}</h2><p>{esc(fd['mission'])}</p><a class="d-link">{esc(fd['cta'])} →</a></div></div></section>
<section class="r-end"><img src="{OPEN}" alt="" style="width:180px;margin:0 auto"><h2>{esc(hl[1])}</h2><div style="display:flex;gap:14px;justify-content:center;flex-wrap:wrap"><a class="d-btn btn-gold">{esc(D['homeContent']['finalCta']['secondary'])} →</a><a class="d-btn btn-silver">{esc(D['homeContent']['finalCta']['primary'])}</a></div></section>
</main>'''
    js = '''
const needs = [...document.querySelectorAll('.x-need')], ticks = [...document.querySelectorAll('.x-ticks li')], needle = document.querySelector('.x-needle');
const show = i => { needs.forEach((n, j) => n.classList.toggle('on', j === i)); ticks.forEach((t, j) => t.classList.toggle('on', j === i)); needle.style.transform = `translateX(-50%) rotate(${180 + i * 90}deg)`; };
show(STEP);
if (!STATIC && window.gsap) {
  gsap.registerPlugin(ScrollTrigger);
  // 開場：金翼由下往上展開（一次）
  gsap.from('.x-hero .emb', { y: 60, opacity: 0, scale: .9, duration: 1.2, ease: 'power3.out' });
  gsap.from('.x-hero h1, .x-hero p, .x-hero .r-actions', { y: 24, opacity: 0, stagger: .07, duration: .6, delay: .2 });
  // 需求舞台：桌機釘住一屏，捲動讓指針轉向四個需求；手機改成直排
  gsap.matchMedia().add('(min-width: 768px)', () => {
    let cur = -1;
    ScrollTrigger.create({ trigger: '#stage', start: 'top top', end: '+=2400', pin: true, scrub: true,
      onUpdate: st => { const i = Math.min(3, Math.floor(st.progress * 4)); if (i !== cur) { cur = i; show(i); gsap.fromTo('.x-need.on > *', { y: 20, opacity: 0 }, { y: 0, opacity: 1, stagger: .06, duration: .4 }); } } });
    // 服務清單：滑過時封面跟著游標
    const peek = document.querySelector('.x-peek'), list = peek.parentElement;
    const xTo = gsap.quickTo(peek, 'x', { duration: .4 }), yTo = gsap.quickTo(peek, 'y', { duration: .4 });
    list.addEventListener('mousemove', e => { const r = list.getBoundingClientRect(); xTo(e.clientX - r.left - r.width * .6); yTo(e.clientY - r.top - 160); });
  });
  gsap.from('.x-index li', { y: 20, opacity: 0, stagger: .05, duration: .5, scrollTrigger: { trigger: '.x-index', start: 'top 80%' } });
}
'''
    page('home', body, js)


def d_partners():
    rows = ''
    for n, m in enumerate(members):
        bl = m['blocks']
        first_block = bl[0]
        rest_blocks = ''.join(f'<details><summary>{esc(b["label"])}</summary>' + (f'<p>{esc(b["text"])}</p>' if b['text'] else '') + ('<ul>' + ''.join(f'<li>{esc(x)}</li>' for x in b['items']) + '</ul>' if b['items'] else '') + '</details>' for b in bl[1:])
        p = pin(2, '60px', '-30px') if n == 0 else ''
        rows += f'<article class="p-row rel{" flip" if n % 2 else ""}">{p}{ph(f"D-P0{n + 1}", "師資照片（待提供），統一奶油底與金色細框")}<div><div class="role">{esc(m["role"])}</div><h2>{esc(m["name"])}</h2><blockquote>{esc(m["quote"])}</blockquote><h3>{esc(first_block["label"])}</h3><p>{esc(first_block["text"])}</p>{rest_blocks}</div></article>'
    body = f'''{head()}<main><header class="p-intro rel">{pin(1, '90px', '-60px')}<div class="r-eyebrow">{esc(team['tagline'])}</div><h1>{esc(team['title'])}</h1><p>{esc(team['intro'])}</p></header>{rows}</main>'''
    js = '''
if (!STATIC && window.gsap) {
  gsap.registerPlugin(ScrollTrigger);
  // 照片從遮罩中展開，文字跟著浮上；只做一次
  gsap.utils.toArray('.p-row').forEach(r => {
    gsap.from(r.querySelector('.ph'), { clipPath: 'inset(12% 12% 12% 12%)', duration: 1, ease: 'power3.out', scrollTrigger: { trigger: r, start: 'top 75%' } });
    gsap.from(r.querySelectorAll('.role, h2, blockquote'), { y: 20, opacity: 0, stagger: .07, duration: .5, scrollTrigger: { trigger: r, start: 'top 70%' } });
  });
}
'''
    page('partners', body, js)



def d_services():
    oc = D['offeringsContent']['services']
    pm = D['pageMeta']['services']
    groups = D['serviceTypes']
    jump = ''.join(f'<a><b>{n + 1:02d}</b>{esc(g["label"])}</a>' for n, g in enumerate(groups))
    sec, k = '', 0
    for n, g in enumerate(groups):
        rows = ''
        for sid in g['serviceIds']:
            k += 1
            t1, _, t2 = OFF[sid]['title'].partition('｜')
            rows += f'<li class="{"hov" if k == 2 else ""}"><span class="n">{k:02d}</span><b>{esc(t1.strip())}<small>{esc(t2.strip())}</small></b><span>{esc(blurbs[sid])}</span><div class="o-act"><a>{esc(oc["itemLabel"])} →</a></div></li>'
        peek = ph('D-H02', '服務封面，滑過時跟著游標出現', 'x-peek') if n == 0 else ''
        p = pin(3, '60px', '-30px') if n == 0 else ''
        sec += f'<section class="o-group rel">{p}<h2><small>{n + 1:02d}</small>{esc(g["label"])}</h2><ul class="x-index">{rows}{peek}</ul></section>'
    body = f'''{head()}<main><header class="o-intro rel">{pin(1, '90px', '-60px')}<div class="r-eyebrow">{esc(oc['allLabel'])}</div><h1>{esc(oc['title'])}</h1><p>{esc(pm['description'])}</p><nav class="o-jump rel">{pin(2, '6px', '-46px')}{jump}</nav></header>{sec}<div style="height:90px"></div></main>'''
    page('services', body, OVERVIEW_JS)


def d_training():
    tc = D['offeringsContent']['training']
    cb = D['courseBlurbs']
    theta = D['thetaTrainingCourses']
    reiki = D['certificationCourses']
    ws = D['workshopCourses']
    addon = D['healerCertificationAddOn']
    jump = ''.join(f'<a><b>{n + 1:02d}</b>{esc(x)}</a>' for n, x in enumerate([tc['thetaTrack'], tc['reikiTrack'], tc['workshopTrack'], tc['intuitionTrack']]))
    lad = ''.join(f'<li><i>{n + 1}</i><div class="lv">{esc(c["level"])}</div><b>{esc(c["name"])}</b><p>{esc(cb[c["id"]])}</p><div class="o-act"><a>{esc(D["offeringsContent"]["services"]["itemLabel"])} →</a><a>{esc(tc["enrollLabel"])} ↗</a></div></li>' for n, c in enumerate(theta))
    def rows(items, start=1):
        out = ''
        for n, c in enumerate(items):
            t1, _, t2 = OFF[c['id']]['title'].partition('｜')
            out += f'<li><span class="n">{start + n:02d}</span><b>{esc(t1.strip())}<small>{esc(t2.strip())}</small></b><span>{esc(cb[c["id"]])}</span><div class="o-act"><a>{esc(D["offeringsContent"]["services"]["itemLabel"])} →</a><a>{esc(tc["enrollLabel"])} ↗</a></div></li>'
        return out
    a1, _, a2 = addon['name'].partition('｜')
    soon = f'<li><span class="n">01</span><b>{esc(a1.strip())}<small>{esc(a2.strip())}</small></b><span>{esc(addon["objective"])}</span><div class="o-act"><span class="o-soon">{esc(tc["comingSoon"])}</span><a>{esc(tc["notifyLabel"])} ↗</a></div></li>'
    body = f'''{head()}<main><header class="o-intro rel">{pin(1, '90px', '-60px')}<div class="r-eyebrow">{esc(tc['title'])}</div><h1>{esc(tc['heading'])}</h1><p>{esc(tc['description'])}</p><nav class="o-jump rel">{pin(2, '6px', '-46px')}{jump}</nav></header>
<section class="o-group rel">{pin(3, '60px', '-30px')}<h2><small>01</small>{esc(tc['thetaTrack'])}</h2><div><ol class="o-ladder">{lad}</ol><div class="o-cred">{esc(tc['credential'])}</div></div></section>
<section class="o-group rel">{pin(4, '60px', '-30px')}<h2><small>02</small>{esc(tc['reikiTrack'])}</h2><ul class="x-index">{rows(reiki)}</ul></section>
<section class="o-group"><h2><small>03</small>{esc(tc['workshopTrack'])}</h2><ul class="x-index">{rows(ws)}</ul></section>
<section class="o-group rel">{pin(5, '60px', '-30px')}<h2><small>04</small>{esc(tc['intuitionTrack'])}</h2><ul class="x-index">{soon}</ul></section><div style="height:90px"></div></main>'''
    page('training', body, OVERVIEW_JS)


OVERVIEW_JS = '''
if (!STATIC && window.gsap) {
  gsap.registerPlugin(ScrollTrigger);
  gsap.utils.toArray('.x-index, .o-ladder').forEach(l => gsap.from(l.children, { y: 20, opacity: 0, stagger: .06, duration: .5, scrollTrigger: { trigger: l, start: 'top 80%' } }));
  // 希塔三階：金線由左畫到右
  const lad = document.querySelector('.o-ladder');
  if (lad) gsap.fromTo(lad, { '--p': 0 }, { '--p': 1, duration: 1, scrollTrigger: { trigger: lad, start: 'top 75%' } });
  gsap.matchMedia().add('(min-width: 768px)', () => {
    const peek = document.querySelector('.x-peek'); if (!peek) return;
    const list = peek.parentElement, xTo = gsap.quickTo(peek, 'x', { duration: .4 }), yTo = gsap.quickTo(peek, 'y', { duration: .4 });
    list.addEventListener('mousemove', e => { const r = list.getBoundingClientRect(); xTo(e.clientX - r.left - r.width * .45); yTo(e.clientY - r.top - 140); });
  });
}
'''

if __name__ == '__main__':
    (OUT / 'd.css').write_text(CSS)
    for f in (d_home, d_service, d_course, d_partners, d_services, d_training):
        f()
    print('ok')
