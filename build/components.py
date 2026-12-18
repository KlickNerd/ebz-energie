"""Wiederverwendbare Sektions-Komponenten (Design-System der Uebergabe).

Jede Funktion gibt fertiges HTML einer Sektion zurueck. Icons sind Unicode,
keine Icon-Fonts, keine Emojis. Reveal ueber Klasse 'eg-reveal'.
"""

import html as _html
import re

from common import FORM_ENDPOINT, NAP, CLAIMS, AUTHOR, AUTHOR_ROLE, IMG, a, href, tel_link, EBZ_EG, eg_anmelden


def hero(eyebrow, h1, lead, badges, img, img_alt, float_num=None, float_label=None,
         cta_primary=("kontakt", "Kostenlose Beratung"), cta_secondary=("solarrechner", "Solarrechner")):
    badge_html = "".join(
        f'<span class="hero__badge"><b>{b0}</b> {b1}</span>' for b0, b1 in badges
    )
    floater = ""
    if float_num:
        floater = (f'<div class="hero__float"><span aria-hidden="true">★</span>'
                   f'<span><b>{float_num}</b><small>{float_label}</small></span></div>')
    return f"""
  <section class="hero">
    <div class="hero__inner">
      <div class="hero__copy eg-reveal">
        <p class="eyebrow">{eyebrow}</p>
        <h1>{h1}</h1>
        <p class="lead">{lead}</p>
        <div class="hero__badges">{badge_html}</div>
        <div class="hero__cta">
          {a(cta_primary[0], cta_primary[1], cls='btn btn--primary btn--lg')}
          {a(cta_secondary[0], cta_secondary[1], cls='btn btn--light btn--lg')}
        </div>
      </div>
      <div class="hero__media eg-reveal">
        <img src="{img}" alt="{img_alt}" width="720" height="540" fetchpriority="high">
        {floater}
      </div>
    </div>
  </section>"""


def page_hero(eyebrow, h1, lead, cta=("kontakt", "Kostenlose Beratung"), cta2=None):
    """Schlanker, zentrierter Seiten-Hero fuer Unterseiten (dunkel)."""
    btns = a(cta[0], cta[1], cls="btn btn--primary btn--lg")
    if cta2:
        btns += a(cta2[0], cta2[1], cls="btn btn--light btn--lg")
    return f"""
  <section class="page-hero">
    <div class="page-hero__inner eg-reveal">
      <p class="eyebrow">{eyebrow}</p>
      <h1>{h1}</h1>
      <p class="lead">{lead}</p>
      <div class="page-hero__cta">{btns}</div>
    </div>
  </section>"""


def kpis(items):
    """items: Liste aus (zahl, label). Zahl kann '300+' o. reine Zahl mit data-count sein."""
    cells = ""
    for value, label in items:
        cells += f'<div class="kpi eg-reveal"><b>{value}</b><span>{label}</span></div>'
    return f'<section class="kpis"><div class="kpis__grid">{cells}</div></section>'


def _hub_svg():
    """Hub-Diagramm: EBZ im Zentrum, sechs Bausteine im Orbit.

    Glow um das Zentrum, feiner Orbit-Ring und fließende Energie-Linien
    (CSS-Animation ueber .hub-spoke, wird bei prefers-reduced-motion pausiert).
    """
    import math
    cx, cy, R = 220, 220, 150
    node_r, center_r = 44, 58
    # angle_deg, label, icon  (im Uhrzeigersinn ab oben)
    defs = [(-90, "Sonne", "☀"), (-30, "Speicher", "▮"),
            (30, "Wärme", "♨"), (90, "E-Auto", "⌂"),
            (150, "Netz", "⇄"), (210, "Steuerung", "⚙")]
    nodes = []
    for ang, label, ic in defs:
        rad = math.radians(ang)
        nodes.append((cx + R * math.cos(rad), cy + R * math.sin(rad), label, ic))

    spokes = "".join(
        f'<line class="hub-spoke" x1="{cx}" y1="{cy}" x2="{x:.0f}" y2="{y:.0f}"/>'
        for x, y, _, _ in nodes
    )
    dots = ""
    for x, y, label, ic in nodes:
        dots += (
            f'<g class="hub-node">'
            f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{node_r}" fill="url(#hubNode)" '
            f'stroke="rgba(245,166,35,.55)" stroke-width="1.5"/>'
            f'<text x="{x:.0f}" y="{y-6:.0f}" text-anchor="middle" font-size="24" fill="#f5a623">{ic}</text>'
            f'<text x="{x:.0f}" y="{y+18:.0f}" text-anchor="middle" font-size="13" '
            f'font-family="Sora,sans-serif" font-weight="600" fill="#dcebf0">{label}</text></g>')

    return f"""<svg viewBox="0 0 440 440" role="img" aria-label="EBZ Energie als Zentrum Ihrer Energieversorgung mit Photovoltaik, Speicher, Waerme, E-Auto, Netz und Steuerung">
      <defs>
        <radialGradient id="hubCenter" cx="50%" cy="42%" r="65%">
          <stop offset="0%" stop-color="#ffc555"/>
          <stop offset="100%" stop-color="#f5a623"/>
        </radialGradient>
        <radialGradient id="hubNode" cx="50%" cy="35%" r="75%">
          <stop offset="0%" stop-color="#12586f"/>
          <stop offset="100%" stop-color="#0a3a4d"/>
        </radialGradient>
        <filter id="hubGlow" x="-60%" y="-60%" width="220%" height="220%">
          <feGaussianBlur stdDeviation="12" result="b"/>
          <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
        </filter>
      </defs>
      <circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="rgba(255,255,255,.12)" stroke-width="1.5"/>
      {spokes}
      <circle class="hub-pulse" cx="{cx}" cy="{cy}" r="{center_r}" fill="none"
        stroke="rgba(245,166,35,.5)" stroke-width="2"/>
      {dots}
      <circle cx="{cx}" cy="{cy}" r="{center_r}" fill="url(#hubCenter)" filter="url(#hubGlow)"/>
      <text x="{cx}" y="{cy-6}" text-anchor="middle" font-size="22" font-weight="800"
        font-family="Sora,sans-serif" fill="#0a3a4d">EBZ</text>
      <text x="{cx}" y="{cy+16}" text-anchor="middle" font-size="12" font-weight="600"
        font-family="Sora,sans-serif" fill="#0a3a4d">Energie</text>
    </svg>"""


def hub_section(eyebrow, h2, lead, points):
    """points: Liste aus (icon, text)."""
    li = "".join(f'<li><span class="ic" aria-hidden="true">{ic}</span><span>{t}</span></li>'
                 for ic, t in points)
    return f"""
  <section class="section dark">
    <div class="wrap">
      <div class="hub">
        <div class="eg-reveal">{_hub_svg()}</div>
        <div class="eg-reveal">
          <p class="eyebrow">{eyebrow}</p>
          <h2>{h2}</h2>
          <p class="lead">{lead}</p>
          <ul class="hub__list">{li}</ul>
        </div>
      </div>
    </div>
  </section>"""


def problem_compare(eyebrow, h2, intro, bars, aside=None):
    """bars: Liste aus (label, prozent, 'bad'|'good', wert_text).

    aside (optional): (titel, [(icon, fett, text), ...]) rendert rechts eine
    dunkle Karte, damit die Sektion ausgewogen wirkt (Zweispalter).
    """
    rows = ""
    for label, pct, kind, val in bars:
        rows += (f'<div class="bar eg-reveal"><div class="bar__top"><span>{label}</span>'
                 f'<span>{val}</span></div>'
                 f'<div class="bar__track"><div class="bar__fill bar__fill--{kind}" '
                 f'style="--w:{pct}%"></div></div></div>')
    left = (f'<div class="eg-reveal"><p class="eyebrow">{eyebrow}</p><h2>{h2}</h2>'
            f'<p class="lead">{intro}</p><div class="compare">{rows}</div></div>')

    if aside:
        title, items = aside
        li = "".join(
            f'<li><span class="ic" aria-hidden="true">{ic}</span>'
            f'<span><b>{b}</b><span>{t}</span></span></li>'
            for ic, b, t in items
        )
        aside_html = (f'<div class="compare-aside eg-reveal"><h3>{title}</h3>'
                      f'<ul class="flowlist">{li}</ul></div>')
        inner = f'<div class="compare-grid">{left}{aside_html}</div>'
    else:
        inner = left

    return f"""
  <section class="section">
    <div class="wrap">{inner}</div>
  </section>"""


def cards_section(eyebrow, h2, intro, cards, with_media=False):
    """cards: Liste aus dicts mit keys: ic|img, title, text, link_key, link_text, alt."""
    items = ""
    for c in cards:
        if with_media and c.get("img"):
            media = f'<img class="card__media" src="{c["img"]}" alt="{c.get("alt","")}" loading="lazy" width="400" height="250">'
            head = ""
        else:
            media = ""
            head = f'<div class="card__ic" aria-hidden="true">{c.get("ic","◇")}</div>'
        link = ""
        if c.get("link_key"):
            link = a(c["link_key"], c.get("link_text", "Mehr erfahren") + ' <span aria-hidden="true">→</span>', cls="card__link")
        items += f"""
        <article class="card eg-reveal">{media}
          <div class="card__body">{head}
            <h3>{c['title']}</h3>
            <p>{c['text']}</p>
            {link}
          </div>
        </article>"""
    return f"""
  <section class="section">
    <div class="wrap">
      <p class="eyebrow center eg-reveal">{eyebrow}</p>
      <h2 class="center eg-reveal">{h2}</h2>
      <p class="lead center eg-reveal" style="max-width:70ch;margin-inline:auto">{intro}</p>
      <div class="cards" style="margin-top:36px">{items}</div>
    </div>
  </section>"""


def split_section(left, right):
    """left/right: dicts mit keys title, items (Liste), dark(bool), note(optional)."""
    def panel(p):
        cls = "panel panel--dark" if p.get("dark") else "panel"
        li = "".join(f"<li>{x}</li>" for x in p["items"])
        note = f'<p class="form-note" style="margin-top:16px">{p["note"]}</p>' if p.get("note") else ""
        return (f'<div class="{cls} eg-reveal"><h3>{p["title"]}</h3>'
                f'<ul class="checklist">{li}</ul>{note}</div>')
    return f"""
  <section class="section">
    <div class="wrap">
      <div class="split">{panel(left)}{panel(right)}</div>
    </div>
  </section>"""


def vorlauf_infografik():
    """Infografik Waermepumpe im Altbau: drei Vorlauftemperatur-Bereiche als HTML (lesbar fuer Google/LLMs)."""
    radiator = ('<svg viewBox="0 0 48 48" aria-hidden="true"><g fill="#f5a623">'
                '<rect x="9" y="11" width="5" height="26" rx="2.5"/><rect x="17" y="11" width="5" height="26" rx="2.5"/>'
                '<rect x="25" y="11" width="5" height="26" rx="2.5"/><rect x="33" y="11" width="5" height="26" rx="2.5"/></g>'
                '<rect x="7" y="33" width="34" height="3" rx="1.5" fill="#f5a623" opacity=".6"/></svg>')
    cols = [
        ("ok", "30 bis 35&nbsp;°C", "Fußbodenheizung"),
        ("ok", "50 bis 55&nbsp;°C", "Wärmepumpe effizient"),
        ("hi", "60 bis 70&nbsp;°C", "Klassische Heizkörper"),
    ]
    cells = "".join(f'<div class="vlt__col vlt__col--{k}"><span class="vlt__temp">{t}</span>'
                    f'<span class="vlt__dot" aria-hidden="true"></span><span class="vlt__lab">{lab}</span></div>'
                    for k, t, lab in cols)
    return f"""<figure class="vlt" aria-label="Infografik: Vorlauftemperatur bei der Wärmepumpe im Altbau">
            <div class="vlt__head">
              <div><span class="vlt__badge">Ratgeber Altbau</span>
                <p class="vlt__title">Wärmepumpe im Altbau?</p>
                <p class="vlt__sub">Entscheidend ist die Vorlauftemperatur.</p></div>
              <span class="vlt__ic">{_PV_ICONS["house"]}</span>
            </div>
            <div class="vlt__scale">
              <p class="vlt__scale-t">Drei Temperaturbereiche auf einen Blick</p>
              <p class="vlt__scale-s">Niedrigere Vorlauftemperatur heißt meist effizienterer Betrieb</p>
              <div class="vlt__cols">{cells}</div>
              <p class="vlt__tip"><span aria-hidden="true">✓</span>Große Altbau-Heizkörper sind oft überdimensioniert. Das senkt die nötige Vorlauftemperatur.</p>
            </div>
            <figcaption class="vlt__note"><span class="vlt__note-ic">{radiator}</span>
              <span><strong>Kein automatischer Ausschluss für Altbauten</strong>
              Reichen die Heizkörper bei 50 bis 55&nbsp;°C nicht aus, genügt oft der Tausch einzelner Heizkörper.</span></figcaption>
          </figure>"""


# Icons der PV-Infografik (dekorativ, aria-hidden). Farben = Tokens petrol/amber.
_PV_ICONS = {
    "sun": ('<svg viewBox="0 0 64 64" aria-hidden="true">'
            '<g stroke="#f5a623" stroke-width="3" stroke-linecap="round">'
            '<line x1="19" y1="4" x2="19" y2="10"/><line x1="7" y1="9" x2="11" y2="13"/>'
            '<line x1="31" y1="9" x2="27" y2="13"/><line x1="4" y1="21" x2="10" y2="21"/></g>'
            '<circle cx="19" cy="21" r="8" fill="#f5a623"/>'
            '<g transform="rotate(-8 40 44)"><rect x="26" y="33" width="31" height="23" rx="2" fill="#0e4d64"/>'
            '<g stroke="#2c6e86" stroke-width="1.5"><line x1="36.3" y1="33" x2="36.3" y2="56"/>'
            '<line x1="46.6" y1="33" x2="46.6" y2="56"/><line x1="26" y1="40.6" x2="57" y2="40.6"/>'
            '<line x1="26" y1="48.3" x2="57" y2="48.3"/></g></g></svg>'),
    "inv": ('<svg viewBox="0 0 64 64" aria-hidden="true">'
            '<rect x="12" y="12" width="40" height="40" rx="9" fill="none" stroke="#0e4d64" stroke-width="3"/>'
            '<path d="M19 34 q6.5 -13 13 0 t13 0" fill="none" stroke="#0e4d64" stroke-width="3" stroke-linecap="round"/>'
            '<line x1="19" y1="42" x2="45" y2="42" stroke="#0e4d64" stroke-width="3" stroke-linecap="round"/></svg>'),
    "house": ('<svg viewBox="0 0 64 64" aria-hidden="true">'
              '<path d="M11 31 L32 13 L53 31" fill="none" stroke="#0e4d64" stroke-width="3" stroke-linejoin="round"/>'
              '<path d="M16 28 V51 H48 V28" fill="none" stroke="#0e4d64" stroke-width="3" stroke-linejoin="round"/>'
              '<rect x="34" y="37" width="9" height="14" fill="#f5a623"/>'
              '<rect x="22" y="37" width="8" height="8" fill="#9fbcc6"/></svg>'),
    "flash": ('<svg viewBox="0 0 64 64" aria-hidden="true">'
              '<rect x="15" y="12" width="34" height="40" rx="9" fill="#fff5e2" stroke="#f5a623" stroke-width="3"/>'
              '<path d="M35 17 L24 37 H31.5 L29 47 L41 29 H33.5 Z" fill="#f5a623"/></svg>'),
    "clock": ('<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="20" fill="#f5a623"/>'
              '<g stroke="#0a3a4d" stroke-width="3" stroke-linecap="round"><line x1="24" y1="24" x2="24" y2="13"/>'
              '<line x1="24" y1="24" x2="31" y2="28"/></g></svg>'),
}

_PV_STEPS = [
    ("sun", "Solarmodule", "erzeugen Gleichstrom"),
    ("inv", "Wechselrichter", "macht Wechselstrom"),
    ("house", "Haus oder Betrieb", "verbraucht den Strom"),
    ("flash", "Überschuss", "speichern oder einspeisen"),
]

_PV_ARIA = ("Solarmodule erzeugen Gleichstrom, der Wechselrichter macht Wechselstrom, "
            "Haus oder Betrieb verbraucht den Strom, Ueberschuss wird gespeichert oder eingespeist.")


def _pv_steps(with_arrows=True):
    arrow = '<div class="pvflow__arrow" aria-hidden="true">→</div>' if with_arrows else ""
    parts = []
    for n, (ic, title, sub) in enumerate(_PV_STEPS, 1):
        parts.append(f'<div class="pvflow__step"><div class="pvflow__icon">{_PV_ICONS[ic]}</div>'
                     f'<div class="pvflow__num" aria-hidden="true">{n}</div>'
                     f'<h3>{title}</h3><p>{sub}</p></div>')
    return arrow.join(parts)


def _pv_note(title, text):
    return (f'<div class="pvflow__note"><span class="ic" aria-hidden="true">{_PV_ICONS["clock"]}</span>'
            f'<div><h4>{title}</h4><p>{text}</p></div></div>')


def pv_flow(eyebrow, h2, note_title, note_text, signature="EBZ Energie · Photovoltaik einfach erklärt"):
    """Infografik 'Von der Sonne zur Steckdose' als eigenstaendige Karte (4 in einer Reihe)."""
    return f"""
  <section class="section">
    <div class="wrap">
      <div class="pvflow-card eg-reveal">
        <p class="eyebrow">{eyebrow}</p>
        <h2 style="margin-bottom:6px">{h2}</h2>
        <div class="pvflow" role="img" aria-label="{h2}: {_PV_ARIA}">{_pv_steps(True)}</div>
        {_pv_note(note_title, note_text)}
        <p class="pvflow__sig">{signature}</p>
      </div>
    </div>
  </section>"""


def pv_explainer(eyebrow, h2, paragraphs, note_title, note_text, flow_title="Von der Sonne zur Steckdose"):
    """Definition + Infografik in EINER kompakten Sektion: Text links, 2x2-Kacheln rechts."""
    ps = "".join(f"<p>{p}</p>" for p in paragraphs)
    return f"""
  <section class="section" style="background:#fff;border-block:1px solid var(--line)">
    <div class="wrap">
      <div class="explainer">
        <div class="explainer__text eg-reveal">
          <p class="eyebrow">{eyebrow}</p>
          <h2>{h2}</h2>
          {ps}
        </div>
        <div class="explainer__visual eg-reveal">
          <p class="explainer__label">{flow_title}</p>
          <div class="pvflow" role="img" aria-label="{flow_title}: {_PV_ARIA}">{_pv_steps(False)}</div>
          {_pv_note(note_title, note_text)}
        </div>
      </div>
    </div>
  </section>"""


def text_block(eyebrow, h2, paragraphs, max_w="70ch"):
    """Kurzer, zentrierter Textabschnitt (z. B. Definition), gut fuer GEO/Snippets."""
    ps = "".join(f'<p class="lead">{p}</p>' for p in paragraphs)
    return f"""
  <section class="section--tight section">
    <div class="wrap" style="max-width:820px;text-align:center">
      <p class="eyebrow eg-reveal">{eyebrow}</p>
      <h2 class="eg-reveal">{h2}</h2>
      <div class="eg-reveal" style="max-width:{max_w};margin-inline:auto">{ps}</div>
    </div>
  </section>"""


def audience_split(eyebrow, h2, intro, left, right):
    """Zielgruppen-Weiche Eigenheim/Gewerbe. left/right: dict img, alt, title, bullets, cta."""
    def card(c):
        li = "".join(f"<li>{b}</li>" for b in c["bullets"])
        cta = a(c["cta"][0], c["cta"][1], cls="btn btn--primary")
        return (f'<article class="aud-card eg-reveal">'
                f'<img class="aud-card__media" src="{c["img"]}" alt="{c["alt"]}" loading="lazy" width="560" height="350">'
                f'<div class="aud-card__body"><h3>{c["title"]}</h3>'
                f'<ul class="checklist">{li}</ul>{cta}</div></article>')
    return f"""
  <section class="section">
    <div class="wrap">
      <p class="eyebrow center eg-reveal">{eyebrow}</p>
      <h2 class="center eg-reveal">{h2}</h2>
      <p class="lead center eg-reveal" style="max-width:66ch;margin-inline:auto">{intro}</p>
      <div class="audience" style="margin-top:36px">{card(left)}{card(right)}</div>
    </div>
  </section>"""


def media_text(eyebrow, h2, paragraphs, img, alt, bullets=None, reverse=False,
               cta=None, dark=False, anchor=None, media=None):
    """Bild-Text-Block (alternierend). paragraphs: Liste aus HTML-Absaetzen.
    media: optionales HTML (z. B. Infografik) statt des Bildes; img/alt werden dann ignoriert."""
    rev = " mediatext--reverse" if reverse else ""
    ps = "".join(f"<p>{p}</p>" for p in paragraphs)
    checklist = ""
    if bullets:
        checklist = '<ul class="checklist">' + "".join(f"<li>{b}</li>" for b in bullets) + "</ul>"
    cta_html = ""
    if cta:
        cta_html = '<div class="hero__cta" style="margin-top:22px">' + a(cta[0], cta[1], cls="btn btn--primary") + "</div>"
    sec_cls = "section dark" if dark else "section"
    anchor_attr = f' id="{anchor}"' if anchor else ""
    return f"""
  <section class="{sec_cls}"{anchor_attr}>
    <div class="wrap">
      <div class="mediatext{rev}">
        <div class="mediatext__media eg-reveal">
          {media or f'<img src="{img}" alt="{alt}" loading="lazy" width="620" height="465">'}
        </div>
        <div class="eg-reveal">
          <p class="eyebrow">{eyebrow}</p>
          <h2>{h2}</h2>
          {ps}{checklist}{cta_html}
        </div>
      </div>
    </div>
  </section>"""


def price_cards(eyebrow, h2, intro, items, note):
    """items: Liste aus dicts mit keys size, price, price_sub, features (Liste)."""
    cards = ""
    for it in items:
        feats = "".join(f"<li>{x}</li>" for x in it["features"])
        cards += (f'<div class="price-card eg-reveal"><span class="price-card__size">{it["size"]}</span>'
                  f'<span class="price-card__price">{it["price"]}<small>{it["price_sub"]}</small></span>'
                  f'<ul>{feats}</ul></div>')
    return f"""
  <section class="section" style="background:#fff;border-block:1px solid var(--line)">
    <div class="wrap">
      <p class="eyebrow center eg-reveal">{eyebrow}</p>
      <h2 class="center eg-reveal">{h2}</h2>
      <p class="lead center eg-reveal" style="max-width:70ch;margin-inline:auto">{intro}</p>
      <div class="cards" style="margin-top:36px">{cards}</div>
      <p class="form-note center eg-reveal" style="margin-top:22px">{note}</p>
    </div>
  </section>"""


_REF_LINKS = None


def _ref_link(img):
    """Projektseite zu einem Referenzbild: jedes Bild, das in genau einem Projekt aus
    pages/referenz_projekte.py vorkommt, verlinkt auf /referenzen/<slug>/."""
    global _REF_LINKS
    if _REF_LINKS is None:
        import importlib.util
        import os
        spec = importlib.util.spec_from_file_location(
            "_ref_projekte_links", os.path.join(os.path.dirname(__file__), "pages", "referenz_projekte.py"))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        seen = {}

        def walk(v, slug):
            if isinstance(v, str) and v.startswith("/assets/img/"):
                seen.setdefault(v, set()).add(slug)
            elif isinstance(v, dict):
                for x in v.values():
                    walk(x, slug)
            elif isinstance(v, (list, tuple)):
                for x in v:
                    walk(x, slug)
        for p in mod.PROJEKTE:
            walk(p, p["slug"])
        _REF_LINKS = {im: f"/referenzen/{next(iter(s))}/" for im, s in seen.items() if len(s) == 1}
    return _REF_LINKS.get(img)


def reference_cards(eyebrow, h2, intro, items):
    """Referenzprojekte mit Zahlen. items: dict img, alt, title, specs, result, result_sub, optional href.

    Bild und Zahlen muessen zum selben Projekt gehoeren (CLAUDE.md). Ohne href wird die Projektseite
    ueber das Bild ermittelt (_ref_link); gibt es eine, ist die ganze Karte klickbar.
    """
    cards = ""
    for it in items:
        title = it["title"]
        m = re.search(r'<a [^>]*href="([^"]+)"', title)
        if m:  # Titel bringt schon einen Link mit: dessen Ziel nehmen, Tags entfernen (keine verschachtelten Links)
            title = re.sub(r"</?a\b[^>]*>", "", title)
        href = it.get("href") or (m.group(1) if m else None) or _ref_link(it["img"])
        title = f'<a class="card__stretch" href="{href}">{title}</a>' if href else title
        more = '<span class="card__link" aria-hidden="true">Zum Projekt <span>→</span></span>' if href else ""
        cards += f"""
        <article class="card{' card--link' if href else ''} eg-reveal">
          <img class="card__media" src="{it['img']}" alt="{it['alt']}" loading="lazy" width="400" height="250">
          <div class="card__body">
            <h3>{title}</h3>
            <p class="card__specs">{it['specs']}</p>
            <p class="card__result">{it['result']}<small>{it['result_sub']}</small></p>
            {more}
          </div>
        </article>"""
    cta = a("referenzen", 'Alle Referenzen ansehen <span aria-hidden="true">→</span>', cls="btn btn--ghost")
    return f"""
  <section class="section">
    <div class="wrap">
      <p class="eyebrow center eg-reveal">{eyebrow}</p>
      <h2 class="center eg-reveal">{h2}</h2>
      <p class="lead center eg-reveal" style="max-width:70ch;margin-inline:auto">{intro}</p>
      <div class="cards" style="margin-top:36px">{cards}</div>
      <div class="center eg-reveal" style="margin-top:28px">{cta}</div>
    </div>
  </section>"""


def regions_section(eyebrow, h2, intro, kaernten, steiermark, note=None):
    """Einzugsgebiet: zwei Panels mit Ortslisten."""
    def col(title, orte):
        li = "".join(f"<li>{o}</li>" for o in orte)
        return f'<div class="panel eg-reveal"><h3>{title}</h3><ul class="regions">{li}</ul></div>'
    n = f'<p class="form-note center eg-reveal" style="margin-top:22px">{note}</p>' if note else ""
    return f"""
  <section class="section">
    <div class="wrap">
      <p class="eyebrow center eg-reveal">{eyebrow}</p>
      <h2 class="center eg-reveal">{h2}</h2>
      <p class="lead center eg-reveal" style="max-width:70ch;margin-inline:auto">{intro}</p>
      <div class="split" style="margin-top:32px">{col('Kärnten', kaernten)}{col('Steiermark', steiermark)}</div>
      {n}
    </div>
  </section>"""


def steps_section(eyebrow, h2, steps):
    """steps: Liste aus (title, text, zeit)."""
    items = ""
    for title, text, zeit in steps:
        z = f'<span class="step__t">{zeit}</span>' if zeit else ""
        items += (f'<div class="step eg-reveal"><div class="step__n" aria-hidden="true"></div>'
                  f'<h3>{title}</h3><p>{text}</p>{z}</div>')
    return f"""
  <section class="section" style="background:#fff;border-block:1px solid var(--line)">
    <div class="wrap">
      <p class="eyebrow center eg-reveal">{eyebrow}</p>
      <h2 class="center eg-reveal">{h2}</h2>
      <div class="steps" style="margin-top:36px">{items}</div>
    </div>
  </section>"""


def why_section(eyebrow, h2, items):
    """items: Liste aus (icon, title, text)."""
    cells = ""
    for ic, title, text in items:
        cells += (f'<div class="why__item eg-reveal"><div class="why__ic" aria-hidden="true">{ic}</div>'
                  f'<div><h3>{title}</h3><p>{text}</p></div></div>')
    return f"""
  <section class="section">
    <div class="wrap">
      <p class="eyebrow center eg-reveal">{eyebrow}</p>
      <h2 class="center eg-reveal">{h2}</h2>
      <div class="why" style="margin-top:36px">{cells}</div>
    </div>
  </section>"""


def reviews_block(quotes):
    """quotes: Liste aus (text, name). Google 4,9."""
    cards = "".join(
        f'<div class="review eg-reveal"><div class="stars" aria-hidden="true">★★★★★</div>'
        f'<p>„{t}“</p><div class="review__by">{n}</div></div>'
        for t, n in quotes
    )
    return f"""
  <section class="section" style="background:#fff;border-block:1px solid var(--line)">
    <div class="wrap">
      <div class="reviews__head eg-reveal">
        <span class="stars" aria-hidden="true">★★★★★</span>
        <strong style="font-family:var(--font-head);font-size:1.2rem">{NAP['rating']} von 5</strong>
        <span style="color:var(--muted)">auf Google, aus echten Kundenbewertungen</span>
      </div>
      <h2 class="center eg-reveal">Das sagen unsere Kundinnen und Kunden</h2>
      <div class="reviews__grid">{cards}</div>
    </div>
  </section>"""


def prose_panels(eyebrow, h2, panels):
    """Mission/Vision o.ae. als Prosa-Panels. panels: (icon, title, [absaetze], dark)."""
    cards = ""
    for ic, title, paras, dark in panels:
        cls = "prose-panel prose-panel--dark" if dark else "prose-panel"
        ps = "".join(f"<p>{p}</p>" for p in paras)
        cards += (f'<div class="{cls} eg-reveal"><div class="ic" aria-hidden="true">{ic}</div>'
                  f'<h3>{title}</h3>{ps}</div>')
    return f"""
  <section class="section">
    <div class="wrap">
      <p class="eyebrow center eg-reveal">{eyebrow}</p>
      <h2 class="center eg-reveal">{h2}</h2>
      <div class="prose-panels" style="margin-top:32px">{cards}</div>
    </div>
  </section>"""


def facts_panel(eyebrow, h2, intro, rows, actions=None):
    """EBZ auf einen Blick: konkrete Fakten fuer EEAT. rows: (label, value_html)."""
    items = "".join(f"<div><dt>{lbl}</dt><dd>{val}</dd></div>" for lbl, val in rows)
    act = ""
    if actions:
        act = ('<div class="facts-actions">'
               + "".join(f'<a class="btn btn--ghost" href="{href_}"{ext}>{lbl}</a>'
                         for lbl, href_, ext in actions)
               + "</div>")
    return f"""
  <section class="section" style="background:#fff;border-block:1px solid var(--line)">
    <div class="wrap" style="max-width:920px">
      <p class="eyebrow center eg-reveal">{eyebrow}</p>
      <h2 class="center eg-reveal">{h2}</h2>
      <p class="lead center eg-reveal" style="max-width:64ch;margin-inline:auto">{intro}</p>
      <dl class="facts eg-reveal" style="margin-top:32px">{items}</dl>
      {act}
    </div>
  </section>"""


def gallery(eyebrow, h2, intro, items):
    """Bildergalerie fuer Einblicke (Team + Projekte). items: (img, alt, caption)."""
    tiles = "".join(
        f'<figure class="eg-reveal"><img src="{img}" alt="{alt}" loading="lazy" '
        f'width="480" height="360"><figcaption>{cap}</figcaption></figure>'
        for img, alt, cap in items
    )
    return f"""
  <section class="section">
    <div class="wrap">
      <p class="eyebrow center eg-reveal">{eyebrow}</p>
      <h2 class="center eg-reveal">{h2}</h2>
      <p class="lead center eg-reveal" style="max-width:66ch;margin-inline:auto">{intro}</p>
      <div class="gallery" style="margin-top:36px">{tiles}</div>
    </div>
  </section>"""


def reviews_slider(reviews, rating="4,9", count=None):
    """Slider mit echten Google-Rezensionen (4 und 5 Sterne).

    reviews: Liste aus dicts mit author, rating, text, optional date.
    Wird zur Build-Zeit aus build/data/reviews.json befuellt.
    """
    cards = ""
    for r in reviews:
        stars = "★" * int(round(r.get("rating", 5)))
        author = _html.escape(r.get("author", "Google Nutzer"))
        text = _html.escape(r.get("text", ""))
        initial = (author.strip()[:1] or "G").upper()
        date = f'<small>{_html.escape(r["date"])}</small>' if r.get("date") else ""
        cards += (
            f'<article class="rev-card">'
            f'<div class="stars" aria-hidden="true">{stars}</div>'
            f'<p>„{text}“</p>'
            f'<div class="rev-meta"><span class="rev-avatar" aria-hidden="true">{initial}</span>'
            f'<span class="rev-by">{author}{date}'
            f'<span class="rev-g">★ Google Rezension</span></span></div>'
            f'</article>'
        )
    count_txt = f"aus {count} Bewertungen" if count else "aus echten Kundenbewertungen"
    return f"""
  <section class="section" style="background:#fff;border-block:1px solid var(--line)">
    <div class="wrap">
      <div class="reviews__head eg-reveal">
        <span class="stars" aria-hidden="true">★★★★★</span>
        <strong style="font-family:var(--font-head);font-size:1.2rem">{rating} von 5</strong>
        <span class="rev-count">auf Google, {count_txt}</span>
      </div>
      <h2 class="center eg-reveal">Das sagen unsere Kundinnen und Kunden</h2>
      <div class="rev-slider eg-reveal">
        <div class="rev-track">{cards}</div>
        <div class="rev-nav">
          <button class="rev-btn rev-prev" type="button" aria-label="Vorherige Bewertungen">‹</button>
          <button class="rev-btn rev-next" type="button" aria-label="Weitere Bewertungen">›</button>
        </div>
      </div>
    </div>
  </section>"""


def image_banner(img, alt, link_key="kontakt", link_label="Kostenlose Beratung sichern"):
    """Branded Creative als klickbares Banner (Bild vollstaendig sichtbar, nicht beschnitten)."""
    return f"""
  <section class="section--tight section">
    <div class="wrap">
      <div class="imgbanner eg-reveal">
        <a href="{href(link_key)}" aria-label="{link_label}">
          <img src="{img}" alt="{alt}" loading="lazy" width="1536" height="1024">
        </a>
        <div class="center" style="margin-top:22px">
          {a(link_key, link_label, cls='btn btn--primary btn--lg')}
        </div>
      </div>
    </div>
  </section>"""


def about_section(eyebrow, h2, paragraphs, values, quote, badge=None,
                  img=None, img_alt="", cta=("ueber_uns", "Mehr über uns")):
    """Ausfuehrlicher Ueber-uns-Block (Teambild, Story, Werte, Gruender-Zitat, CTA).

    paragraphs: Liste HTML-Absaetze. values: Liste (icon, text). quote: (text, author, role).
    badge: (zahl, label) fuer das schwebende Badge am Bild. Verlinkt auf die Ueber-uns-Seite.
    """
    ps = "".join(f"<p>{p}</p>" for p in paragraphs)
    vals = "".join(
        f'<li><span class="ic" aria-hidden="true">{ic}</span><span>{t}</span></li>'
        for ic, t in values
    )
    badge_html = ""
    if badge:
        badge_html = (f'<div class="about-media__badge"><span aria-hidden="true">★</span>'
                      f'<span><b>{badge[0]}</b><small>{badge[1]}</small></span></div>')
    q_text, q_author, q_role = quote
    q_img = f'<img src="{IMG["mario"]}" alt="{q_author}, {q_role}" loading="lazy" width="62" height="62">'
    return f"""
  <section class="section about">
    <div class="wrap">
      <div class="about-grid">
        <div class="about-media eg-reveal">
          <img src="{img or IMG['team_quer']}" alt="{img_alt}" loading="lazy" width="620" height="465">
          {badge_html}
        </div>
        <div class="eg-reveal">
          <p class="eyebrow">{eyebrow}</p>
          <h2>{h2}</h2>
          {ps}
          <ul class="about-values">{vals}</ul>
          <div class="about-quote">
            {q_img}
            <div>
              <blockquote>„{q_text}“</blockquote>
              <cite>{q_author}<small>{q_role}</small></cite>
            </div>
          </div>
          <div class="hero__cta" style="margin-top:24px">
            {a(cta[0], cta[1], cls='btn btn--primary')}
          </div>
        </div>
      </div>
    </div>
  </section>"""


def founder_story(eyebrow, h2, paragraphs, quote, name, role, badge=None,
                  cta=("kontakt", "Persönlich beraten lassen")):
    """Warmer Gruender-Block mit Geschichte: Portrait links, Story + Zitat rechts."""
    ps = "".join(f"<p>{p}</p>" for p in paragraphs)
    badge_html = (f'<span class="fstory__badge"><span aria-hidden="true">⌂</span>{badge}</span>'
                  if badge else "")
    return f"""
  <section class="section">
    <div class="wrap">
      <div class="fstory eg-reveal">
        <div class="fstory__media">
          <img src="{IMG['mario']}" alt="{name}, {role}" loading="lazy" width="800" height="750">
          {badge_html}
        </div>
        <div class="fstory__text">
          <p class="eyebrow">{eyebrow}</p>
          <h2>{h2}</h2>
          {ps}
          <blockquote>„{quote}“</blockquote>
          <cite>{name}<small>{role}</small></cite>
          <div class="hero__cta" style="margin-top:22px">{a(cta[0], cta[1], cls='btn btn--primary')}</div>
        </div>
      </div>
    </div>
  </section>"""


def founder_block(quote, img=None):
    """img: optional anderes Mario-Foto (Standard: Freisteller)."""
    return f"""
  <section class="section">
    <div class="wrap">
      <div class="founder eg-reveal">
        <img src="{img or IMG['mario']}" alt="{AUTHOR}, {AUTHOR_ROLE}" width="220" height="220" loading="lazy"{' style="object-fit:cover;object-position:50% 20%"' if img else ''}>
        <div>
          <blockquote>„{quote}“</blockquote>
          <cite>{AUTHOR}<small>{AUTHOR_ROLE}</small></cite>
        </div>
      </div>
    </div>
  </section>"""


def finance_band():
    return f"""
  <section class="section">
    <div class="wrap">
      <div class="finance eg-reveal">
        <div>
          <p class="eyebrow">Faire Finanzierung</p>
          <h2>Ihre Anlage gehört Ihnen ab dem ersten Tag</h2>
          <p class="lead">Sie finanzieren Ihre Photovoltaikanlage bequem in monatlichen Raten
          und bleiben trotzdem von Beginn an Eigentümer. Volle Förderung für Privatpersonen,
          0 € Anzahlung, fixe Rate über die gesamte Laufzeit und kein Grundbucheintrag.</p>
          <div class="hero__cta">{a('finanzierung', 'Finanzierung ansehen', cls='btn btn--primary')}</div>
        </div>
        <div class="finance__price">
          <span style="color:#c6dbe2">Komplettanlage inklusive Speicher</span>
          <b>ab 147 €</b>
          <span style="color:#c6dbe2">pro Monat*</span>
          <p class="form-note" style="margin-top:14px">*Beispielkonditionen,
          abhängig von Anlagengröße und Laufzeit.</p>
        </div>
      </div>
    </div>
  </section>"""


def eg_band():
    """Dunkles Band zur EBZ-Energiegemeinschaft (Startseite): zwei Zielgruppen, drei Preise, Anmeldelink."""
    B, E, SV = EBZ_EG["bezug_str"], EBZ_EG["einsp_str"], EBZ_EG["service_str"]
    return f"""
  <section class="section" id="energiegemeinschaft">
    <div class="wrap">
      <div class="egband eg-reveal">
        <div>
          <p class="eyebrow">Neu: die {EBZ_EG['name']}</p>
          <h2>Strom aus der Region teilen, mit oder ohne eigene <span style="white-space:nowrap">PV-Anlage</span></h2>
          <p class="lead">EBZ Energie betreibt eine eigene Erneuerbare-Energie-Gemeinschaft. Die Anmeldung läuft
          online über energyfamily, Ihr Stromliefervertrag bleibt bestehen.</p>
          <div class="egband__who">
            <div><b>Ohne eigene PV-Anlage</b><span>Sie beziehen Strom aus der Region für {B} ct netto je kWh. Im
            Nahbereich sinkt zusätzlich das Netzentgelt.</span></div>
            <div><b>Mit PV-Anlage</b><span>Sie geben Ihren Überschuss für {E} ct netto je kWh weiter, zum fixen
            Preis statt zum monatlich schwankenden OeMAG-Marktpreis.</span></div>
          </div>
          <div class="hero__cta">{eg_anmelden("Jetzt online anmelden", cls="btn btn--primary")}
            {a('eg_privat', 'Konditionen und Rechenbeispiel', cls='btn btn--light')}</div>
        </div>
        <div class="egband__side">
        <figure class="egband__mario">
          <img src="{IMG['mario']}" alt="{AUTHOR}, {AUTHOR_ROLE}" width="800" height="750" loading="lazy">
        </figure>
        <div class="egband__prices">
          <p class="egband__name"><b>{AUTHOR}</b><span>{AUTHOR_ROLE}</span></p>
          <div><b>{B} ct</b><span>Strombezug je kWh</span></div>
          <div><b>{E} ct</b><span>Vergütung je eingespeister kWh</span></div>
          <div><b>{SV} ct</b><span>Servicegebühr je gehandelter kWh</span></div>
          <p class="form-note">Netto exkl. Steuern und Abgaben, Stand {EBZ_EG['stand']}. Ob Ihr Zählpunkt im
          Nahbereich liegt und der Netzentgelt-Rabatt gilt, prüft der Netzbetreiber bei der Anmeldung.</p>
        </div>
        </div>
      </div>
    </div>
  </section>"""


def contact_section(headline, sub, form_note="Wir melden uns innerhalb eines Werktags.", page_label=""):
    """Kontaktsektion mit funktionierendem Formular (JSON-POST an FORM_ENDPOINT, siehe main.js)."""
    return f"""
  <section class="section contact" id="beratung">
    <div class="wrap">
      <div class="contact__grid">
        <div class="eg-reveal">
          <p class="eyebrow">Kostenlose Erstberatung</p>
          <h2>{headline}</h2>
          <p class="lead">{sub}</p>
          <ul class="contact__facts">
            <li><span class="ic" aria-hidden="true">☎</span> {tel_link()}</li>
            <li><span class="ic" aria-hidden="true">✉</span> <a href="mailto:{NAP['email']}">{NAP['email']}</a></li>
            <li><span class="ic" aria-hidden="true">⌂</span> {NAP['street']}, {NAP['zip']} {NAP['city']}</li>
            <li><span class="ic" aria-hidden="true">◷</span> {NAP['hours']}</li>
          </ul>
        </div>
        <form class="form-card eg-reveal js-contact" action="{FORM_ENDPOINT}" method="post" novalidate
              data-mailto="{NAP['email']}">
          <input type="hidden" name="quelle" value="{page_label}">
          <input type="text" name="ebz_hp" tabindex="-1" autocomplete="one-time-code" aria-hidden="true"
                 style="position:absolute;left:-9999px;opacity:0;height:0">
          <div class="field">
            <label for="name">Name</label>
            <input id="name" name="name" type="text" autocomplete="name" required>
          </div>
          <div class="field">
            <label for="email">E-Mail</label>
            <input id="email" name="email" type="email" autocomplete="email" required>
          </div>
          <div class="field">
            <label for="tel">Telefon</label>
            <input id="tel" name="tel" type="tel" inputmode="tel" autocomplete="tel" required
                   placeholder="z. B. 0650 123 45 67">
          </div>
          <div class="field">
            <label for="plz">Postleitzahl</label>
            <input id="plz" name="plz" type="text" inputmode="numeric" autocomplete="postal-code" required
                   maxlength="4" pattern="[1-9][0-9]{{3}}" placeholder="z. B. 9500">
          </div>
          <div class="field">
            <label for="msg">Ihr Anliegen</label>
            <textarea id="msg" name="msg" rows="4" placeholder="z. B. Einfamilienhaus, 4 Personen, Interesse an PV mit Speicher"></textarea>
          </div>
          <label class="consent"><input type="checkbox" name="datenschutz" required>
            <span>Ich habe die {a('datenschutz', 'Datenschutzerklärung')} gelesen und stimme der Verarbeitung meiner Daten zur Bearbeitung der Anfrage zu.</span></label>
          <button class="btn btn--primary btn--lg" type="submit" style="width:100%">Beratung anfragen</button>
          <p class="form-note">{form_note}</p>
          <p class="form-msg" role="status" aria-live="polite" hidden></p>
          <a class="js-thanks" href="/danke/" hidden tabindex="-1" aria-hidden="true"></a>
        </form>
      </div>
    </div>
  </section>"""


def faq_section(items):
    """items: Liste aus (frage, antwort_html)."""
    accs = "".join(
        f'<details class="acc eg-reveal"><summary>{q}</summary>'
        f'<div class="acc__body">{a_}</div></details>'
        for q, a_ in items
    )
    return f"""
  <section class="section" style="background:#fff;border-block:1px solid var(--line)">
    <div class="wrap">
      <h2 class="center eg-reveal">Häufige Fragen</h2>
      <div class="faq" style="margin-top:32px">{accs}</div>
    </div>
  </section>"""


def linkgrid_section(h2, links):
    """links: Liste aus (key_or_path, text)."""
    cells = "".join(
        f'<a href="{href(k)}">{t} <span aria-hidden="true">→</span></a>' for k, t in links
    )
    return f"""
  <section class="section--tight section">
    <div class="wrap">
      <h2 class="center eg-reveal" style="margin-bottom:28px">{h2}</h2>
      <div class="linkgrid">{cells}</div>
    </div>
  </section>"""


def finalcta(h2, text, cta=("kontakt", "Kostenlose Beratung"),
             eyebrow="Kostenlose Erstberatung", trust=None):
    if trust is None:
        trust = [
            (f"{NAP['rating']} auf Google", True),
            ("300+ Projekte", False),
            ("Kostenlos und unverbindlich", False),
            ("Antwort in einem Werktag", False),
        ]
    _star, _check = "★", "✓"
    trust_html = "".join(
        f'<li><span class="s" aria-hidden="true">{_star if star else _check}</span>{t}</li>'
        for t, star in trust
    )
    return f"""
  <section class="section">
    <div class="wrap">
      <div class="cta-band eg-reveal">
        <div class="cta-band__inner">
          <p class="eyebrow">{eyebrow}</p>
          <h2>{h2}</h2>
          <p class="lead">{text}</p>
          <div class="cta-band__btns">
            {a(cta[0], cta[1], cls='btn btn--primary btn--lg')}
            {tel_link(cls='btn btn--light btn--lg', label='☎ ' + NAP['phone_display'])}
          </div>
          <ul class="cta-band__trust">{trust_html}</ul>
        </div>
      </div>
    </div>
  </section>"""
