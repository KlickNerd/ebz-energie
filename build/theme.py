"""Design-System der EBZ-Website: globale CSS + JS.

Wird von build_all.py nach out/assets/ geschrieben. Tokens und Komponenten
folgen der Uebergabe (CLAUDE.md, Abschnitt 3), umgesetzt fuer eine eigenstaendige
statische Website (gemeinsames Stylesheet statt Inline-Bloecke).
"""

CSS = r"""
/* ==========================================================================
   EBZ Energie  Design-System
   Tokens: Petrol + Amber, Fonts Sora (Headlines) + Source Sans 3 (Copy)
   ========================================================================== */
:root{
  --petrol:#0e4d64; --petrol-2:#0a3a4d; --petrol-3:#082e3d;
  --amber:#f5a623;  --amber-2:#e0951a;
  --ink:#152730; --muted:#5c6f77; --line:#e4ebed;
  --bg:#f5f8f9; --card:#fff; --radius:18px;
  --shadow:0 18px 40px -22px rgba(14,77,100,.35);
  --shadow-sm:0 6px 18px -10px rgba(14,77,100,.4);
  --wrap:1180px;
  --font-head:"Sora",system-ui,sans-serif;
  --font-body:"Source Sans 3",system-ui,sans-serif;
}

*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{
  margin:0;font-family:var(--font-body);color:var(--ink);background:var(--bg);
  font-size:18px;line-height:1.65;-webkit-font-smoothing:antialiased;
  overflow-x:clip;
}
img{max-width:100%;height:auto;display:block}
a{color:var(--petrol);text-decoration-thickness:1.5px;text-underline-offset:2px}
h1,h2,h3,h4{font-family:var(--font-head);font-weight:800;line-height:1.15;color:var(--ink);margin:0 0 .5em}
h1{font-size:clamp(2rem,4.4vw,3.25rem)}
h2{font-size:clamp(1.6rem,3.2vw,2.35rem)}
h3{font-size:clamp(1.2rem,2vw,1.5rem)}
p{margin:0 0 1rem}
:focus-visible{outline:3px solid var(--amber);outline-offset:3px;border-radius:4px}
.wrap{max-width:var(--wrap);margin-inline:auto;padding-inline:20px}
.section{padding-block:clamp(48px,7vw,96px)}
.section--tight{padding-block:clamp(36px,5vw,64px)}
.eyebrow{font-family:var(--font-head);font-weight:700;letter-spacing:.12em;
  text-transform:uppercase;font-size:.8rem;color:var(--amber-2)}
.lead{font-size:1.15rem;color:var(--muted)}
.center{text-align:center}
.skip-link{position:absolute;left:-999px;top:0;background:var(--amber);color:#000;
  padding:10px 16px;border-radius:0 0 10px 0;z-index:200}
.skip-link:focus{left:0}

/* --- Buttons ------------------------------------------------------------- */
.btn{display:inline-flex;align-items:center;justify-content:center;text-align:center;gap:.55em;font-family:var(--font-head);
  font-weight:700;font-size:1rem;line-height:1;padding:15px 26px;border-radius:999px;
  border:2px solid transparent;cursor:pointer;text-decoration:none;transition:.18s ease;
  transition-property:transform,box-shadow,background,color,border-color}
.btn:hover{transform:translateY(-2px)}
.btn--primary{background:var(--amber);color:#1b1200;box-shadow:var(--shadow-sm)}
.btn--primary:hover{background:var(--amber-2)}
.btn--dark{background:var(--petrol);color:#fff}
.btn--dark:hover{background:var(--petrol-2)}
.btn--ghost{background:transparent;color:var(--petrol);border-color:var(--line)}
.btn--ghost:hover{border-color:var(--petrol)}
.btn--light{background:rgba(255,255,255,.12);color:#fff;border-color:rgba(255,255,255,.4)}
.btn--light:hover{background:rgba(255,255,255,.2)}
.btn--lg{padding:18px 32px;font-size:1.05rem}

/* --- Header ------------------------------------------------------------- */
.site-header{position:sticky;top:0;z-index:100;background:rgba(10,46,61,.92);
  backdrop-filter:blur(10px);border-bottom:1px solid rgba(255,255,255,.1)}
.site-header__inner{display:flex;align-items:center;gap:24px;
  min-height:72px;max-width:var(--wrap);margin-inline:auto;padding-inline:20px}
.brand{display:flex;align-items:center;text-decoration:none;flex:0 0 auto}
.brand__logo{height:38px;width:auto;display:block}
.nav{margin-left:auto;display:flex;align-items:center;gap:4px}
.nav a{font-family:var(--font-head);font-weight:600;font-size:.98rem;color:#eaf2f4;
  text-decoration:none;padding:9px 12px;border-radius:9px;white-space:nowrap}
.nav a:hover{background:rgba(255,255,255,.1);color:#fff}
.nav__has{position:relative}
.nav__menu{position:absolute;top:calc(100% + 6px);left:0;min-width:240px;
  background:var(--petrol-2);border:1px solid rgba(255,255,255,.14);border-radius:14px;
  box-shadow:var(--shadow);padding:8px;display:none;flex-direction:column;gap:2px}
.nav__has:hover .nav__menu,.nav__has:focus-within .nav__menu{display:flex}
.nav__menu a{font-weight:600;font-size:.92rem}
.header-cta{display:flex;align-items:center;gap:12px;flex:0 0 auto}
.header-phone{font-family:var(--font-head);font-weight:700;color:#fff;
  text-decoration:none;white-space:nowrap}
.header-phone span{display:block;font-family:var(--font-body);font-weight:600;
  font-size:.68rem;color:#9fbcc6}
.nav-toggle{display:none;margin-left:auto;width:46px;height:46px;border:1px solid rgba(255,255,255,.35);
  border-radius:11px;background:rgba(255,255,255,.08);cursor:pointer;align-items:center;justify-content:center}
.nav-toggle span,.nav-toggle span::before,.nav-toggle span::after{content:"";display:block;
  width:22px;height:2px;background:#fff;position:relative;transition:.2s}
.nav-toggle span::before{position:absolute;top:-7px}
.nav-toggle span::after{position:absolute;top:7px}
.nav-open .nav-toggle span{background:transparent}
.nav-open .nav-toggle span::before{transform:rotate(45deg);top:0}
.nav-open .nav-toggle span::after{transform:rotate(-45deg);top:0}

@media(max-width:1440px){
  /* Desktop-Leiste eng: Nav + Telefon + Button passen sonst nicht in 1180px */
  .nav a{padding:9px 9px;font-size:.92rem}
  .header-cta .btn{display:none}
  .header-cta .header-phone span{display:none}
}
@media(max-width:1180px){
  .nav-toggle{display:flex}
  .nav{position:fixed;inset:72px 0 auto 0;flex-direction:column;align-items:stretch;
    gap:0;background:var(--petrol);border-bottom:1px solid rgba(255,255,255,.12);padding:12px 20px 24px;
    max-height:calc(100dvh - 72px);overflow:auto;transform:translateY(-120%);
    transition:transform .25s ease;box-shadow:var(--shadow)}
  .nav-open .nav{transform:translateY(0)}
  .nav a{padding:13px 8px;border-radius:8px;border-bottom:1px solid rgba(255,255,255,.1)}
  .nav__menu{position:static;display:flex;border:0;box-shadow:none;padding:0 0 0 14px;background:transparent}
  .header-cta{margin-left:14px}
  .header-cta .header-phone span{display:none}
  .header-cta .btn{display:none}
}
@media(max-width:560px){
  .header-cta{display:none}
}

/* Ads-Landingpages: Header ohne Menue, Telefon und Formular-Button bleiben sichtbar */
.site-header--lp .header-cta{display:flex;margin-left:auto}
.site-header--lp .header-cta .btn{display:inline-flex}
.site-header--lp .header-cta .header-phone span{display:block}
@media(max-width:560px){
  .site-header--lp .header-cta .header-phone{display:none}
  .site-header--lp .brand__logo{height:30px}
  .site-header--lp .site-header__inner{gap:12px;padding-inline:16px}
  .site-header--lp .header-cta .btn{padding:10px 14px;font-size:.9rem;white-space:nowrap}
}
.site-footer--lp{padding-block:28px 96px}
.site-footer--lp .footer-bottom{margin-top:0;border-top:0;padding-top:0}

/* Cookie-Banner (Google Ads nur mit Zustimmung) */
.cookie{position:fixed;left:16px;bottom:16px;z-index:2147483600;max-width:440px;background:#fff;color:var(--ink);
  border:1px solid var(--line);border-radius:16px;box-shadow:0 24px 60px -20px rgba(8,46,61,.45);padding:18px 18px 16px}
.cookie[hidden]{display:none}
.cookie p{margin:0 0 14px;font-size:.92rem;line-height:1.5;color:var(--muted)}
.cookie p b{display:block;color:var(--ink);font-family:var(--font-head);margin-bottom:4px}
.cookie p a{color:var(--petrol)}
.cookie__btns{display:flex;gap:10px;flex-wrap:wrap}
.cookie__btns .btn{flex:1 1 140px;padding:12px 16px;font-size:.95rem}
@media(max-width:600px){.cookie{left:8px;right:8px;bottom:8px;max-width:none}}

/* --- Footer ------------------------------------------------------------- */
.site-footer{background:var(--petrol-3);color:#cfe0e6;padding-block:56px 28px;
  font-size:.95rem}
.site-footer a{color:#cfe0e6;text-decoration:none}
.site-footer a:hover{color:#fff}
.footer-grid{display:grid;gap:32px;grid-template-columns:1.3fr 1fr 1fr 1fr 1.15fr}
.footer-brand .brand{color:#fff}
.footer-brand p{color:#9fbcc6;margin-top:12px;max-width:34ch}
.footer-col h4{color:#fff;font-size:1rem;margin-bottom:14px}
.footer-col ul{list-style:none;margin:0;padding:0;display:grid;gap:9px}
.footer-bottom{margin-top:40px;padding-top:20px;border-top:1px solid rgba(255,255,255,.12);
  display:flex;flex-wrap:wrap;gap:12px 24px;justify-content:space-between;color:#9fbcc6}
.footer-bottom a{text-decoration:underline}
@media(max-width:1060px){.footer-grid{grid-template-columns:repeat(4,1fr)}.footer-brand{grid-column:1/-1}}
@media(max-width:820px){.footer-grid{grid-template-columns:1fr 1fr}}
@media(max-width:520px){.footer-grid{grid-template-columns:1fr}}

/* --- Hero --------------------------------------------------------------- */
.hero{position:relative;color:#fff;overflow:hidden;
  background:linear-gradient(135deg,var(--petrol-2),var(--petrol-3))}
.hero::before{content:"";position:absolute;inset:0;opacity:.35;
  background-image:linear-gradient(rgba(255,255,255,.06) 1px,transparent 1px),
    linear-gradient(90deg,rgba(255,255,255,.06) 1px,transparent 1px);
  background-size:44px 44px;mask-image:radial-gradient(circle at 70% 20%,#000,transparent 70%)}
.hero__inner{position:relative;display:grid;grid-template-columns:1.05fr .95fr;gap:48px;
  align-items:center;max-width:var(--wrap);margin-inline:auto;padding:clamp(48px,7vw,88px) 20px}
.hero h1{color:#fff}
.hero__inner > *,.lp-hero__copy{min-width:0}
h1,h2{overflow-wrap:break-word}
@media(max-width:600px){h1,h2{hyphens:auto;-webkit-hyphens:auto}}
.hero .lead{color:#c6dbe2}
.hero__badges{display:flex;flex-wrap:wrap;gap:10px;margin:22px 0 26px}
.hero__badge{display:inline-flex;align-items:center;gap:8px;background:rgba(255,255,255,.1);
  border:1px solid rgba(255,255,255,.2);border-radius:999px;padding:8px 14px;
  font-size:.9rem;font-weight:600}
.hero__badge b{color:var(--amber)}
.hero__cta{display:flex;flex-wrap:wrap;gap:14px}
.hero__media{position:relative}
.hero__media img{border-radius:calc(var(--radius) + 6px);box-shadow:0 40px 70px -30px rgba(0,0,0,.6);
  aspect-ratio:4/3;object-fit:cover;width:100%}
.hero__float{position:absolute;left:-18px;bottom:26px;background:#fff;color:var(--ink);
  border-radius:14px;padding:12px 16px;box-shadow:var(--shadow);display:flex;gap:10px;align-items:center}
.hero__float b{font-family:var(--font-head);font-size:1.3rem;color:var(--petrol);display:block;line-height:1}
.hero__float small{color:var(--muted)}
@media(max-width:900px){.hero__inner{grid-template-columns:1fr;gap:32px}
  .hero__media{order:-1}.hero__float{left:12px}}

/* Ads-Landingpages: Hero mit Vollbild-Hintergrund (wie die alten WordPress-LPs) */
.lp-hero{position:relative;color:#fff;overflow:hidden;background:var(--petrol-3) var(--bg) center/cover no-repeat;
  min-height:min(86vh,760px);display:flex;align-items:center}
.lp-hero::before{content:"";position:absolute;inset:0;
  background:linear-gradient(90deg,rgba(8,46,61,.94) 0%,rgba(8,46,61,.82) 38%,rgba(8,46,61,.35) 68%,rgba(8,46,61,.1) 100%)}
.lp-hero__inner{position:relative;width:100%;max-width:var(--wrap);margin-inline:auto;padding:clamp(48px,7vw,96px) 20px}
.lp-hero__copy{max-width:640px}
.lp-hero h1{color:#fff}
.lp-hero .lead{color:#dbe9ee}
.lp-hero__rating{display:inline-flex;align-items:center;gap:10px;margin-top:22px;background:#fff;color:var(--ink);
  border-radius:14px;padding:10px 16px;box-shadow:var(--shadow)}
.lp-hero__rating b{font-family:var(--font-head);font-size:1.25rem;color:var(--petrol)}
.lp-hero__rating .stars{color:var(--amber)}
@media(max-width:900px){
  .lp-hero{min-height:0}
  .lp-hero::before{background:linear-gradient(180deg,rgba(8,46,61,.72) 0%,rgba(8,46,61,.9) 55%,rgba(8,46,61,.96) 100%)}
}
/* Schritte auf Foto-Hintergrund */
.lp-photo-bg{position:relative;background:var(--petrol-3) var(--bg) center/cover no-repeat;color:#fff}
.lp-photo-bg::before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,46,61,.78),rgba(8,46,61,.62))}
.lp-photo-bg > .wrap{position:relative}
.lp-photo-bg h2{color:#fff}
.lp-photo-bg .eyebrow{color:var(--amber)}
.lp-photo-bg .step{background:rgba(255,255,255,.08);border-color:rgba(255,255,255,.18);backdrop-filter:blur(4px)}
.lp-photo-bg .step h3{color:#fff}
.lp-photo-bg .step p{color:#dbe9ee}
.lp-photo-bg .step__t{color:var(--amber)}
/* Schluss-Aufruf mit Mario (Ads-Landingpages) */
.lp-final{background:#fff;border-top:1px solid var(--line)}
.lp-final__grid{display:grid;grid-template-columns:1.2fr .8fr;gap:clamp(32px,5vw,72px);align-items:center}
.lp-final h2{color:var(--ink)}
.lp-final p{color:var(--muted);font-size:1.08rem}
.lp-final .eyebrow{color:var(--amber-2)}
.lp-final .hero__cta{margin-top:26px}
.lp-final__photo{position:relative;margin:0;justify-self:center;width:min(100%,360px)}
.lp-final__photo img{display:block;width:100%;aspect-ratio:4/5;object-fit:cover;object-position:50% 18%;
  border-radius:calc(var(--radius) + 6px);box-shadow:0 40px 70px -30px rgba(0,0,0,.6)}
.lp-final__photo figcaption{position:absolute;left:-18px;bottom:24px;background:#fff;color:var(--ink);border-radius:14px;
  padding:10px 16px;box-shadow:var(--shadow);display:flex;flex-direction:column;line-height:1.25}
.lp-final__photo figcaption b{font-family:var(--font-head);color:var(--petrol)}
.lp-final__photo figcaption span{font-size:.82rem;color:var(--muted)}
@media(max-width:860px){.lp-final__grid{grid-template-columns:1fr}.lp-final__photo{order:-1;width:min(100%,300px)}
  .lp-final__photo figcaption{left:12px}}

/* Button-Zeile unter dem Zitat */
.lp-cta-row{display:flex;flex-wrap:wrap;gap:14px;justify-content:center;align-items:center;margin-top:-24px;padding-bottom:clamp(40px,6vw,72px)}

/* --- Page hero (Unterseiten) ------------------------------------------- */
.page-hero{position:relative;overflow:hidden;color:#fff;text-align:center;
  background:linear-gradient(135deg,var(--petrol-2),var(--petrol-3));
  padding:clamp(56px,8vw,112px) 20px}
.page-hero::before{content:"";position:absolute;inset:0;opacity:.35;
  background-image:linear-gradient(rgba(255,255,255,.06) 1px,transparent 1px),
    linear-gradient(90deg,rgba(255,255,255,.06) 1px,transparent 1px);
  background-size:44px 44px;mask-image:radial-gradient(circle at 50% 0%,#000,transparent 72%)}
.page-hero__inner{position:relative;max-width:820px;margin-inline:auto}
.page-hero h1{color:#fff}
.page-hero .lead{color:#c6dbe2}
.page-hero__cta{display:flex;gap:14px;justify-content:center;flex-wrap:wrap;margin-top:26px}

/* --- KPI-Strip ---------------------------------------------------------- */
.kpis{background:#fff;border-bottom:1px solid var(--line)}
.kpis__grid{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;
  max-width:var(--wrap);margin-inline:auto;padding:8px 20px}
.kpi{padding:26px 18px;text-align:center}
.kpi b{display:block;font-family:var(--font-head);font-weight:800;
  font-size:clamp(1.45rem,2.4vw,1.95rem);line-height:1.2;color:var(--petrol)}
.kpi span{color:var(--muted);font-size:.92rem}
@media(max-width:720px){.kpis__grid{grid-template-columns:1fr 1fr}}

/* --- Dark "what" section + Hub SVG -------------------------------------- */
.dark{background:linear-gradient(160deg,var(--petrol),var(--petrol-3));color:#fff}
.dark h2,.dark h3{color:#fff}
.dark .lead,.dark p{color:#c6dbe2}
.hub{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center}
.hub svg{width:100%;height:auto;overflow:visible}
.hub-spoke{stroke:rgba(245,166,35,.5);stroke-width:2;stroke-linecap:round;
  stroke-dasharray:2 10;animation:hubflow 1.8s linear infinite}
@keyframes hubflow{to{stroke-dashoffset:-24}}
.hub-node{transition:transform .25s ease}
.hub-node:hover{transform:translateY(-3px)}
.hub-pulse{transform-box:fill-box;transform-origin:center;
  animation:hubpulse 3.2s ease-out infinite}
@keyframes hubpulse{0%{transform:scale(1);opacity:.55}70%{transform:scale(1.9);opacity:0}100%{opacity:0}}
.hub__list{list-style:none;margin:0;padding:0;display:grid;gap:14px}
.hub__list li{display:flex;gap:12px;align-items:flex-start}
.hub__list .ic{flex:0 0 auto;width:38px;height:38px;border-radius:11px;
  background:rgba(245,166,35,.16);color:var(--amber);display:grid;place-items:center;font-size:1.1rem}
@media(max-width:820px){.hub{grid-template-columns:1fr;gap:28px}}

/* --- Problem / Compare bars --------------------------------------------- */
.compare{display:grid;gap:16px;max-width:640px;margin-top:24px}
.compare-grid{display:grid;grid-template-columns:1.05fr .95fr;gap:clamp(28px,4vw,56px);align-items:center}
.compare-grid .compare{max-width:none}
.compare-aside{background:linear-gradient(160deg,var(--petrol),var(--petrol-3));color:#fff;
  border-radius:var(--radius);padding:clamp(26px,3vw,38px);box-shadow:var(--shadow)}
.compare-aside h3{color:#fff;margin:0 0 20px}
.flowlist{list-style:none;margin:0;padding:0;display:grid;gap:18px}
.flowlist li{display:flex;gap:14px;align-items:flex-start}
.flowlist .ic{flex:0 0 auto;width:44px;height:44px;border-radius:12px;
  background:rgba(245,166,35,.16);color:var(--amber);display:grid;place-items:center;font-size:1.3rem}
.flowlist b{display:block;font-family:var(--font-head);color:#fff;margin-bottom:2px}
.flowlist li > span:last-child > span{color:#c6dbe2}
@media(max-width:820px){.compare-grid{grid-template-columns:1fr;gap:28px}}
.bar{background:var(--bg);border:1px solid var(--line);border-radius:12px;padding:14px 16px}
.dark .bar{background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.14)}
.bar__top{display:flex;justify-content:space-between;font-weight:600;margin-bottom:8px}
.bar__track{height:14px;border-radius:999px;background:rgba(0,0,0,.08);overflow:hidden}
.dark .bar__track{background:rgba(255,255,255,.12)}
.bar__fill{height:100%;width:0;border-radius:999px;transition:width 1.1s cubic-bezier(.2,.8,.2,1)}
.bar__fill--bad{background:linear-gradient(90deg,#c1543f,#e07a5f)}
.bar__fill--good{background:linear-gradient(90deg,var(--amber),var(--amber-2))}
.eg-inview .bar__fill{width:var(--w)}

/* --- Cards -------------------------------------------------------------- */
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.card{position:relative;background:var(--card);border:1px solid var(--line);
  border-radius:var(--radius);overflow:hidden;box-shadow:var(--shadow-sm);
  transition:transform .2s ease,box-shadow .2s ease;display:flex;flex-direction:column}
.card::before{content:"";position:absolute;top:0;left:0;right:0;height:4px;
  background:var(--amber);transform:scaleX(0);transform-origin:left;transition:transform .25s ease}
.card:hover{transform:translateY(-4px);box-shadow:var(--shadow)}
.card:hover::before{transform:scaleX(1)}
.card__media{aspect-ratio:16/10;object-fit:cover;width:100%}
.card__body{padding:22px;display:flex;flex-direction:column;gap:10px;flex:1}
.card__ic{width:46px;height:46px;border-radius:13px;background:var(--bg);color:var(--petrol);
  display:grid;place-items:center;font-size:1.3rem}
.card h3{margin:0}
.card p{margin:0;color:var(--muted)}
.card__link{margin-top:auto;font-family:var(--font-head);font-weight:700;color:var(--petrol);
  text-decoration:none;display:inline-flex;gap:6px;align-items:center}
.card__link:hover{gap:10px}
/* Referenzkarte mit Projektseite: ganze Karte klickbar (Link im Titel, ::after deckt die Karte ab) */
.card__stretch{color:inherit;text-decoration:none}
.card__stretch::after{content:"";position:absolute;inset:0;z-index:1}
.card--link:hover .card__link{gap:10px}
.card--link .card__result + .card__link{margin-top:4px}
@media(max-width:900px){.cards{grid-template-columns:1fr 1fr}}
@media(max-width:600px){.cards{grid-template-columns:1fr}}
/* Genau vier Karten: 2 x 2 statt 3 + 1 */
@media(min-width:601px){.cards:has(> :nth-child(4):last-child){grid-template-columns:repeat(2,1fr)}}

/* --- Split / Panels ----------------------------------------------------- */
.split{display:grid;grid-template-columns:1fr 1fr;gap:24px}
.panel{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);
  padding:30px;box-shadow:var(--shadow-sm)}
.panel--dark{background:linear-gradient(160deg,var(--petrol),var(--petrol-3));color:#fff;border:0}
.panel--dark h3{color:#fff}
.checklist{list-style:none;margin:16px 0 0;padding:0;display:grid;gap:12px}
.checklist li{position:relative;padding-left:38px;line-height:1.5}
.checklist li::before{content:"\2713";position:absolute;left:0;top:0;width:26px;height:26px;border-radius:50%;
  background:rgba(245,166,35,.18);color:var(--amber-2);font-weight:800;display:grid;place-items:center;font-size:.9rem}
.panel--dark .checklist li::before{color:var(--amber);background:rgba(245,166,35,.2)}
@media(max-width:760px){.split{grid-template-columns:1fr}}

/* --- PV Flow Infografik (Von der Sonne zur Steckdose) ------------------ */
.pvflow-card{background:var(--card);border:1px solid var(--line);border-radius:calc(var(--radius) + 4px);
  box-shadow:var(--shadow-sm);padding:clamp(24px,4vw,44px)}
.pvflow{display:grid;grid-template-columns:1fr auto 1fr auto 1fr auto 1fr;align-items:start;
  gap:10px;margin-top:8px}
.pvflow__step{text-align:center;padding:0 4px}
.pvflow__icon{width:clamp(64px,9vw,96px);height:clamp(64px,9vw,96px);margin:0 auto}
.pvflow__icon svg{width:100%;height:100%;display:block}
.pvflow__num{width:30px;height:30px;border-radius:50%;background:var(--petrol);color:#fff;
  font-family:var(--font-head);font-weight:800;font-size:.95rem;display:grid;place-items:center;margin:14px auto 10px}
.pvflow__step h3{font-size:1.12rem;margin:0 0 3px}
.pvflow__step p{margin:0;color:var(--muted);font-size:.95rem}
.pvflow__arrow{align-self:center;color:var(--petrol);opacity:.5;font-size:1.6rem;margin-top:34px}
.pvflow__note{display:flex;gap:16px;align-items:center;margin-top:24px;background:var(--bg);
  border:1px solid var(--line);border-radius:var(--radius);padding:20px 22px}
.pvflow__note .ic{flex:0 0 auto;width:48px;height:48px}
.pvflow__note h4{margin:0 0 3px;font-size:1.05rem}
.pvflow__note p{margin:0;color:var(--muted)}
.pvflow__sig{text-align:right;margin:18px 0 0;color:var(--muted);font-family:var(--font-head);
  font-weight:600;font-size:.78rem;letter-spacing:.08em;text-transform:uppercase}
@media(max-width:720px){
  .pvflow{grid-template-columns:1fr 1fr}
  .pvflow__arrow{display:none}
  .pvflow__step{padding:12px 4px}
}

/* Explainer: Definition links + Infografik als 2x2-Kacheln rechts */
.explainer{display:grid;grid-template-columns:.9fr 1.1fr;gap:clamp(32px,5vw,72px);align-items:center}
.explainer__text p{color:var(--muted)}
.explainer__label{font-family:var(--font-head);font-weight:700;font-size:.78rem;letter-spacing:.1em;
  text-transform:uppercase;color:var(--muted);margin:0 0 12px}
.explainer .pvflow{grid-template-columns:1fr 1fr;gap:14px;margin-top:0}
.explainer .pvflow__step{background:var(--bg);border:1px solid var(--line);border-radius:var(--radius);
  padding:20px 14px 18px}
.explainer .pvflow__icon{width:62px;height:62px}
.explainer .pvflow__num{margin:10px auto 8px}
.explainer .pvflow__step h3{font-size:1.05rem}
.explainer .pvflow__step p{font-size:.9rem}
.explainer .pvflow__note{margin-top:14px;background:#fff}
@media(max-width:860px){.explainer{grid-template-columns:1fr;gap:28px}}

/* --- Audience split (Eigenheim / Gewerbe) ------------------------------ */
.audience{display:grid;grid-template-columns:1fr 1fr;gap:24px}
.aud-card{position:relative;background:var(--card);border:1px solid var(--line);border-radius:var(--radius);
  overflow:hidden;box-shadow:var(--shadow-sm);display:flex;flex-direction:column;
  transition:transform .2s ease,box-shadow .2s ease}
.aud-card::before{content:"";position:absolute;top:0;left:0;right:0;height:4px;background:var(--amber);
  transform:scaleX(0);transform-origin:left;transition:transform .25s ease;z-index:1}
.aud-card:hover{transform:translateY(-4px);box-shadow:var(--shadow)}
.aud-card:hover::before{transform:scaleX(1)}
.aud-card__media{aspect-ratio:16/10;object-fit:cover;width:100%}
.aud-card__body{padding:28px;display:flex;flex-direction:column;gap:12px;flex:1}
.aud-card h3{margin:0;font-size:1.5rem}
.aud-card>.aud-card__body>.btn{margin-top:auto;align-self:flex-start}
@media(max-width:760px){.audience{grid-template-columns:1fr}}

/* --- Media + Text block ------------------------------------------------- */
.mediatext{display:grid;grid-template-columns:1fr 1fr;gap:clamp(28px,4vw,56px);align-items:center}
.mediatext__media img{border-radius:var(--radius);box-shadow:var(--shadow);width:100%;
  aspect-ratio:4/3;object-fit:cover}
.mediatext--reverse .mediatext__media{order:2}
/* Team-Werbegrafiken (Text und Telefonnummer im Bild): nie beschneiden, immer vollständig zeigen */
img[src*="team-fachbetrieb.jpg"],img[src*="team-ebz-mission.jpg"],img[src*="team-waermepumpe.jpg"]{aspect-ratio:auto!important;height:auto!important;object-fit:contain!important;background:var(--petrol-2)}
/* Infografik Vorlauftemperatur (Waermepumpe im Altbau), components.vorlauf_infografik */
.vlt{margin:0;background:#fff;border:1px solid var(--line);border-radius:var(--radius);box-shadow:var(--shadow);padding:clamp(18px,3vw,28px)}
.vlt__head{display:flex;justify-content:space-between;gap:16px;align-items:flex-start}
.vlt__badge{display:inline-block;background:#fff5e2;color:var(--amber-2);font:700 .72rem/1 var(--font-head);letter-spacing:.08em;text-transform:uppercase;padding:7px 12px;border-radius:999px}
.vlt .vlt__title{font:800 clamp(1.25rem,2.4vw,1.55rem)/1.2 var(--font-head);color:var(--ink);margin:12px 0 4px}
.vlt .vlt__sub{color:var(--muted);margin:0}
.vlt__ic{flex:0 0 58px;width:58px;height:58px}
.vlt__ic svg,.vlt__note-ic svg{width:100%;height:100%;display:block}
.vlt__scale{margin-top:20px;border:1px solid var(--line);border-radius:14px;padding:18px 16px 16px;background:var(--bg)}
.vlt .vlt__scale-t{font:700 1rem/1.3 var(--font-head);color:var(--ink);margin:0}
.vlt .vlt__scale-s{font-size:.88rem;color:var(--muted);margin:2px 0 16px}
.vlt__cols{display:grid;grid-template-columns:repeat(3,1fr);text-align:center;position:relative}
.vlt__cols::before{content:"";position:absolute;left:16.67%;right:16.67%;top:44px;height:6px;border-radius:3px;
  background:linear-gradient(90deg,var(--amber) 0 50%,#d3e0e4 50% 100%)}
.vlt__col{position:relative;display:flex;flex-direction:column;align-items:center;padding:0 4px}
.vlt__temp{font:800 1.05rem/28px var(--font-head);height:28px;color:var(--ink);white-space:nowrap}
.vlt__dot{width:22px;height:22px;margin:8px 0 10px;border-radius:50%;background:#fff;border:5px solid var(--amber)}
.vlt__col--hi .vlt__dot{border-color:var(--petrol)}
.vlt__lab{font:700 .84rem/1.3 var(--font-head);color:var(--ink)}
.vlt .vlt__tip{display:flex;gap:10px;align-items:flex-start;margin:16px 0 0;background:#fff5e2;border-radius:10px;padding:10px 12px;font-weight:600;font-size:.92rem;color:var(--ink)}
.vlt__tip span{flex:0 0 22px;height:22px;border-radius:50%;background:var(--amber);color:#fff;font-size:.8rem;display:grid;place-items:center}
.vlt__note{display:flex;gap:14px;align-items:center;margin-top:16px;background:var(--petrol-2);border-radius:14px;padding:16px 18px;color:#d7e6eb;font-size:.93rem;line-height:1.45}
.vlt__note strong{display:block;font:700 1.02rem/1.3 var(--font-head);color:#fff;margin-bottom:4px}
.vlt__note-ic{flex:0 0 48px;width:48px;height:48px;border-radius:50%;background:rgba(255,255,255,.08);padding:6px}
@media(max-width:520px){.vlt__temp{font-size:.8rem}.vlt__lab{font-size:.74rem}.vlt__ic{display:none}}
.mediatext__media img.is-grafik{aspect-ratio:auto;height:auto;object-fit:contain;background:#fff}
.mediatext p{color:var(--muted)}
.mediatext .checklist{margin-top:18px;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px 20px;box-shadow:var(--shadow-sm)}
.section.dark .mediatext .checklist{background:rgba(255,255,255,.08);border-color:rgba(255,255,255,.18);box-shadow:none}
@media(max-width:820px){.mediatext{grid-template-columns:1fr;gap:24px}
  .mediatext--reverse .mediatext__media{order:0}}

/* --- Price cards -------------------------------------------------------- */
.price-card{position:relative;background:var(--card);border:1px solid var(--line);
  border-radius:var(--radius);padding:28px;box-shadow:var(--shadow-sm);display:flex;
  flex-direction:column;gap:6px}
.price-card__size{font-family:var(--font-head);font-weight:700;color:var(--petrol);font-size:1.2rem}
.price-card__price{font-family:var(--font-head);font-weight:800;font-size:1.9rem;color:var(--ink)}
.price-card__price small{display:block;font-family:var(--font-body);font-weight:600;
  font-size:.85rem;color:var(--muted)}
.price-card ul{list-style:none;margin:14px 0 0;padding:0;display:grid;gap:9px}
.price-card li{display:flex;gap:10px;align-items:flex-start;color:var(--muted)}
.price-card li::before{content:"\2713";color:var(--amber-2);font-weight:800;flex:0 0 auto}

/* --- Reference cards (Aus der Praxis) ----------------------------------- */
.card__specs{color:var(--muted);font-size:.95rem;margin:0}
.card__result{margin-top:auto;padding-top:12px;font-family:var(--font-head);font-weight:800;
  color:var(--petrol);font-size:1.5rem;line-height:1.1}
.card__result small{display:block;font-family:var(--font-body);font-weight:600;
  font-size:.85rem;color:var(--muted);margin-top:2px}

/* --- Region columns (Einzugsgebiet) ------------------------------------ */
.regions{columns:2;gap:16px;list-style:none;margin:16px 0 0;padding:0}
.regions li{break-inside:avoid;padding:5px 0;color:var(--muted)}
.regions li::before{content:"\25f7";color:var(--amber-2);margin-right:8px}
@media(max-width:520px){.regions{columns:1}}

/* --- Steps -------------------------------------------------------------- */
@media(min-width:901px){.steps:has(> :nth-child(6)){grid-template-columns:repeat(3,1fr)}}
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:20px;counter-reset:step}
.step{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:26px 22px;display:flex;flex-direction:column}
.step__n{counter-increment:step;width:40px;height:40px;border-radius:12px;
  background:var(--petrol);color:#fff;font-family:var(--font-head);font-weight:800;
  display:grid;place-items:center;margin-bottom:14px}
.step__n::before{content:counter(step)}
.step h3{font-size:1.15rem;min-height:2.6em;display:flex;align-items:flex-start}
.step__t{display:inline-block;align-self:flex-start;margin-top:auto;padding-top:12px;font-size:.85rem;font-weight:700;color:var(--amber-2)}
@media(max-width:900px){.steps{grid-template-columns:1fr 1fr}}
/* genau 5 Schritte: Desktop 3 + 2 ueber volle Breite, Tablet letzter Schritt ueber beide Spalten (kein Einzelkasten) */
@media(min-width:901px){.steps:has(> :nth-child(5)):not(:has(> :nth-child(6))){grid-template-columns:repeat(6,1fr)}
.steps:has(> :nth-child(5)):not(:has(> :nth-child(6))) > *{grid-column:span 2}
.steps:has(> :nth-child(5)):not(:has(> :nth-child(6))) > :nth-child(n+4){grid-column:span 3}}
@media(min-width:521px) and (max-width:900px){.steps > :last-child:nth-child(odd){grid-column:1 / -1}}
@media(max-width:520px){.steps{grid-template-columns:1fr}.step h3{min-height:0}}

/* --- Why grid ----------------------------------------------------------- */
.why{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.why__item{position:relative;overflow:hidden;background:var(--card);border:1px solid var(--line);
  border-radius:var(--radius);padding:30px 28px;box-shadow:var(--shadow-sm);
  display:flex;flex-direction:column;gap:14px;
  transition:transform .2s ease,box-shadow .2s ease}
.why__item::before{content:"";position:absolute;top:0;left:0;right:0;height:4px;
  background:var(--amber);transform:scaleX(0);transform-origin:left;transition:transform .25s ease}
.why__item:hover{transform:translateY(-4px);box-shadow:var(--shadow)}
.why__item:hover::before{transform:scaleX(1)}
.why__ic{flex:0 0 auto;width:56px;height:56px;border-radius:15px;
  background:rgba(245,166,35,.14);color:var(--amber-2);display:grid;place-items:center;font-size:1.55rem}
.why__item h3{font-size:1.2rem;margin:0}
.why__item p{margin:0;color:var(--muted)}
@media(max-width:820px){.why{grid-template-columns:1fr 1fr}}
@media(max-width:520px){.why{grid-template-columns:1fr}}

/* --- Reviews ------------------------------------------------------------ */
.reviews__head{display:flex;align-items:center;gap:14px;justify-content:center;
  flex-wrap:wrap;margin-bottom:8px}
.stars{color:var(--amber);font-size:1.3rem;letter-spacing:2px}
.reviews__grid{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:32px}
.review{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);
  padding:26px;box-shadow:var(--shadow-sm)}
.review p{font-size:1.05rem}
.review__by{font-weight:700;color:var(--petrol);margin-top:12px}
@media(max-width:820px){.reviews__grid{grid-template-columns:1fr}}

/* --- Reviews slider (echte Google-Rezensionen) ------------------------- */
.rev-slider{position:relative;margin-top:36px}
.rev-track{display:grid;grid-auto-flow:column;grid-auto-columns:calc((100% - 44px)/3);gap:22px;
  overflow-x:auto;scroll-snap-type:x mandatory;scroll-behavior:smooth;
  padding:4px 4px 12px;scrollbar-width:none}
.rev-track::-webkit-scrollbar{display:none}
.rev-card{scroll-snap-align:start;background:var(--card);border:1px solid var(--line);
  border-radius:var(--radius);padding:26px;box-shadow:var(--shadow-sm);
  display:flex;flex-direction:column;gap:12px;min-height:240px}
.rev-card .stars{color:var(--amber);font-size:1.1rem;letter-spacing:2px}
.rev-card p{margin:0;color:var(--ink);display:-webkit-box;-webkit-line-clamp:7;
  -webkit-box-orient:vertical;overflow:hidden}
.rev-meta{margin-top:auto;display:flex;align-items:center;gap:12px;padding-top:6px}
.rev-avatar{flex:0 0 auto;width:42px;height:42px;border-radius:50%;
  background:linear-gradient(135deg,var(--petrol),var(--petrol-2));color:#fff;
  display:grid;place-items:center;font-family:var(--font-head);font-weight:700}
.rev-by{font-family:var(--font-head);font-weight:700;color:var(--petrol);line-height:1.2}
.rev-by small{display:block;color:var(--muted);font-weight:600;font-size:.82rem;
  font-family:var(--font-body)}
.rev-g{display:inline-flex;align-items:center;gap:6px;color:var(--muted);font-size:.82rem;margin-top:2px}
.rev-nav{display:flex;gap:12px;justify-content:center;align-items:center;margin-top:24px}
.rev-btn{width:48px;height:48px;border-radius:50%;border:1px solid var(--line);background:#fff;
  cursor:pointer;display:grid;place-items:center;font-size:1.3rem;color:var(--petrol);
  transition:.18s ease;line-height:1}
.rev-btn:hover{border-color:var(--petrol);transform:translateY(-2px);box-shadow:var(--shadow-sm)}
.rev-count{color:var(--muted);font-size:.95rem}
@media(max-width:900px){.rev-track{grid-auto-columns:calc((100% - 22px)/2)}}
@media(max-width:600px){.rev-track{grid-auto-columns:87%}}

/* --- Founder ------------------------------------------------------------ */
.founder{display:grid;grid-template-columns:220px 1fr;gap:32px;align-items:center;
  background:var(--card);border:1px solid var(--line);border-radius:var(--radius);
  padding:34px;box-shadow:var(--shadow-sm)}
.founder img{width:220px;height:220px;object-fit:cover;border-radius:18px}
.founder blockquote{margin:0;font-size:1.2rem;line-height:1.55}
.founder cite{display:block;margin-top:14px;font-style:normal;font-weight:700;color:var(--petrol)}
.founder cite small{display:block;font-weight:600;color:var(--muted)}
@media(max-width:640px){.founder{grid-template-columns:1fr;text-align:center}
  .founder img{margin-inline:auto}}

/* --- Image banner (branded Creative) ----------------------------------- */
.imgbanner{max-width:1040px;margin-inline:auto}
.imgbanner a{display:block;border-radius:calc(var(--radius) + 4px);overflow:hidden;
  box-shadow:var(--shadow);transition:transform .2s ease,box-shadow .2s ease}
.imgbanner a:hover{transform:translateY(-3px)}
.imgbanner img{width:100%;height:auto;display:block}

/* --- Prose panels (Mission / Vision) ----------------------------------- */
.prose-panels{display:grid;grid-template-columns:1fr 1fr;gap:24px}
.prose-panel{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);
  padding:clamp(26px,3vw,40px);box-shadow:var(--shadow-sm)}
.prose-panel--dark{background:linear-gradient(160deg,var(--petrol),var(--petrol-3));color:#fff;border:0}
.prose-panel--dark h3{color:#fff}
.prose-panel.prose-panel--dark p{color:#e4eef1}
.prose-panel .ic{width:54px;height:54px;border-radius:15px;background:rgba(245,166,35,.16);
  color:var(--amber-2);display:grid;place-items:center;font-size:1.5rem;margin-bottom:16px}
.prose-panel--dark .ic{background:var(--amber);color:var(--petrol-3)}
.prose-panel h3{margin:0 0 12px;font-size:1.4rem}
.prose-panel p{margin:0 0 .8em;color:var(--muted)}
.prose-panel p:last-child{margin-bottom:0}
@media(max-width:760px){.prose-panels{grid-template-columns:1fr}}

/* --- Facts panel (EBZ auf einen Blick) --------------------------------- */
.facts{display:grid;grid-template-columns:1fr 1fr;gap:0 44px;margin:0;
  background:var(--card);border:1px solid var(--line);border-radius:var(--radius);
  padding:clamp(24px,3vw,40px);box-shadow:var(--shadow-sm)}
.facts>div{display:flex;flex-direction:column;gap:3px;padding:14px 0;border-bottom:1px solid var(--line)}
.facts dt{font-family:var(--font-head);font-weight:700;font-size:.78rem;letter-spacing:.08em;
  text-transform:uppercase;color:var(--muted)}
.facts dd{margin:0;font-weight:600;color:var(--ink)}
.facts dd a{color:var(--petrol)}
.facts-actions{display:flex;gap:12px;flex-wrap:wrap;justify-content:center;margin-top:24px}
@media(max-width:640px){.facts{grid-template-columns:1fr;gap:0}}

/* --- Gallery (Einblicke) ------------------------------------------------ */
.gallery{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.gallery figure{position:relative;margin:0;border-radius:var(--radius);overflow:hidden;
  box-shadow:var(--shadow-sm);aspect-ratio:4/3;transition:transform .2s ease}
.gallery figure:hover{transform:translateY(-3px)}
.gallery img{width:100%;height:100%;object-fit:cover;display:block}
.gallery figcaption{position:absolute;left:0;right:0;bottom:0;padding:26px 16px 14px;color:#fff;
  font-family:var(--font-head);font-weight:600;font-size:.98rem;
  background:linear-gradient(to top,rgba(8,46,61,.85),transparent)}
@media(max-width:820px){.gallery{grid-template-columns:1fr 1fr}}
@media(max-width:520px){.gallery{grid-template-columns:1fr}}

/* --- About (Ueber uns) -------------------------------------------------- */
.about-grid{display:grid;grid-template-columns:.95fr 1.05fr;gap:clamp(28px,4vw,56px);align-items:center}
.about-media{position:relative}
.about-media img{border-radius:calc(var(--radius) + 4px);box-shadow:var(--shadow);
  width:100%;height:auto;display:block}
.about-media__badge{position:absolute;left:-16px;bottom:22px;background:#fff;border-radius:14px;
  padding:14px 18px;box-shadow:var(--shadow);display:flex;gap:10px;align-items:center}
.about-media__badge b{font-family:var(--font-head);font-size:1.5rem;color:var(--petrol);
  line-height:1;display:block}
.about-media__badge small{color:var(--muted)}
.about p{color:var(--muted)}
.about-values{list-style:none;margin:22px 0 0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:12px}
.about-values li{display:flex;gap:10px;align-items:center;font-weight:600;color:var(--ink)}
.about-values .ic{width:40px;height:40px;border-radius:11px;background:rgba(245,166,35,.14);
  color:var(--amber-2);display:grid;place-items:center;flex:0 0 auto;font-size:1.1rem}
.about-quote{margin-top:26px;background:var(--bg);border:1px solid var(--line);
  border-radius:var(--radius);padding:22px 24px;display:flex;gap:16px;align-items:flex-start}
.about-quote img{width:62px;height:62px;border-radius:50%;object-fit:cover;flex:0 0 auto}
.about-quote blockquote{margin:0 0 8px;font-size:1.05rem;line-height:1.55;color:var(--ink)}
.about-quote cite{font-style:normal;font-family:var(--font-head);font-weight:700;color:var(--petrol)}
.about-quote cite small{display:block;font-family:var(--font-body);font-weight:600;color:var(--muted)}
@media(max-width:820px){.about-grid{grid-template-columns:1fr;gap:26px}
  .about-media{order:-1}.about-values{grid-template-columns:1fr}}

/* --- Founder story (Mario): dunkler Editorial-Block -------------------- */
/* Portrait sitzt als Freisteller in einem eigenen Rahmen, mittig zur Textspalte (kein Leerraum darueber). */
.fstory{position:relative;overflow:hidden;color:#fff;border-radius:calc(var(--radius) + 8px);
  background:linear-gradient(135deg,var(--petrol),var(--petrol-3));box-shadow:var(--shadow);
  display:grid;grid-template-columns:clamp(300px,40%,460px) 1fr;gap:clamp(24px,3.5vw,56px);align-items:center;
  padding:clamp(28px,4vw,52px) clamp(24px,4vw,56px)}
.fstory::before{content:"";position:absolute;inset:0;opacity:.35;pointer-events:none;
  background-image:linear-gradient(rgba(255,255,255,.06) 1px,transparent 1px),
    linear-gradient(90deg,rgba(255,255,255,.06) 1px,transparent 1px);
  background-size:44px 44px;mask-image:radial-gradient(circle at 80% 0%,#000,transparent 70%)}
.fstory__media{position:relative;z-index:1;overflow:hidden;border-radius:var(--radius);
  border:1px solid rgba(255,255,255,.14);padding-top:clamp(20px,3vw,40px);
  background:radial-gradient(circle at 50% 72%,rgba(245,166,35,.42),rgba(245,166,35,0) 64%),rgba(255,255,255,.06)}
.fstory__media img{width:116%;max-width:none;height:auto;display:block;margin:0 -8%;
  filter:drop-shadow(0 24px 40px rgba(0,0,0,.45))}
.fstory__badge{position:absolute;left:50%;transform:translateX(-50%);bottom:18px;display:inline-flex;
  gap:8px;align-items:center;background:var(--amber);color:#1b1200;border-radius:999px;padding:8px 14px;
  font-family:var(--font-head);font-weight:700;font-size:.85rem;white-space:nowrap;box-shadow:var(--shadow-sm)}
.fstory__text{position:relative;z-index:1}
.fstory .eyebrow{color:var(--amber)}
.fstory h2{color:#fff}
.fstory p{color:#dbe7ec}
.fstory blockquote{margin:22px 0 12px;padding:18px 22px;background:rgba(255,255,255,.08);
  border:1px solid rgba(255,255,255,.14);border-radius:var(--radius);
  font-family:var(--font-head);font-weight:700;font-size:1.3rem;line-height:1.4;color:var(--amber)}
.fstory cite{font-style:normal;font-family:var(--font-head);font-weight:700;color:#fff}
.fstory cite small{display:block;font-family:var(--font-body);font-weight:600;color:#9fbcc6}
@media(max-width:820px){
  .fstory{grid-template-columns:1fr;align-items:start;gap:22px}
  .fstory__media{max-width:360px;width:100%;margin-inline:auto}
}

/* --- Finance band ------------------------------------------------------- */
.finance{background:linear-gradient(150deg,var(--petrol),var(--petrol-3));color:#fff;
  border-radius:calc(var(--radius) + 6px);padding:clamp(28px,4vw,48px);
  display:grid;grid-template-columns:1.3fr 1fr;gap:32px;align-items:center}
.finance h2{color:#fff}
.finance .lead{color:#c6dbe2}
.finance__price{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);
  border-radius:var(--radius);padding:26px;text-align:center}
.finance__price b{display:block;font-family:var(--font-head);font-weight:800;
  font-size:2.4rem;color:var(--amber)}
@media(max-width:760px){.finance{grid-template-columns:1fr}}
.egband{background:linear-gradient(150deg,var(--petrol),var(--petrol-3));color:#fff;
  border-radius:calc(var(--radius) + 6px);padding:clamp(28px,4vw,48px);
  display:grid;grid-template-columns:1.4fr 1fr;gap:32px;align-items:center}
.egband h2{color:#fff}
.egband .lead{color:#c6dbe2}
.egband__who{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:22px 0 24px}
.egband__who div{background:rgba(255,255,255,.08);border-radius:14px;padding:16px 18px}
.egband__who b{display:block;font-family:var(--font-head);color:var(--amber);margin-bottom:4px}
.egband__who span{color:#e4eef1;font-size:.95rem}
.egband__prices{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);
  border-radius:var(--radius);padding:22px 24px;display:grid;gap:12px}
.egband__prices div{display:flex;align-items:baseline;gap:14px}
.egband__prices b{flex:0 0 112px;font-family:var(--font-head);font-weight:800;font-size:1.9rem;color:var(--amber);white-space:nowrap}
.egband__prices span{color:#e4eef1;font-size:.95rem}
.egband .form-note{color:#9fbcc6;margin:4px 0 0}
.egband__side{display:flex;flex-direction:column;align-items:stretch}
.egband__mario{position:relative;margin:0 auto -46px;width:min(100%,300px)}
.egband__mario img{display:block;width:100%;height:auto;filter:drop-shadow(0 18px 30px rgba(0,0,0,.35))}
.egband__mario figcaption{position:absolute;left:0;bottom:62px;background:var(--amber);color:var(--petrol-3);border-radius:12px;padding:8px 14px;line-height:1.25;box-shadow:0 10px 24px -12px rgba(0,0,0,.5)}
.egband__mario figcaption b{display:block;font-family:var(--font-head);font-size:.95rem}
.egband__mario figcaption span{font-size:.78rem}
.egband__side .egband__prices{position:relative;z-index:1;background:var(--petrol-2)}
@media(max-width:860px){.egband__mario{width:min(100%,250px);margin:0 auto 26px}.egband__mario figcaption{left:50%;bottom:-14px;transform:translateX(-50%);white-space:nowrap;z-index:2;text-align:center}}
@media(max-width:860px){.egband{grid-template-columns:1fr}}
@media(max-width:560px){.egband__who{grid-template-columns:1fr}.egband__prices b{flex-basis:92px;font-size:1.5rem}}

/* --- Contact ------------------------------------------------------------ */
.contact{background:linear-gradient(160deg,var(--petrol),var(--petrol-3));color:#fff}
.contact__grid{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:start}
.contact__grid h2{color:#fff}
.contact__grid p{color:#c6dbe2}
.contact__facts{list-style:none;margin:22px 0 0;padding:0;display:grid;gap:14px}
.contact__facts li{display:flex;gap:12px;align-items:center}
.contact__facts .ic{width:42px;height:42px;border-radius:12px;background:rgba(255,255,255,.1);
  color:var(--amber);display:grid;place-items:center;font-size:1.15rem;flex:0 0 auto}
.contact__facts a{color:#fff}
.form-card{background:#fff;color:var(--ink);border-radius:var(--radius);padding:28px;box-shadow:var(--shadow)}
.field{margin-bottom:16px}
.field label{display:block;font-weight:600;margin-bottom:6px}
.field input,.field textarea,.field select{width:100%;padding:13px 15px;border:1px solid var(--line);
  border-radius:11px;font:inherit;background:var(--bg)}
.field input:focus,.field textarea:focus{outline:none;border-color:var(--petrol);background:#fff}
.form-note{font-size:.82rem;color:var(--muted);margin-top:6px}
.form-card > .form-note{text-align:center;margin-top:10px}
@media(max-width:820px){.contact__grid{grid-template-columns:1fr}}

/* --- Formular-Status ---------------------------------------------------- */
.consent{display:flex;gap:10px;align-items:flex-start;font-size:.9rem;color:var(--muted);margin:4px 0 16px;line-height:1.45}
.consent input{margin-top:4px;accent-color:var(--petrol);flex:0 0 auto;width:18px;height:18px}
.consent span{flex:1 1 auto;min-width:0}
.form-msg{margin:14px 0 0;padding:14px 16px;border-radius:12px;font-weight:600}
.form-msg--ok{background:#e7f6ee;color:#14532d;border:1px solid #bfe6cf}
.form-msg--err{background:#fdecec;color:#7f1d1d;border:1px solid #f5c2c2}
.form-msg a{color:inherit}
.form-card.is-sending button{opacity:.6;pointer-events:none}
.field input.is-invalid{border-color:#dc2626;background:#fff5f5}

/* --- FAQ ---------------------------------------------------------------- */
.faq{max-width:820px;margin-inline:auto;display:grid;gap:12px}
.acc{background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden}
.acc summary{cursor:pointer;list-style:none;padding:20px 24px;font-family:var(--font-head);
  font-weight:700;font-size:1.08rem;display:flex;justify-content:space-between;gap:16px;align-items:center}
.acc summary::-webkit-details-marker{display:none}
.acc summary::after{content:"\002B";color:var(--amber-2);font-size:1.4rem;transition:transform .2s}
.acc[open] summary::after{transform:rotate(45deg)}
.acc__body{padding:0 24px 20px;color:var(--muted)}

/* --- Link grid ---------------------------------------------------------- */
.linkgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.linkgrid a{background:var(--card);border:1px solid var(--line);border-radius:13px;
  padding:16px 18px;text-decoration:none;color:var(--ink);font-weight:600;
  display:flex;justify-content:space-between;align-items:center;gap:10px;transition:.18s}
.linkgrid a:hover{border-color:var(--petrol);color:var(--petrol);transform:translateY(-2px)}
.linkgrid a span{color:var(--amber-2)}
@media(max-width:820px){.linkgrid{grid-template-columns:1fr 1fr}}
@media(max-width:480px){.linkgrid{grid-template-columns:1fr}}

/* --- Foerder-Finder (/foerderungen/) ---------------------------------- */
.fhero{padding-bottom:clamp(96px,11vw,140px)}
.fhero h1{font-size:clamp(1.9rem,4vw,2.9rem)}
.ff-wrap{position:relative;z-index:2;margin-top:clamp(-110px,-9vw,-72px);padding-bottom:clamp(36px,5vw,64px);scroll-margin-top:90px}
.ff{background:var(--card);border:1px solid var(--line);border-radius:calc(var(--radius) + 6px);box-shadow:var(--shadow);
  padding:clamp(20px,3.2vw,36px);max-width:1000px;margin-inline:auto}
.ff__step{display:grid;grid-template-columns:auto 1fr;gap:6px 14px;align-items:center;margin-bottom:22px}
.ff__n{width:34px;height:34px;border-radius:50%;background:var(--amber);color:#1b1200;font-family:var(--font-head);
  font-weight:800;display:grid;place-items:center}
.ff__q{font-family:var(--font-head);font-weight:800;font-size:1.15rem;color:var(--ink)}
.ff__opts{grid-column:2;display:flex;flex-wrap:wrap;gap:10px}
.ff__opt{font:inherit;font-family:var(--font-head);font-weight:700;font-size:.95rem;cursor:pointer;display:inline-flex;align-items:center;gap:8px;
  padding:11px 16px;border-radius:999px;border:2px solid var(--line);background:#fff;color:var(--ink);transition:.15s}
.ff__opt .ic{color:var(--amber-2)}
.ff__opt:hover{border-color:var(--petrol)}
.ff__opt[aria-pressed="true"]{background:var(--petrol);border-color:var(--petrol);color:#fff}
.ff__opt[aria-pressed="true"] .ic{color:var(--amber)}
.ff-result{display:none;background:linear-gradient(160deg,var(--petrol),var(--petrol-3));color:#fff;border-radius:var(--radius);
  padding:clamp(20px,3vw,32px);margin-top:6px}
.ff-result.is-active{display:grid;grid-template-columns:minmax(0,330px) minmax(0,1fr);gap:clamp(18px,3vw,36px);align-items:start}
.ff-result h3{color:#fff;font-size:1.1rem;margin:10px 0 14px}
.ff-badge{display:inline-block;font-family:var(--font-head);font-weight:700;font-size:.74rem;letter-spacing:.08em;text-transform:uppercase;
  border-radius:999px;padding:5px 12px}
.ff-badge--ok{background:#1f9d62;color:#fff}
.ff-badge--part{background:var(--amber);color:#1b1200}
.ff-badge--end{background:rgba(255,255,255,.16);color:#fff;border:1px solid rgba(255,255,255,.3)}
.ff-sum b{display:block;font-family:var(--font-head);font-weight:800;font-size:clamp(1.7rem,3.3vw,2.2rem);line-height:1.1;color:var(--amber);text-wrap:balance}
.ff-sum span{display:block;margin-top:8px;color:#c6dbe2;font-size:.95rem;line-height:1.4}
.ff-rows{margin:0;display:grid;gap:12px}
.ff-rows>div{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.14);border-radius:12px;padding:12px 16px}
.ff-rows dt{font-family:var(--font-head);font-weight:700;font-size:.74rem;letter-spacing:.1em;text-transform:uppercase;color:var(--amber)}
.ff-rows dd{margin:4px 0 0;color:#e4eef1;font-size:.97rem;line-height:1.5}
.ff-btns{grid-column:1/-1;display:flex;flex-wrap:wrap;gap:12px;margin-top:4px}
.ff-foot{font-size:.82rem;color:var(--muted);margin:16px 0 0;text-align:center}
.fstatus{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;max-width:1000px;margin-inline:auto}
.fstatus>div{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px 18px}
.fstatus b{display:flex;align-items:center;gap:8px;font-family:var(--font-head);font-weight:800;color:var(--ink);margin-bottom:6px}
.fstatus .dot{width:10px;height:10px;border-radius:50%;flex:0 0 auto}
.fstatus .dot--ok{background:#1f9d62}.fstatus .dot--end{background:#9aa9b0}.fstatus .dot--plan{background:var(--amber)}
.fstatus p{margin:0;color:var(--muted);font-size:.95rem;line-height:1.5}
.fcalc{margin:14px 0 0;display:grid;gap:0}
.fcalc>div{display:flex;justify-content:space-between;gap:16px;padding:11px 0;border-bottom:1px solid var(--line)}
.fcalc dt{color:var(--muted)}
.fcalc dd{margin:0;font-weight:700;color:var(--ink);white-space:nowrap}
.fcalc>div.is-sum{border-bottom:0;padding-top:14px}
.fcalc>div.is-sum dt{font-family:var(--font-head);font-weight:800;color:var(--ink)}
.fcalc>div.is-sum dd{font-family:var(--font-head);font-weight:800;font-size:1.5rem;color:var(--petrol)}
.fall{max-width:var(--wrap);margin-inline:auto}
.fall summary{cursor:pointer;list-style:none;display:flex;align-items:center;justify-content:center;gap:10px;width:max-content;max-width:100%;
  margin:22px auto 0;padding:13px 24px;border-radius:999px;border:2px solid var(--line);font-family:var(--font-head);font-weight:700;color:var(--petrol)}
.fall summary::-webkit-details-marker{display:none}
.fall summary::after{content:"\002B";color:var(--amber-2);font-size:1.2rem}
.fall[open] summary::after{content:"\2212"}
.fall summary:hover{border-color:var(--petrol)}
@media(max-width:860px){.ff-result.is-active{grid-template-columns:1fr}.fstatus{grid-template-columns:1fr}}
@media(max-width:560px){.ff__step{grid-template-columns:1fr}.ff__n{display:none}
  .ff__opts{grid-column:1;display:grid;grid-template-columns:1fr 1fr;gap:8px}
  .ff__opt{padding:10px 12px;font-size:.86rem;line-height:1.2;border-radius:14px;text-align:left}
  .ff-btns .btn{width:100%;justify-content:center}}

/* --- Bundeslaender-Kacheln (Foerderseite) ------------------------------ */
.landgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;max-width:980px;margin-inline:auto}
.landgrid a{display:grid;grid-template-columns:1fr auto;align-items:center;gap:4px 12px;background:var(--card);
  border:1px solid var(--line);border-radius:14px;padding:16px 18px;text-decoration:none;color:var(--ink);transition:.18s}
.landgrid a:hover{border-color:var(--petrol);transform:translateY(-2px);box-shadow:var(--shadow-sm)}
.landgrid b{font-family:var(--font-head);font-weight:700;font-size:1.02rem}
.landgrid small{grid-column:1;color:var(--muted);font-size:.88rem;line-height:1.35}
.landgrid .arr{grid-column:2;grid-row:1/3;color:var(--amber-2);font-size:1.1rem}
.landgrid a.is-home{border-color:rgba(245,166,35,.55);background:rgba(245,166,35,.08)}
.landgrid-more{text-align:center;margin-top:22px}
@media(max-width:820px){.landgrid{grid-template-columns:1fr 1fr}}
@media(max-width:480px){.landgrid{grid-template-columns:1fr}}

/* --- Final CTA ---------------------------------------------------------- */
.finalcta{background:var(--amber);border-radius:calc(var(--radius) + 6px);
  padding:clamp(32px,5vw,56px);text-align:center;color:#1b1200}
.finalcta h2{color:#1b1200}
.finalcta p{color:#4a3600;max-width:60ch;margin-inline:auto}
.finalcta .btn--dark{margin-top:8px}

/* --- CTA band (Abschluss) ---------------------------------------------- */
.cta-band{position:relative;overflow:hidden;border-radius:calc(var(--radius) + 8px);
  background:linear-gradient(150deg,var(--petrol),var(--petrol-3));color:#fff;
  padding:clamp(44px,6vw,76px) clamp(24px,4vw,64px);text-align:center;box-shadow:var(--shadow)}
.cta-band::before{content:"";position:absolute;inset:0;opacity:.4;
  background-image:linear-gradient(rgba(255,255,255,.06) 1px,transparent 1px),
    linear-gradient(90deg,rgba(255,255,255,.06) 1px,transparent 1px);
  background-size:44px 44px;mask-image:radial-gradient(circle at 50% 0%,#000,transparent 72%)}
.cta-band::after{content:"";position:absolute;width:340px;height:340px;border-radius:50%;
  right:-90px;top:-120px;background:radial-gradient(circle,rgba(245,166,35,.22),transparent 70%)}
.cta-band__inner{position:relative;max-width:780px;margin-inline:auto}
.cta-band .eyebrow{color:var(--amber)}
.cta-band h2{color:#fff}
.cta-band .lead{color:#c6dbe2;max-width:60ch;margin-inline:auto}
.cta-band__btns{display:flex;gap:14px;justify-content:center;flex-wrap:wrap;margin-top:28px}
.cta-band__trust{list-style:none;margin:30px 0 0;padding:26px 0 0;display:flex;flex-wrap:wrap;
  gap:12px 28px;justify-content:center;color:#c6dbe2;font-weight:600;font-size:.95rem;
  border-top:1px solid rgba(255,255,255,.14)}
.cta-band__trust li{display:inline-flex;align-items:center;gap:8px}
.cta-band__trust .s{color:var(--amber);font-size:1.05rem}

/* --- Sticky mobile CTA -------------------------------------------------- */
.sticky-cta{position:fixed;left:0;right:0;bottom:0;z-index:90;display:none;gap:10px;
  padding:10px 14px;background:rgba(255,255,255,.96);backdrop-filter:blur(8px);
  border-top:1px solid var(--line);box-shadow:0 -8px 24px -16px rgba(0,0,0,.4)}
.sticky-cta .btn{flex:1;justify-content:center;padding:13px}
@media(max-width:720px){.sticky-cta{display:flex}
  body{padding-bottom:72px}}

/* --- Reveal animation --------------------------------------------------- */
/* --- Ratgeber / Artikel ------------------------------------------------ */
.article-hero{position:relative;overflow:hidden;color:#fff;
  background:linear-gradient(150deg,var(--petrol),var(--petrol-3));padding-block:clamp(40px,6vw,72px)}
.article-hero::before{content:"";position:absolute;inset:0;opacity:.35;
  background-image:linear-gradient(rgba(255,255,255,.06) 1px,transparent 1px),
    linear-gradient(90deg,rgba(255,255,255,.06) 1px,transparent 1px);
  background-size:44px 44px;mask-image:radial-gradient(circle at 20% 0%,#000,transparent 70%)}
.article-hero__inner{position:relative;display:grid;grid-template-columns:minmax(0,1fr) 380px;gap:48px;align-items:center}
.article-hero h1{color:#fff;font-size:clamp(1.85rem,3.6vw,2.7rem);max-width:22ch}
.article-hero .lead{color:#c6dbe2;max-width:60ch}
.article-hero .eyebrow{color:var(--amber)}
.article-hero__img{border-radius:var(--radius);overflow:hidden;box-shadow:var(--shadow);aspect-ratio:4/3}
.article-hero__img img{width:100%;height:100%;object-fit:cover}
.crumbs{display:flex;flex-wrap:wrap;gap:6px;list-style:none;margin:0 0 18px;padding:0;font-size:.9rem;color:#9fbcc6}
.crumbs a{color:#c6dbe2;text-decoration:none}
.crumbs a:hover{color:#fff;text-decoration:underline}
.crumbs li+li::before{content:"›";margin-right:6px;color:#6f95a3}
.art-chips{display:flex;flex-wrap:wrap;gap:10px;list-style:none;padding:0;margin:22px 0 0}
.art-chips li{background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.22);border-radius:999px;
  padding:7px 14px;font-family:var(--font-head);font-weight:600;font-size:.88rem;color:#fff}
.art-chips li b{color:var(--amber)}
.art-meta{display:flex;flex-wrap:wrap;gap:6px 18px;margin:22px 0 0;padding:0;list-style:none;font-size:.9rem;color:#9fbcc6}
.art-meta b{color:#fff;font-weight:600}
.article-grid{display:grid;grid-template-columns:minmax(0,1fr) 320px;gap:clamp(32px,5vw,64px);align-items:start}
.article-aside{position:sticky;top:96px;display:grid;gap:18px}
.aside-card{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:22px 24px}
.aside-card h2,.aside-card h3{font-size:.8rem;letter-spacing:.12em;text-transform:uppercase;color:var(--petrol);margin:0 0 12px}
.toc{list-style:none;margin:0;padding:0;display:grid;gap:4px}
.toc a{display:block;padding:7px 10px;border-radius:9px;text-decoration:none;color:var(--muted);font-size:.95rem;line-height:1.35}
.toc a:hover{background:var(--bg);color:var(--petrol)}
.aside-card--dark{background:linear-gradient(160deg,var(--petrol),var(--petrol-3));color:#fff;border:0}
.aside-card--dark h3{color:var(--amber)}
.aside-card--dark p{color:#c6dbe2;margin:0 0 16px;font-size:.98rem}
.aside-card--dark .btn{width:100%;justify-content:center}
.aside-card--dark .btn+.btn{margin-top:10px}
.aside-card--dark small{display:block;margin-top:14px;color:#9fbcc6;line-height:1.5}
.aside-card--dark small a{color:#fff}
.prose{max-width:none}
.prose>h2{scroll-margin-top:96px;margin-top:2.2em;font-size:clamp(1.45rem,2.6vw,1.9rem)}
.prose>h2:first-child{margin-top:0}
.prose h3{margin-top:1.6em;font-size:1.2rem}
.prose p,.prose ul,.prose ol{color:#2b3d46}
.prose p.lead{font-size:1.15rem;color:var(--muted)}
.prose ul,.prose ol{padding-left:1.3em}
.prose li{margin:.35em 0}
.prose a:not(.btn){color:var(--petrol);font-weight:600}
.prose figure{margin:28px 0}
.prose figure img{border-radius:var(--radius);width:100%}
.prose figcaption{font-size:.9rem;color:var(--muted);margin-top:10px}
.art-tldr{background:#fff;border:1px solid var(--line);border-radius:var(--radius);padding:26px 28px;margin:0 0 32px;box-shadow:var(--shadow-sm)}
.art-tldr h2{margin:0 0 12px!important;font-size:1.05rem!important;letter-spacing:.1em;text-transform:uppercase;color:var(--petrol)}
.art-tldr ul{margin:0;padding:0;list-style:none;display:grid;gap:10px}
.art-tldr li{position:relative;padding-left:28px;color:var(--ink)}
.art-tldr li::before{content:"✓";position:absolute;left:0;top:0;color:var(--amber-2);font-weight:700}
.art-kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:0 0 32px}
.art-kpi{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px 14px;text-align:center}
.art-kpi b{display:block;font-family:var(--font-head);font-weight:800;color:var(--petrol);font-size:clamp(1.15rem,1.9vw,1.5rem);line-height:1.1}
.art-kpi span{display:block;margin-top:6px;font-size:.85rem;color:var(--muted);line-height:1.35}
.art-box{background:rgba(245,166,35,.12);border:1px solid rgba(245,166,35,.35);border-radius:14px;padding:18px 22px;margin:24px 0;color:var(--ink)}
.art-box b{color:var(--petrol-3)}
.art-box--p{background:linear-gradient(160deg,var(--petrol),var(--petrol-3));border:0;color:#fff;padding:24px 28px}
.art-box--p h3{color:var(--amber);margin:0 0 8px;font-size:1.15rem}
.art-box--p p{color:#e4eef1;margin:0}
.art-box--p b{color:#fff}
.art-tablewrap{overflow-x:auto;margin:24px 0;border:1px solid var(--line);border-radius:14px;background:#fff}
.art-table{width:100%;border-collapse:collapse;font-size:.98rem;min-width:560px}
.art-table th{background:var(--petrol);color:#fff;text-align:left;padding:12px 16px;font-family:var(--font-head);font-weight:700;font-size:.88rem;letter-spacing:.04em}
.art-table td{padding:12px 16px;border-top:1px solid var(--line);vertical-align:top;color:#2b3d46}
.art-table td.hl{font-weight:700;color:var(--petrol)}
.art-steps{list-style:none;padding:0;margin:24px 0;display:grid;gap:12px;counter-reset:artstep}
.art-steps li{position:relative;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px 20px 18px 70px;counter-increment:artstep}
.art-steps li::before{content:counter(artstep);position:absolute;left:18px;top:16px;width:36px;height:36px;border-radius:50%;
  background:var(--amber);color:#1b1200;font-family:var(--font-head);font-weight:800;display:grid;place-items:center}
.art-steps li b{display:block;font-family:var(--font-head);font-weight:700;color:var(--ink);margin-bottom:4px}
.art-net{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:24px 0}
.art-net>div{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px 18px;display:flex;gap:14px;align-items:flex-start}
.art-net .ic{flex:0 0 42px;width:42px;height:42px;border-radius:12px;background:rgba(245,166,35,.16);color:var(--petrol);display:grid;place-items:center;font-size:1.3rem}
.art-net b{display:block;font-family:var(--font-head);font-weight:700;color:var(--ink)}
.art-net span{font-size:.92rem;color:var(--muted)}
.art-net>.art-net__hub{grid-column:1/-1;background:linear-gradient(160deg,var(--petrol),var(--petrol-3));border:0;color:#fff}
.art-net .art-net__hub .ic{background:var(--amber);color:var(--petrol-3)}
.art-net .art-net__hub b{color:var(--amber)}
.art-net .art-net__hub span{color:#e4eef1}
.art-cta{background:linear-gradient(150deg,var(--petrol),var(--petrol-3));color:#fff;border-radius:var(--radius);padding:28px 30px;margin:32px 0}
.art-cta h3{color:#fff;margin:0 0 8px}
.art-cta p{color:#c6dbe2;margin:0 0 18px}
.art-btns{display:flex;gap:12px;flex-wrap:wrap}
.art-ortslinks{list-style:none;padding:0;margin:18px 0 26px;display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:8px}
.art-ortslinks li{margin:0}
.art-ortslinks a{display:block;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:10px 14px;font-weight:600;color:var(--petrol);text-decoration:none}
.art-ortslinks a:hover{border-color:var(--amber);color:var(--petrol-3)}
.art-egpromo{background:linear-gradient(150deg,var(--petrol),var(--petrol-3));color:#fff;border-radius:var(--radius);padding:26px 28px;margin:28px 0 34px;box-shadow:var(--shadow)}
.art-egpromo__eyebrow{font-family:var(--font-head);font-size:.78rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--amber)!important;margin:0 0 6px!important}
.art-egpromo h3{color:#fff;margin:0 0 8px;font-size:1.3rem}
.art-egpromo p{color:#c6dbe2;margin:0 0 16px}
.art-egpromo__facts{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:0 0 18px}
.art-egpromo__facts div{background:rgba(255,255,255,.08);border-radius:12px;padding:12px 14px}
.art-egpromo__facts b{display:block;font-family:var(--font-head);font-weight:800;font-size:1.35rem;color:var(--amber);white-space:nowrap}
.art-egpromo__facts span{font-size:.88rem;color:#e4eef1}
.art-egpromo p.art-egpromo__note{font-size:.82rem;color:#9fbcc6;margin:14px 0 0}
@media (max-width:560px){.art-egpromo{padding:22px 20px}.art-egpromo__facts{grid-template-columns:1fr}.art-egpromo__facts div{display:flex;align-items:baseline;gap:12px}.art-egpromo__facts b{flex:0 0 86px;font-size:1.2rem}}
.art-partner{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:30px 32px;margin:36px 0}
.art-partner h2{margin-top:0!important}
.art-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:20px 0 22px}
.art-grid div{background:var(--bg);border-radius:12px;padding:14px 16px;font-size:.95rem;color:var(--muted)}
.art-grid b{display:block;color:var(--ink);font-family:var(--font-head);font-weight:700;margin-bottom:3px}
.art-partner__nap{list-style:none;padding:0;margin:0 0 20px;display:grid;gap:6px;color:var(--ink)}
.art-partner__nap .ic{color:var(--amber-2);width:22px;display:inline-block}
.art-faq{display:grid;gap:12px;margin:24px 0}
.art-eeat{display:flex;gap:22px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:var(--radius);padding:24px 28px;margin:36px 0 0}
.art-eeat img{flex:0 0 92px;width:92px;height:92px;border-radius:50%;object-fit:cover;object-position:top;background:var(--bg)}
.art-eeat p{margin:0;font-size:.98rem;color:var(--muted)}
.art-eeat p b{color:var(--ink)}
.art-sources{margin:28px 0 0;padding-top:20px;border-top:1px solid var(--line);font-size:.9rem;color:var(--muted)}
.art-sources p{margin:0 0 8px}
.art-sources ul{margin:0;padding-left:1.2em}
.art-sources a{font-weight:500}
@media(max-width:980px){
  .article-grid{grid-template-columns:minmax(0,1fr)}
  .article-aside{position:static}
  .aside-card--toc{display:none}
}
@media(max-width:860px){.article-hero__inner{grid-template-columns:1fr;gap:28px}
  .article-hero__img{max-width:520px}}
@media(max-width:720px){.art-kpis{grid-template-columns:1fr 1fr}}
@media(max-width:600px){.art-net,.art-grid{grid-template-columns:1fr}
  .art-eeat{flex-direction:column;text-align:center}}

/* --- Ratgeber-Hub (/ratgeber/) ---------------------------------------- */
.rg-hero{position:relative;overflow:hidden;color:#fff;
  background:linear-gradient(150deg,var(--petrol),var(--petrol-3));padding-block:clamp(44px,6vw,80px) clamp(36px,5vw,64px)}
.rg-hero::before{content:"";position:absolute;inset:0;opacity:.35;
  background-image:linear-gradient(rgba(255,255,255,.06) 1px,transparent 1px),
    linear-gradient(90deg,rgba(255,255,255,.06) 1px,transparent 1px);
  background-size:44px 44px;mask-image:radial-gradient(circle at 50% 0%,#000,transparent 72%)}
.rg-hero .wrap{position:relative}
.rg-hero h1{color:#fff;max-width:20ch}
.rg-hero .lead{color:#c6dbe2;max-width:62ch}
.rg-hero .eyebrow{color:var(--amber)}
.rg-search{position:relative;max-width:560px;margin-top:26px}
.rg-search input{width:100%;padding:16px 20px 16px 52px;border-radius:999px;border:1px solid rgba(255,255,255,.28);
  background:rgba(255,255,255,.1);color:#fff;font:inherit;font-size:1.05rem;outline:none}
.rg-search input::placeholder{color:#9fbcc6}
.rg-search input:focus{border-color:var(--amber);background:rgba(255,255,255,.14)}
.rg-search .ic{position:absolute;left:20px;top:50%;transform:translateY(-50%);color:var(--amber);font-size:1.2rem}
.rg-nav{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px;padding:0;list-style:none}
.rg-nav a{display:inline-flex;align-items:center;gap:8px;padding:9px 16px;border-radius:999px;
  border:1px solid rgba(255,255,255,.25);color:#fff;text-decoration:none;font-family:var(--font-head);
  font-weight:600;font-size:.92rem;transition:.18s}
.rg-nav a:hover{background:var(--amber);border-color:var(--amber);color:#1b1200}
.rg-nav a b{background:rgba(255,255,255,.16);border-radius:999px;padding:1px 9px;font-size:.8rem;font-weight:700}
.rg-nav a:hover b{background:rgba(0,0,0,.12)}
.rg-section{padding-block:clamp(36px,5vw,64px);scroll-margin-top:84px}
.rg-section+.rg-section{border-top:1px solid var(--line)}
.rg-head{display:flex;align-items:flex-end;justify-content:space-between;gap:20px;margin-bottom:26px}
.rg-head h2{margin:0}
.rg-head p{margin:6px 0 0;color:var(--muted);max-width:60ch}
.rg-head .rg-count{flex:0 0 auto;font-family:var(--font-head);font-weight:700;color:var(--petrol);
  background:#fff;border:1px solid var(--line);border-radius:999px;padding:6px 14px;font-size:.88rem}
.rg-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.rg-card{display:flex;flex-direction:column;background:var(--card);border:1px solid var(--line);border-radius:var(--radius);
  overflow:hidden;text-decoration:none;color:var(--ink);transition:transform .2s,box-shadow .2s,border-color .2s}
.rg-card:hover{transform:translateY(-4px);box-shadow:var(--shadow);border-color:transparent}
.rg-card__media{aspect-ratio:16/9;overflow:hidden;background:var(--bg)}
.rg-card__media img{width:100%;height:100%;object-fit:cover;transition:transform .4s}
.rg-card:hover .rg-card__media img{transform:scale(1.04)}
/* Speicherfoto ist Hochformat: Ausschnitt etwas nach oben, damit Display und Schriftzug sichtbar bleiben */
img[src*="batteriespeicher.jpg"]{object-position:50% 28%}
img[src*="netzanschluss-gateway.jpg"]{object-position:50% 30%}
.rg-card__body{padding:18px 20px 20px;display:flex;flex-direction:column;gap:8px;flex:1}
.rg-card__tag{font-family:var(--font-head);font-weight:700;font-size:.72rem;letter-spacing:.1em;text-transform:uppercase;color:var(--amber-2)}
.rg-card h3{font-size:1.08rem;line-height:1.3;margin:0}
.rg-card p{margin:0;color:var(--muted);font-size:.95rem;line-height:1.5;
  display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.rg-card__meta{margin-top:auto;padding-top:10px;display:flex;gap:14px;font-size:.82rem;color:var(--muted)}
.rg-card__meta b{color:var(--petrol);font-weight:600}
.rg-featured{margin-top:-34px;position:relative;z-index:2}
.rg-featured .rg-grid{grid-template-columns:repeat(4,1fr)}
.rg-featured .rg-card{box-shadow:var(--shadow-sm)}
.rg-featured .rg-card__media{aspect-ratio:16/10}
.rg-empty{display:none;text-align:center;color:var(--muted);padding:40px 0}
.rg-filtering .rg-section.is-empty{display:none}
.rg-filtering .rg-featured{display:none}
.rg-filtering .rg-card.is-hidden{display:none}
.rg-filtering.rg-nothing .rg-empty{display:block}
@media(max-width:1000px){.rg-grid,.rg-featured .rg-grid{grid-template-columns:1fr 1fr}}
@media(max-width:600px){.rg-grid,.rg-featured .rg-grid{grid-template-columns:1fr}
  .rg-head{flex-direction:column;align-items:flex-start}}

/* --- Rechner (Solar + Energiegemeinschaft) ---------------------------- */
.calc{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:28px;align-items:start}
.calc .form-card{position:sticky;top:96px}
.calc .field select{width:100%;padding:13px 14px;border:1px solid var(--line);border-radius:11px;font:inherit;background:#fff}
.calc .field--row{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.calc__hint{font-size:.85rem;color:var(--muted);margin:-6px 0 0}
.calc__res{background:linear-gradient(160deg,var(--petrol),var(--petrol-3));color:#fff;border-radius:var(--radius);padding:28px;box-shadow:var(--shadow)}
.calc__res h3{color:var(--amber);margin:0 0 6px;font-size:.8rem;letter-spacing:.12em;text-transform:uppercase}
.calc__big{font-family:var(--font-head);font-weight:800;font-size:clamp(2.2rem,5vw,3.2rem);line-height:1;margin:0 0 4px}
.calc__big small{display:block;font-family:var(--font-body);font-weight:600;font-size:1rem;color:#c6dbe2;margin-top:6px}
.calc__grid{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:22px 0}
.calc__grid div{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.14);border-radius:12px;padding:12px 14px}
.calc__grid b{display:block;font-family:var(--font-head);font-size:1.25rem}
.calc__grid span{font-size:.82rem;color:#c6dbe2}
.calc__res .btn{width:100%;justify-content:center}
.calc__res .btn+.btn{margin-top:10px}
.calc__note{font-size:.82rem;color:#9fbcc6;margin:16px 0 0;line-height:1.5}
.calc__assume{margin-top:26px}
.calc__assume summary{cursor:pointer;font-weight:700;color:var(--petrol)}
.calc__assume ul{color:var(--muted);font-size:.92rem}
@media(max-width:860px){.calc{grid-template-columns:1fr}.calc .form-card{position:static}}
@media(max-width:480px){.calc__grid,.calc .field--row{grid-template-columns:1fr}}

/* --- Foerderrechner (/foerderrechner/) --------------------------------- */
.fr-set{border:0;padding:0;margin:0 0 18px;min-width:0}
.fr-set legend{font-weight:600;margin-bottom:10px;padding:0}
.fr-chips{display:flex;flex-wrap:wrap;gap:8px}
.fr-chip{position:relative;cursor:pointer}
.fr-chip input{position:absolute;inset:0;width:100%;height:100%;margin:0;opacity:0;cursor:pointer}
.fr-chip span{display:inline-flex;align-items:center;gap:8px;font-family:var(--font-head);font-weight:700;font-size:.92rem;
  padding:10px 16px;border:1.5px solid var(--line);border-radius:999px;background:#fff;color:var(--ink);
  transition:background .15s,border-color .15s,color .15s}
.fr-chip:hover span{border-color:var(--petrol)}
.fr-chip input:checked+span{background:var(--petrol);border-color:var(--petrol);color:#fff}
.fr-chip input:checked+span::before{content:"✓";color:var(--amber)}
.fr-chip input:focus-visible+span{outline:3px solid var(--amber);outline-offset:2px}
.fr-hide{display:none!important}
.calc__big--range{font-size:clamp(1.7rem,3.4vw,2.3rem);line-height:1.1}
.fr-lines{display:grid;gap:10px;margin:22px 0}
.fr-line{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.14);border-radius:12px;padding:13px 16px}
.fr-line__top{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:2px 14px}
.fr-line__top span{font-family:var(--font-head);font-weight:700;font-size:.95rem;color:#fff;min-width:0;overflow-wrap:anywhere}
.fr-line__top b{font-family:var(--font-head);font-weight:800;font-size:1.15rem;white-space:nowrap;color:#fff}
.fr-line.is-zero .fr-line__top b{color:#9fbcc6}
.fr-line p{margin:6px 0 0;font-size:.9rem;line-height:1.5;color:#c6dbe2}
.fr-st{display:inline-flex;align-items:center;gap:7px;margin-top:8px;font-family:var(--font-head);font-weight:700;
  font-size:.72rem;letter-spacing:.07em;text-transform:uppercase;color:#e4eef1}
.fr-st::before{content:"";width:8px;height:8px;border-radius:50%;background:#9aa9b0;flex:0 0 auto}
.fr-st--ok::before{background:#3ccf8e}
.fr-st--soon::before,.fr-st--check::before{background:var(--amber)}
.fr-bonus{font-size:.9rem;line-height:1.5;color:#c6dbe2;margin:-8px 0 20px}
.fr-sub{font-family:var(--font-head);font-weight:700;font-size:.74rem;letter-spacing:.1em;text-transform:uppercase;
  color:var(--amber);margin:0 0 8px}
.fr-steps{margin:0 0 22px;padding:0 0 0 20px;color:#e4eef1;font-size:.93rem;line-height:1.5}
.fr-steps li{margin-bottom:6px}
@media(max-width:480px){.calc__res{padding:22px 18px}.fr-line{padding:12px 14px}
  .fr-chip span{padding:9px 13px;font-size:.88rem}.calc .form-card{padding:22px 18px}}

/* --- Kontrast-Korrekturen (Audit 10.10.2026, alle Seiten gemessen) -------
   Regeln fuer helle Bereiche duerfen Text in dunklen Bereichen nicht einfaerben und umgekehrt. */
.dark .mediatext p{color:#c6dbe2}
.dark .mediatext .eyebrow{color:var(--amber)}
.dark .mediatext a:not(.btn),.dark .checklist a,.panel--dark a:not(.btn),.prose-panel--dark a:not(.btn),
.art-box--p a:not(.btn),.fstory a:not(.btn),.calc__res a:not(.btn){color:#ffc45c}
.dark .form-card p,.dark .form-card .form-note,.contact .form-card p,.contact .form-card .form-note{color:var(--muted)}
.dark .form-card a:not(.btn){color:var(--petrol)}
.panel--dark .form-note,.finance .form-note{color:#c6dbe2}
.ff-badge--ok{background:#15804e}

/* --- Reveal ------------------------------------------------------------- */
.eg-reveal{opacity:0;transform:translateY(22px);transition:opacity .6s ease,transform .6s ease}
.eg-reveal.eg-inview{opacity:1;transform:none}

@media(prefers-reduced-motion:reduce){
  *{animation:none!important;transition:none!important;scroll-behavior:auto!important}
  .eg-reveal{opacity:1;transform:none}
  .bar__fill{width:var(--w)!important}
}
"""

JS = r"""
/* EBZ Energie  globales Verhalten. Vanilla JS, keine Abhaengigkeiten. */
(function(){
  "use strict";

  /* Mobile-Navigation */
  var toggle = document.querySelector(".nav-toggle");
  var body = document.body;
  if(toggle){
    toggle.addEventListener("click", function(){
      var open = body.classList.toggle("nav-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    document.querySelectorAll(".nav a").forEach(function(link){
      link.addEventListener("click", function(){ body.classList.remove("nav-open"); });
    });
  }

  /* Reveal + Balken/Hub-Animation beim Scrollen */
  var revealEls = document.querySelectorAll(".eg-reveal");
  if("IntersectionObserver" in window && revealEls.length){
    var io = new IntersectionObserver(function(entries){
      entries.forEach(function(e){
        if(e.isIntersecting){ e.target.classList.add("eg-inview"); io.unobserve(e.target); }
      });
    }, {threshold:.16, rootMargin:"0px 0px -8% 0px"});
    revealEls.forEach(function(el){ io.observe(el); });
  } else {
    revealEls.forEach(function(el){ el.classList.add("eg-inview"); });
  }

  /* KPI-Zahlen hochzaehlen (nur wenn data-count gesetzt) */
  var counters = document.querySelectorAll("[data-count]");
  if("IntersectionObserver" in window && counters.length){
    var co = new IntersectionObserver(function(entries){
      entries.forEach(function(e){
        if(!e.isIntersecting) return;
        var el = e.target, target = parseFloat(el.getAttribute("data-count")),
            suffix = el.getAttribute("data-suffix") || "", dur = 1200, t0 = null;
        function step(ts){
          if(!t0) t0 = ts;
          var p = Math.min((ts - t0)/dur, 1);
          var val = Math.round(target * (0.5 - Math.cos(Math.PI*p)/2));
          el.textContent = val.toLocaleString("de-AT") + suffix;
          if(p < 1) requestAnimationFrame(step);
        }
        requestAnimationFrame(step); co.unobserve(el);
      });
    }, {threshold:.5});
    counters.forEach(function(el){ co.observe(el); });
  }

  /* Reviews-Slider: Pfeile, Autoplay (Pause bei Hover), reduced-motion-sicher */
  document.querySelectorAll(".rev-slider").forEach(function(s){
    var track = s.querySelector(".rev-track");
    if(!track) return;
    var nav = s.querySelector(".rev-nav");
    function scrollable(){ return track.scrollWidth - track.clientWidth > 4; }
    function step(){
      var card = track.querySelector(".rev-card");
      return card ? card.offsetWidth + 22 : track.clientWidth;
    }
    // Nav nur zeigen, wenn es etwas zu scrollen gibt
    function syncNav(){ if(nav) nav.style.display = scrollable() ? "flex" : "none"; }
    syncNav();
    window.addEventListener("resize", syncNav);

    var prev = s.querySelector(".rev-prev"), next = s.querySelector(".rev-next");
    if(prev) prev.addEventListener("click", function(){ track.scrollBy({left:-step(),behavior:"smooth"}); });
    if(next) next.addEventListener("click", function(){ track.scrollBy({left:step(),behavior:"smooth"}); });

    var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if(!reduce){
      var timer = null;
      function start(){ if(!timer && scrollable()) timer = setInterval(tick, 5000); }
      function stop(){ if(timer){ clearInterval(timer); timer = null; } }
      function tick(){
        if(document.hidden || !scrollable()) return;
        if(track.scrollLeft + track.clientWidth >= track.scrollWidth - 4){
          track.scrollTo({left:0, behavior:"smooth"});
        } else {
          track.scrollBy({left:step(), behavior:"smooth"});
        }
      }
      start();
      s.addEventListener("mouseenter", stop);
      s.addEventListener("mouseleave", start);
    }
  });

  /* Sticky Mobile-CTA erst nach dem Hero zeigen */
  // Ratgeber-Hub: Live-Filter ueber Titel, Beschreibung und Cluster
  var rgInput = document.querySelector(".rg-search input");
  var rgRoot = document.querySelector(".rg-root");
  if(rgInput && rgRoot){
    var cards = Array.prototype.slice.call(rgRoot.querySelectorAll(".rg-card"));
    var sections = Array.prototype.slice.call(rgRoot.querySelectorAll(".rg-section"));
    var norm = function(s){ return (s || "").toLowerCase().replace(/ä/g,"ae").replace(/ö/g,"oe").replace(/ü/g,"ue").replace(/ß/g,"ss"); };
    cards.forEach(function(c){ c.dataset.q = norm(c.textContent); });
    var apply = function(){
      var q = norm(rgInput.value.trim());
      if(!q){ rgRoot.classList.remove("rg-filtering","rg-nothing"); cards.forEach(function(c){ c.classList.remove("is-hidden"); }); sections.forEach(function(s){ s.classList.remove("is-empty"); }); return; }
      rgRoot.classList.add("rg-filtering");
      var words = q.split(/\s+/), any = false;
      cards.forEach(function(c){
        var hit = words.every(function(w){ return c.dataset.q.indexOf(w) !== -1; });
        c.classList.toggle("is-hidden", !hit); if(hit) any = true;
      });
      sections.forEach(function(s){ s.classList.toggle("is-empty", !s.querySelector(".rg-card:not(.is-hidden)")); });
      rgRoot.classList.toggle("rg-nothing", !any);
    };
    rgInput.addEventListener("input", apply);
  }

  // Rechner-Ergebnis ins Kontaktformular uebernehmen (?anliegen=...)
  try {
    var pre = new URLSearchParams(location.search).get("anliegen");
    var msgEl = document.querySelector("form.js-contact [name=msg]");
    if(pre && msgEl && !msgEl.value){ msgEl.value = pre + "\n\n"; }
  } catch(e){}

  // Klick auf "Jetzt anmelden" (EBZ-Energiegemeinschaft, externe Plattform): Google-Ads-Ereignis nur mit Einwilligung.
  // Fuer eine eigene Conversion-Aktion window.EBZ_EG_CONVERSION (send_to) setzen, sonst nur Ereignis "eg_anmeldung".
  document.addEventListener("click", function(e){
    var l = e.target.closest ? e.target.closest('a[data-track="eg-anmeldung"]') : null;
    if(!l) return;
    var ok = false; try { ok = localStorage.getItem("ebz_consent") === "granted"; } catch(err){}
    if(!ok || typeof gtag !== "function") return;
    gtag("event", "eg_anmeldung", {link_url: l.href, page_path: location.pathname});
    if(window.EBZ_EG_CONVERSION){ gtag("event", "conversion", {send_to: window.EBZ_EG_CONVERSION}); }
  });

  // Cookie-Banner + Google Ads (Consent Mode v2, Basis-Modus: gtag.js laedt erst nach Zustimmung)
  (function(){
    var box = document.getElementById("cookie"), KEY = "ebz_consent", loaded = false;
    function get(){ try { return localStorage.getItem(KEY); } catch(e){ return null; } }
    function put(v){ try { localStorage.setItem(KEY, v); } catch(e){} }
    function loadAds(){
      if(loaded || !window.EBZ_ADS_ID) return; loaded = true;
      var s = document.createElement("script"); s.async = true;
      s.src = "https://www.googletagmanager.com/gtag/js?id=" + window.EBZ_ADS_ID;
      document.head.appendChild(s);
    }
    function apply(v){
      if(v === "granted" && !loaded){
        gtag("consent", "update", {ad_storage:"granted", ad_user_data:"granted", ad_personalization:"granted"});
        gtag("js", new Date());
        gtag("config", window.EBZ_ADS_ID);
        if(window.EBZ_CONVERSION){ gtag("event", "conversion", {send_to: window.EBZ_CONVERSION}); } // nur auf /danke/
        loadAds();
      }
    }
    function open(){ if(box){ box.hidden = false; } }
    var v = get();
    if(v){ apply(v); } else { open(); }
    document.querySelectorAll(".js-cookie").forEach(function(b){
      b.addEventListener("click", function(){
        var c = b.getAttribute("data-choice"), was = get(); put(c); box.hidden = true;
        if(c === "granted"){ apply(c); }
        else if(was === "granted"){ location.reload(); } // Widerruf: Seite ohne Google-Skript neu laden
      });
    });
    document.querySelectorAll(".js-cookie-settings").forEach(function(l){
      l.addEventListener("click", function(e){ e.preventDefault(); open(); });
    });
  })();

  // Kontaktformular: JSON-POST an den Webhook, Fallback mailto
  document.querySelectorAll("form.js-contact").forEach(function(form){
    var msg = form.querySelector(".form-msg");
    function show(kind, html){ msg.hidden = false; msg.className = "form-msg form-msg--" + kind; msg.innerHTML = html; }
    form._ebzStart = Date.now();
    form.addEventListener("submit", function(ev){
      ev.preventDefault();
      var req = ["name","email","tel","plz"], ok = true, plzBad = false, telBad = false, baseBad = false;
      req.forEach(function(n){ var el = form.querySelector('[name="'+n+'"]'); if(!el) return;
        var v = el.value.trim();
        var bad = !v || (n==="email" && v.indexOf("@")<0) || (n==="plz" && !/^[1-9][0-9]{3}$/.test(v))
          || (n==="tel" && (v.replace(/\D/g, "").length < 6 || /[^0-9+()\/.\s-]/.test(v)));
        if(n==="plz" && bad) plzBad = true;
        if(n==="tel" && bad) telBad = true;
        if((n==="name" || n==="email") && bad) baseBad = true;
        el.classList.toggle("is-invalid", bad); if(bad) ok = false; });
      form.querySelectorAll(".is-invalid").forEach(function(el){ el.addEventListener("input", function(){ el.classList.remove("is-invalid"); }, {once: true}); });
      var consent = form.querySelector('[name="datenschutz"]');
      if(consent && !consent.checked){ ok = false; show("err", "Bitte bestätigen Sie die Datenschutzerklärung."); }
      if(!ok){ if(!consent || consent.checked) show("err", baseBad ? "Bitte Name und eine gültige E-Mail-Adresse angeben." : telBad ? "Bitte eine Telefonnummer angeben, unter der wir Sie erreichen (z. B. 0650 123 45 67)." : plzBad ? "Bitte eine österreichische Postleitzahl angeben (4 Ziffern, z. B. 9500)." : "Bitte Name und eine gültige E-Mail-Adresse angeben."); return; }
      var data = {};
      new FormData(form).forEach(function(v, k){ if(k !== "ebz_hp") data[k] = v; });
      // Lockfeld: nie still verwerfen (Autofill kann es fuellen), sondern als "website" an Make; Make sortiert es als Spam-Verdacht aus
      var hp = form.querySelector('[name="ebz_hp"]'); data.website = hp ? hp.value : "";
      data.seite = location.href; data.zeit = new Date().toISOString();
      // Spamschutz: Make prueft beides (Pruefwert nur ueber dieses Skript, Ausfuellzeit in Sekunden)
      data.k = "ebz-form-2026"; data.t = Math.round((Date.now() - (form._ebzStart || Date.now())) / 1000);
      msg.hidden = true; form.classList.add("is-sending");
      fetch(form.action, {method:"POST", headers:{"Content-Type":"application/json"}, body: JSON.stringify(data)})
        .then(function(r){ if(!r.ok) throw new Error(r.status); return r.text(); })
        .then(function(){ form.classList.remove("is-sending"); form.reset();
          show("ok", "Danke! Ihre Anfrage ist bei uns in Villach angekommen. Wir melden uns innerhalb eines Werktags.");
          var thanks = form.querySelector(".js-thanks");
          if(thanks){ setTimeout(function(){ location.href = thanks.href; }, 400); } })
        .catch(function(){ form.classList.remove("is-sending");
          var mail = form.getAttribute("data-mailto");
          var body = encodeURIComponent("Name: "+(data.name||"")+"\nE-Mail: "+(data.email||"")+"\nTelefon: "+(data.tel||"")+"\nPLZ/Ort: "+(data.plz||"")+"\n\n"+(data.msg||""));
          show("err", "Das Formular konnte gerade nicht gesendet werden. Bitte rufen Sie uns an oder <a href=\"mailto:"+mail+"?subject=Beratungsanfrage&body="+body+"\">senden Sie Ihre Anfrage per E-Mail</a>."); });
    });
  });

  var sticky = document.querySelector(".sticky-cta");
  var hero = document.querySelector(".hero");
  if(sticky && hero && "IntersectionObserver" in window){
    var so = new IntersectionObserver(function(entries){
      sticky.style.transform = entries[0].isIntersecting ? "translateY(120%)" : "translateY(0)";
    }, {threshold:0});
    so.observe(hero);
  }
})();
"""


def write_assets():
    import os
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    css_path = os.path.join(root, "out", "assets", "css", "styles.css")
    js_path = os.path.join(root, "out", "assets", "js", "main.js")
    os.makedirs(os.path.dirname(css_path), exist_ok=True)
    os.makedirs(os.path.dirname(js_path), exist_ok=True)
    # Schriften selbst gehostet (build/static/fonts/fonts.css), relative URLs: styles.css liegt in /assets/css/,
    # so funktioniert es auch im Unterverzeichnis-Deploy der Vorschau.
    fonts_css = ""
    fonts_src = os.path.join(root, "build", "static", "fonts", "fonts.css")
    if os.path.exists(fonts_src):
        with open(fonts_src, encoding="utf-8") as f:
            fonts_css = f.read().replace("url(/assets/fonts/", "url(../fonts/").strip() + "\n"
    from chatbot import CHATBOT_CSS, CHATBOT_JS
    from common import CHATBOT_URL
    with open(css_path, "w", encoding="utf-8") as f:
        f.write(fonts_css + CSS.strip() + "\n" + CHATBOT_CSS.strip() + "\n")
    with open(js_path, "w", encoding="utf-8") as f:
        f.write(JS.strip() + "\n")
    with open(os.path.join(os.path.dirname(js_path), "chatbot.js"), "w", encoding="utf-8") as f:
        f.write(CHATBOT_JS.strip().replace("__CHATBOT_URL__", CHATBOT_URL) + "\n")
    print("[OK ] assets/js/chatbot.js")
    print("[OK ] assets/css/styles.css")
    print("[OK ] assets/js/main.js")
