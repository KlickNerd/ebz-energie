"""Rechner-Seiten: /solarrechner/ (PV-Rechner) und /energiegemeinschaft-rechner/.

Reine Browser-Rechner (Vanilla JS, keine Datenuebertragung). Alle Annahmen sind Richtwerte aus
freigegebenen Fakten bzw. den Ratgebern und stehen sichtbar auf der Seite (Methodik-Tabelle), die
Beispieltabellen werden zur Build-Zeit mit derselben Rechenlogik erzeugt (Python-Spiegel der JS-Formeln).
Ergebnis fuehrt immer in die kostenlose Beratung (Kontakt mit Vorbelegung).

OeMAG-Marktpreis: Rechenwert bleibt September 2026 = 10,168 ct (build/seo/_fakten_2026-10.md); Juli 2026
6,146 ct und Oktober 2026 14,874 ct (aktueller Wert, Stand November 2026) nur als Verlaufswerte im Text.
Bewusst NICHT auf 14,874 umgestellt (19.11.2026): Die Rechner setzen einen Monatswert als Jahreswert an; mit dem
Oktober-Hoechstwert wuerde der EG-Rechner bei den Default-Werten einen negativen Gesamtvorteil zeigen und der
PV-Rechner die Einspeisung um rund 46 % zu hoch bewerten. Entscheidung offen (siehe Bericht).
ElWG (Faktenliste, Abschnitt "VERBINDLICH AB 20.11.2026"): Der EG-Rechner bildet die EEG ab (Rabatt 2026 nur EEG,
BEG/P2P/EVA voraussichtlich ab 1.1.2027, netzuebergreifend voraussichtlich ab April 2027); nur Texte angepasst,
Rechenlogik unveraendert.
EBZ-Energiegemeinschaft (30.11.2026): Vorgaben sind jetzt die echten Konditionen aus common.EBZ_EG (EEG, Bezug und
Verguetung 9,90 ct netto, Servicegebuehr 1,40 ct je bezogener bzw. gehandelter kWh). Kein Monatsbeitrag mehr; die
Servicegebuehr wird konservativ auf zugeordneten Bezug UND zugeordnete Einspeisung gerechnet (Annahme, Kunde fragen).
Abgaben (Faktenliste, Abschnitt "Elektrizitaetsabgabe und Erneuerbaren-Foerderbeitrag", 20.11.2026): Der EG-Rechner rechnet
mit Stand 2027: Elektrizitaetsabgabe wieder Normalsatz 1,5 ct (2026 befristet 0,1 ct Haushalte, 0,82 ct Unternehmen),
Erneuerbaren-Foerderbeitrag 2027 laut Bundesregierung ausgesetzt (FOERDERBEITRAG = 0). Beispielzahlen neu gerechnet.
Netzrabatte 57/28/64 % = geltende SNE-VO bis Ende 2026; E-Control-Entwurf 2027: 49 % lokal, 22 % bzw. 58 % regional.
SEO/GEO-Briefings: build/seo/solarrechner.{json,md} (Primaer "pv rechner
oesterreich") und build/seo/eg_rechner.{json,md} (Primaer "energiegemeinschaft rechner").
Alter Slug /ebz-solarrechner/ -> 301 auf /solarrechner/ (build/redirects.txt).
"""

from common import IMG, NAP, FINANZIERUNG as F, AUTHOR, AUTHOR_ROLE, EBZ_EG, faq_jsonld, u, a, href, write_page, eg_anmelden
from layout import page
import components as C

OEMAG = 10.168          # ct/kWh, OeMAG-Marktpreis Photovoltaik September 2026
OEMAG_STR = "10,168"
OEMAG_JULI_STR = "6,146"
OEMAG_OKT_STR = "14,874"   # aktueller Monatswert (Stand November 2026), nur Text, nicht Rechenwert
ERTRAG_KWP = 1000       # kWh je kWp und Jahr, Rechenwert Kaernten/Steiermark
M2_KWP = 5.5            # m2 Dachflaeche je kWp
NETZ_NE7 = 8.7          # ct/kWh Netznutzung 8 + Netzverlust 0,7, Netzebene 7 (Richtwerte Ratgeber Netzkosten)
E_ABGABE = 1.5          # ct/kWh Elektrizitaetsabgabe, entfaellt in der EEG; Normalsatz ab 2027 (2026 befristet 0,1 ct Haushalte, 0,82 ct Unternehmen)
FOERDERBEITRAG = 0.0    # ct/kWh Erneuerbaren-Foerderbeitrag: 2027 laut Bundesregierung ausgesetzt (BMF 15.11.2026), daher 0
EG_EINSP = EBZ_EG["einsp"]     # ct/kWh netto, Verguetung EBZ-Energiegemeinschaft (9,90)
EG_BEZUG = EBZ_EG["bezug"]     # ct/kWh netto, Bezug EBZ-Energiegemeinschaft (9,90)
SERVICE = EBZ_EG["service"]    # ct/kWh netto, Servicegebuehr je ueber die EG bezogener bzw. gehandelter kWh (1,40)
LIEFERANT = 17.0        # ct/kWh Beispiel Energiepreis Lieferant*
RABATT = {"lokal": 0.57, "regional": 0.28, "ne45": 0.64, "at": 0.0}
KTN_PAUSCHALE = 3000    # EUR Landespauschale Kaernten PV ab 5 kWp mit neuem Speicher ab 5 kWh (2026)


def _eur(v):
    return f"{round(v):,} €".replace(",", ".")


def _ct(v):
    return f"{v:g}".replace(".", ",")


def _kwh(v):
    return f"{round(v):,} kWh".replace(",", ".")


def _table(headers, rows, note=""):
    th = "".join(f"<th>{h}</th>" for h in headers)
    trs = "".join(
        "<tr>" + "".join(f'<td class="{"hl" if i == 0 else ""}">{c}</td>' for i, c in enumerate(r)) + "</tr>"
        for r in rows
    )
    note_html = f'<p class="form-note center eg-reveal" style="margin-top:18px">{note}</p>' if note else ""
    return (f'<div class="art-tablewrap eg-reveal" style="margin-top:32px">'
            f'<table class="art-table"><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>{note_html}')


def _table_section(eyebrow, h2, intro, headers, rows, note="", anchor="", white=True):
    anchor_attr = f' id="{anchor}"' if anchor else ""
    style = ' style="background:#fff;border-block:1px solid var(--line)"' if white else ""
    return f"""
  <section class="section"{anchor_attr}{style}>
    <div class="wrap">
      <p class="eyebrow center eg-reveal">{eyebrow}</p>
      <h2 class="center eg-reveal">{h2}</h2>
      <p class="lead center eg-reveal" style="max-width:72ch;margin-inline:auto">{intro}</p>
      {_table(headers, rows, note)}
    </div>
  </section>"""


def _calc_section(title, intro, form_html, result_html, assumptions, script):
    li = "".join(f"<li>{x}</li>" for x in assumptions)
    return f"""
  <section class="section" id="rechner">
    <div class="wrap">
      <p class="eyebrow center eg-reveal">Rechner · kostenlos, ohne Anmeldung</p>
      <h2 class="center eg-reveal">{title}</h2>
      <p class="lead center eg-reveal" style="max-width:66ch;margin-inline:auto">{intro}</p>
      <div class="calc" style="margin-top:36px">
        <form class="form-card eg-reveal js-calc" onsubmit="return false">{form_html}</form>
        <div>
          <div class="calc__res eg-reveal">{result_html}</div>
          <details class="calc__assume"><summary>Annahmen und Richtwerte*</summary><ul>{li}</ul></details>
        </div>
      </div>
    </div>
  </section>
  <script>{script}</script>"""


# --- Solarrechner / PV-Rechner ------------------------------------------------

AUSRICHTUNG = {"sued": 1.0, "ostwest": 0.9, "einseitig": 0.85}


def solar_calc(verbrauch, gewerbe=False, speicher=True, preis_ct=28.0, ausrichtung="sued"):
    """Python-Spiegel der JS-Logik (fuer die Beispieltabelle)."""
    verbrauch = max(1000, min(60000, verbrauch))
    preis = max(10, min(60, preis_ct)) / 100
    kwp = max(5, min(30, round(verbrauch / 1000 * 2) / 2))
    ertrag = kwp * ERTRAG_KWP * AUSRICHTUNG[ausrichtung]
    quote = (0.8 if gewerbe else 0.7) if speicher else (0.5 if gewerbe else 0.3)
    eigen = min(ertrag * quote, verbrauch * (0.8 if speicher else 0.45))
    einsp = ertrag - eigen
    ersparnis = eigen * preis + einsp * OEMAG / 100
    kwh_sp = kwp if speicher else 0
    inv_min = kwp * (1500 if speicher else 1000)
    inv_max = kwp * (2200 if speicher else 1500)
    inv_mid = (inv_min + inv_max) / 2
    # Bundeszuschuss (EAG) fuer 2026 abgeschlossen: nicht mehr abgezogen. Eingerechnet als getrennte Zeile nur die
    # Kaerntner Landespauschale (Neuanlage ab 5 kWp mit neuem Speicher ab 5 kWh), siehe _fakten_2026-10.md.
    foerd_ktn = KTN_PAUSCHALE if (speicher and kwp >= 5 and kwh_sp >= 5) else 0
    amort = inv_mid / max(ersparnis, 1)
    amort_ktn = (inv_mid - foerd_ktn) / max(ersparnis, 1) if foerd_ktn else None
    rate = inv_mid / 25000 * 164
    return dict(kwp=kwp, ertrag=ertrag, eigen=eigen, einsp=einsp, quote=eigen / ertrag, autark=eigen / verbrauch,
                ersparnis=ersparnis, inv_min=inv_min, inv_max=inv_max, foerd_ktn=foerd_ktn, amort=amort,
                amort_ktn=amort_ktn, rate=rate, flaeche=kwp * M2_KWP)


SOLAR_FORM = """
  <div class="field"><label for="s-verbrauch">Jahresstromverbrauch (kWh)</label>
    <input id="s-verbrauch" type="number" min="1000" max="60000" step="100" value="4500" inputmode="numeric">
    <p class="calc__hint">Steht auf Ihrer Jahresabrechnung. 4-Personen-Haushalt: rund 4.500 kWh, mit Wärmepumpe oder E-Auto deutlich mehr.</p></div>
  <div class="field field--row">
    <div><label for="s-typ">Gebäude</label>
      <select id="s-typ"><option value="efh">Eigenheim</option><option value="gewerbe">Betrieb (Verbrauch tagsüber)</option></select></div>
    <div><label for="s-ausrichtung">Dachausrichtung</label>
      <select id="s-ausrichtung"><option value="sued">Süd (auch Südost, Südwest)</option><option value="ostwest">Ost-West</option><option value="einseitig">Nur Ost oder nur West</option></select></div>
  </div>
  <div class="field"><label for="s-speicher">Batteriespeicher</label>
    <select id="s-speicher"><option value="1">Ja, mit Speicher</option><option value="0">Nein, ohne Speicher</option></select></div>
  <div class="field"><label for="s-preis">Ihr Strompreis (ct/kWh)</label>
    <input id="s-preis" type="number" min="10" max="60" step="0.5" value="28" inputmode="decimal">
    <p class="calc__hint">Österreich-Durchschnitt rund 28 ct je kWh inklusive Netz und Abgaben (E-Control).</p></div>
  <div class="field"><label for="s-oemag">OeMAG-Marktpreis für die Einspeisung (ct/kWh)</label>
    <input id="s-oemag" type="number" min="0" max="40" step="0.001" value="__OEMAG__" inputmode="decimal">
    <p class="calc__hint">Vorgabe: __OEMAG_STR__ ct (September 2026). Der Wert schwankt monatlich, 2026 zwischen __JULI__ ct (Juli) und __OKT__ ct (Oktober). Aktuell auf oem-ag.at.</p></div>
  <p class="form-note">Der PV-Rechner läuft nur in Ihrem Browser, es werden keine Daten übertragen. Kostenlos, ohne Anmeldung.</p>
""".replace("__OEMAG__", str(OEMAG)).replace("__OEMAG_STR__", OEMAG_STR).replace("__JULI__", OEMAG_JULI_STR).replace("__OKT__", OEMAG_OKT_STR)

SOLAR_RESULT = f"""
  <h3>Ihr Richtwert</h3>
  <p class="calc__big"><span id="s-ersparnis">0 €</span><small>Stromkosten-Ersparnis pro Jahr*</small></p>
  <div class="calc__grid">
    <div><b id="s-kwp">0 kWp</b><span>empfohlene Anlagengröße</span></div>
    <div><b id="s-flaeche">0 m²</b><span>benötigte Dachfläche*</span></div>
    <div><b id="s-ertrag">0 kWh</b><span>Jahresertrag*</span></div>
    <div><b id="s-quote">0 %</b><span>Eigenverbrauchsquote*</span></div>
    <div><b id="s-autark">0 %</b><span>Autarkiegrad (weniger Netzstrom)</span></div>
    <div><b id="s-invest">0 €</b><span>Richtpreis vor Förderung*</span></div>
    <div><b id="s-amort">0 Jahre</b><span>Amortisation ohne Förderung*</span></div>
    <div><b id="s-foerder">0 Jahre</b><span>Amortisation mit Landespauschale Kärnten (3.000 €, nur mit Speicher)*</span></div>
    <div><b id="s-rate">0 €</b><span>Finanzierung pro Monat*</span></div>
    <div><b id="s-einsp">0 €</b><span>Einspeisung zum OeMAG-Marktpreis*</span></div>
  </div>
  <a class="btn btn--primary btn--lg" id="s-cta" href="/kontakt/">Dieses Ergebnis kostenlos prüfen lassen</a>
  <a class="btn btn--light" href="/finanzierung/">Finanzierung ansehen</a>
  <p class="calc__note">*Richtwerte, kein Angebot. Ihr Projektbericht mit 3D-Belegplan und Statikreport zeigt die echten Zahlen für Ihr Dach.</p>
"""

SOLAR_ASSUMPTIONS = [
    "Jahresertrag rund 1.000 kWh je kWp in Kärnten und der Steiermark bei Südausrichtung (Richtwert 950 bis 1.100), Ost-West minus 10 %, nur Ost oder nur West minus 15 %.",
    "Anlagengröße: etwa 1 kWp je 1.000 kWh Jahresverbrauch, mindestens 5 kWp, höchstens 30 kWp. Dachfläche rund 5,5 m² je kWp.",
    "Eigenverbrauchsquote: ohne Speicher rund 30 % (Betrieb 50 %), mit Speicher bis zu 70 % (Betrieb 80 %). Mehr geht nur mit Energiemanagement.",
    f"Einspeisung des Überschusses zum OeMAG-Marktpreis, im Rechner änderbar. Vorgabe {OEMAG_STR} ct je kWh (September 2026); Juli 2026: {OEMAG_JULI_STR} ct, Oktober 2026: {OEMAG_OKT_STR} ct, der Wert schwankt monatlich (oem-ag.at).",
    "Richtpreis: 10 kWp mit Speicher rund 15.000 bis 22.000 € vor Förderung, ohne Speicher rund 10.000 bis 15.000 €; linear skaliert.",
    "Förderung: Der Investitionszuschuss des Bundes für PV und Speicher ist für 2026 abgeschlossen und wird nicht abgezogen. Getrennt ausgewiesen ist die Landespauschale Kärnten von 3.000 € (Neuanlage ab 5 kWp mit neuem Speicher ab 5 kWh). Ab 2027 plant der Bund laut BMWET eine Systemförderung für Speicher mit intelligenter Steuerung, Höhe offen.",
    "Finanzierung: fixe Rate über 25 Jahre, Richtwert aus den Beispielen des Finanzierungspartners (ab 102 € für 15.000 €, ab 164 € für 25.000 €), linear skaliert. Rate abhängig von Angebot und Laufzeit.",
    "Strompreissteigerungen, Wartung und Modulalterung sind nicht eingerechnet.",
]

SOLAR_JS = r"""
(function(){
  var OEMAG0=__OEMAG__, M2=__M2__, KTN=__KTN__, AUS={sued:1,ostwest:0.9,einseitig:0.85};
  var $=function(id){return document.getElementById(id);};
  var eur=function(v){return Math.round(v).toLocaleString("de-DE")+" €";};
  var kwh=function(v){return Math.round(v).toLocaleString("de-DE")+" kWh";};
  function calc(){
    var verbrauch=Math.max(1000,Math.min(60000,+$("s-verbrauch").value||4500));
    var gewerbe=$("s-typ").value==="gewerbe", speicher=$("s-speicher").value==="1";
    var aus=AUS[$("s-ausrichtung").value]||1;
    var preis=Math.max(10,Math.min(60,+$("s-preis").value||28))/100;
    var oe=$("s-oemag"), OEMAG=oe&&oe.value!==""?Math.max(0,Math.min(40,+oe.value||0)):OEMAG0;
    var kwp=Math.max(5,Math.min(30,Math.round(verbrauch/1000*2)/2));
    var ertrag=kwp*1000*aus;
    var quote=speicher?(gewerbe?0.8:0.7):(gewerbe?0.5:0.3);
    var eigen=Math.min(ertrag*quote, verbrauch*(speicher?0.8:0.45));
    var einsp=ertrag-eigen;
    var ersparnis=eigen*preis+einsp*OEMAG/100;
    var kwhSp=speicher?kwp:0;
    var invMin=kwp*(speicher?1500:1000), invMax=kwp*(speicher?2200:1500), invMid=(invMin+invMax)/2;
    var foerdKtn=(speicher&&kwp>=5&&kwhSp>=5)?KTN:0;
    var amort=invMid/Math.max(ersparnis,1);
    var amortKtn=foerdKtn?(invMid-foerdKtn)/Math.max(ersparnis,1):null;
    var rate=invMid/25000*164;
    var jahre=function(v){return (Math.round(v*10)/10).toLocaleString("de-DE")+" Jahre";};
    $("s-ersparnis").textContent=eur(ersparnis);
    $("s-kwp").textContent=kwp.toLocaleString("de-DE")+" kWp";
    $("s-flaeche").textContent="rund "+Math.round(kwp*M2)+" m²";
    $("s-ertrag").textContent=kwh(ertrag);
    $("s-quote").textContent=Math.round(eigen/ertrag*100)+" %";
    $("s-autark").textContent=Math.round(eigen/verbrauch*100)+" %";
    $("s-invest").textContent=eur(invMin)+" bis "+eur(invMax);
    $("s-foerder").textContent=amortKtn===null?"nur mit Speicher":jahre(amortKtn);
    $("s-amort").textContent=jahre(amort);
    $("s-rate").textContent="ab "+eur(rate);
    $("s-einsp").textContent=eur(einsp*OEMAG/100)+" ("+kwh(einsp)+")";
    var cta=$("s-cta"); var base=cta.getAttribute("href").split("?")[0];
    cta.setAttribute("href", base+"?anliegen="+encodeURIComponent("PV-Rechner: "+verbrauch+" kWh, "+kwp+" kWp"+(speicher?" mit Speicher":" ohne Speicher")+", Richtwert "+Math.round(ersparnis)+" €/Jahr"));
  }
  ["s-verbrauch","s-typ","s-ausrichtung","s-speicher","s-preis","s-oemag"].forEach(function(id){ var el=$(id); if(el){ el.addEventListener("input",calc); el.addEventListener("change",calc);} });
  if($("s-verbrauch")) calc();
})();
""".replace("__OEMAG__", str(OEMAG)).replace("__M2__", str(M2_KWP)).replace("__KTN__", str(KTN_PAUSCHALE))

_R10 = solar_calc(10000)
_AMORT10 = f"{_R10['amort']:.0f}"
_AMORT10_KTN = f"{_R10['amort_ktn']:.0f}"

SOLAR_FAQ = [
    ("Wie genau ist der PV-Rechner?",
     "Er rechnet mit Richtwerten: 1.000 kWh Ertrag je kWp, Eigenverbrauch 30 bis 70 Prozent, Richtpreise aus über 300 Projekten. "
     "Standortgenaue Werkzeuge wie PVGIS, der SonnenKlar PV-Rechner (PV Austria) oder der klimaaktiv PV-Rechner liefern die Globalstrahlung, "
     "die echten Zahlen für Ihr Dach liefert der Projektbericht mit 3D-Belegplan und Statikreport nach der kostenlosen Beratung."),
    ("Wie viel kWp brauche ich für mein Haus?",
     "Als Faustregel 1 kWp je 1.000 kWh Jahresstromverbrauch: Ein 4-Personen-Haushalt mit 4.500 kWh kommt mit 5 kWp aus, mit Wärmepumpe "
     "und E-Auto sind 8 bis 10 kWp sinnvoll. Nach oben begrenzt meist das Dach, nach unten lohnt sich wegen der Fixkosten selten weniger als 5 kWp."),
    ("Wie viel Dachfläche braucht 1 kWp?",
     "Mit aktuellen Modulen (rund 440 Wp je 2 m²) etwa 5 bis 6 m² je kWp. Eine 10-kWp-Anlage braucht also rund 50 bis 60 m² Dachfläche, "
     "bei Ost-West-Belegung auf beiden Dachhälften. Der Rechner setzt 5,5 m² je kWp an."),
    ("Wie viel Ertrag bringt 1 kWp in Kärnten oder der Steiermark pro Jahr?",
     "Rund 1.000 kWh je kWp bei Südausrichtung und 30 bis 35 Grad Dachneigung, in sonnenreichen Lagen Kärntens bis 1.100 kWh. Ost-West-Dächer "
     "liefern rund 10 Prozent weniger, dafür gleichmäßiger über den Tag. Quelle für Standortwerte: PVGIS der EU-Kommission."),
    ("Wie groß sollte der Speicher zur Anlage sein?",
     "Richtwert 1 kWh Speicher je kWp Anlagenleistung, bei 10 kWp also rund 10 kWh. Kärnten zahlt die Landespauschale von 3.000 € nur "
     "für eine Neuanlage ab 5 kWp mit neuem Speicher ab 5 kWh, und die ab 2027 geplante Systemförderung des Bundes (laut BMWET) setzt auf "
     "Speicher mit intelligenter Steuerung. Größere Speicher lohnen sich mit Wärmepumpe, E-Auto oder Notstromwunsch."),
    ("Wie wird die Amortisation berechnet?",
     "Richtpreis (Mitte der Spanne), geteilt durch die jährliche Ersparnis (selbst verbrauchter Strom zum eigenen Strompreis plus Einspeisung zum "
     f"OeMAG-Marktpreis von {OEMAG_STR} ct). Bei 10 kWp mit Speicher ergibt das ohne Förderung rund {_AMORT10} Jahre, mit der Kärntner "
     f"Landespauschale von 3.000 € rund {_AMORT10_KTN} Jahre. Der Investitionszuschuss des Bundes ist für 2026 abgeschlossen und nicht "
     "eingerechnet. Strompreissteigerungen verkürzen die Dauer, sind aber ebenfalls nicht eingerechnet."),
    ("Berücksichtigt der Rechner Wärmepumpe und E-Auto / Wallbox?",
     "Indirekt über den Jahresstromverbrauch: Geben Sie den Gesamtverbrauch inklusive Wärmepumpe und E-Auto / Wallbox ein, der Rechner skaliert die "
     "Anlage mit. Das Lastprofil / Standardlastprofil eines Haushalts mit Wärmepumpe unterscheidet sich aber, deshalb rechnen wir das im "
     "Projektbericht mit Ihren echten Verbrauchsdaten nach."),
    ("Welche Förderung rechnet der PV-Rechner ein?",
     "Die Landespauschale Kärnten von 3.000 € (Neuanlage ab 5 kWp mit neuem Speicher ab 5 kWh) steht als eigene Zeile im Ergebnis. Der "
     "Investitionszuschuss des Bundes für PV und Speicher ist für 2026 ausgeschöpft beziehungsweise abgeschlossen und wird nicht abgezogen; "
     "ab 2027 plant der Bund laut BMWET eine Systemförderung für Speicher mit intelligenter Steuerung, die Höhe ist offen. Die Steiermark "
     "zahlt derzeit keine PV-Landesförderung. Was gerade beantragbar ist, steht tagesaktuell auf unserer Förderseite und im Förderrechner."),
]


def _solar_examples():
    rows = []
    for kwp_target, label in [(5, "4-Personen-Haushalt"), (8, "Haushalt mit E-Auto"), (10, "Haushalt mit Wärmepumpe"), (15, "großes Haus oder kleiner Betrieb")]:
        r = solar_calc(kwp_target * 1000)
        rows.append((f"{kwp_target} kWp mit {kwp_target} kWh Speicher",
                     f"{_kwh(kwp_target * 1000)} ({label})",
                     f"{_kwh(r['ertrag'])} / rund {round(r['flaeche'])} m²",
                     f"{round(r['quote'] * 100)} % / {round(r['autark'] * 100)} %",
                     _eur(r["ersparnis"]),
                     f"{_eur(r['inv_min'])} bis {_eur(r['inv_max'])}",
                     _eur(r["foerd_ktn"]),
                     f"{r['amort']:.1f} Jahre ohne Förderung, mit Kärnten-Pauschale {r['amort_ktn']:.1f} Jahre".replace(".", ",")))
    return rows


def _solar_page():
    examples = _solar_examples()
    body = "".join([
        C.page_hero(
            eyebrow="PV-Rechner Österreich · kostenlos, ohne Anmeldung",
            h1="PV-Rechner für Österreich: Was bringt Photovoltaik auf Ihrem Dach in Kärnten und der Steiermark?",
            lead=("Jahresstromverbrauch, Dachausrichtung und Strompreis eingeben, sofort Richtwerte für Anlagengröße in kWp, "
                  "Ertrag, Eigenverbrauch, Ersparnis, Richtpreis, Förderung 2026 und Amortisation ablesen. Der "
                  "Photovoltaik-Rechner rechnet mit Werten aus über 300 Projekten, nicht mit Verkaufsversprechen."),
            cta=("#rechner", "Jetzt rechnen"), cta2=("kontakt", "Lieber beraten lassen"),
        ),
        _calc_section("Ihr Richtwert in 30 Sekunden",
                      "Fünf Angaben reichen. Das Ergebnis aktualisiert sich sofort und ist ein ehrlicher Richtwert, kein Verkaufsversprechen.",
                      SOLAR_FORM, SOLAR_RESULT, SOLAR_ASSUMPTIONS, SOLAR_JS),
        C.text_block(
            eyebrow="Kurz erklärt",
            h2="Was ist ein PV-Rechner?",
            paragraphs=[
                ("Ein PV-Rechner (Photovoltaik-Rechner, Solarrechner) ist ein Online-Werkzeug, das aus Jahresstromverbrauch, "
                 "Dachausrichtung und Standort Richtwerte für Anlagengröße in kWp, Jahresertrag, Eigenverbrauchsquote, Kosten, "
                 "Förderung und Amortisation berechnet. Der EBZ-PV-Rechner rechnet mit 1.000 kWh je kWp für Kärnten und die "
                 f"Steiermark, dem OeMAG-Marktpreis von {OEMAG_STR} ct je kWh (September 2026, Stand Oktober 2026) und weist die "
                 "Kärntner Landespauschale von 3.000 € getrennt aus."),
                ("Ob Sie PV Anlage Rechner, Photovoltaik Rechner kostenlos oder Solarrechner suchen: Gemeint ist dasselbe Werkzeug. "
                 "Anders als die Wirtschaftlichkeitsberechnung im Projektbericht kennt der PV Rechner weder Ihre Dachneigung noch "
                 "Verschattung oder Ihr Lastprofil. Er ist der ehrliche Einstieg: Wer danach wissen will, was sein Dach wirklich "
                 "kann, bekommt von uns den Projektbericht mit 3D-Belegplan und Statikreport, kostenlos."),
            ],
        ),
        _table_section(
            eyebrow="Methodik",
            h2="So rechnet der PV-Rechner: Ertrag in kWh/kWp, Eigenverbrauch, Strompreis, Förderung",
            intro=("Jede Zahl im Ergebnis folgt einer offenen Annahme. Hier stehen alle Rechenwerte mit Quelle, Stand Oktober 2026, "
                   "damit Sie das Ergebnis nachrechnen und mit anderen Photovoltaik Rechnern vergleichen können."),
            headers=["Größe", "Rechenwert", "Herkunft"],
            rows=[
                ("kWh/kWp spezifischer Ertrag (950 bis 1.200 kWh/kWp)", "1.000 kWh je kWp (Süd); Ost-West minus 10 %, nur Ost oder West minus 15 %",
                 "Globalstrahlung / Sonnenstunden Kärnten und Steiermark, PVGIS; Praxiswerte EBZ"),
                ("Dachausrichtung (Süd, Ost-West, Azimut)", "drei Stufen wählbar; Dachneigung 30 bis 35 Grad als Normalfall angenommen",
                 "Richtwert; die Neigung prüfen wir im 3D-Belegplan"),
                ("Anlagengröße und Dachfläche (5 bis 6 m² je kWp)", "1 kWp je 1.000 kWh Verbrauch, 5 bis 30 kWp; 5,5 m² je kWp",
                 "Faustregel EBZ, Modulgröße rund 2 m² bei 440 Wp"),
                ("Eigenverbrauchsquote und Autarkiegrad", "ohne Speicher 30 % (Betrieb 50 %), mit Speicher 70 % (Betrieb 80 %); Autarkie = Eigenverbrauch / Jahresverbrauch",
                 "Richtwerte aus EBZ-Projekten; Lastprofil / Standardlastprofil nicht einzeln modelliert"),
                ("Strompreis ct/kWh", "Vorgabe 28 ct inklusive Netz und Abgaben, frei änderbar",
                 "Österreich-Durchschnitt Haushalt, E-Control 2026"),
                ("Einspeisung / OeMAG-Marktpreis", f"{OEMAG_STR} ct je kWh für den Überschuss",
                 f"OeMAG-Marktpreis September 2026 (Juli 2026: {OEMAG_JULI_STR} ct, Oktober 2026: {OEMAG_OKT_STR} ct), oem-ag.at"),
                ("Richtpreis vor Förderung", "mit Speicher 1.500 bis 2.200 € je kWp, ohne Speicher 1.000 bis 1.500 € je kWp",
                 "EBZ-Richtpreis 10 kWp mit Speicher 15.000 bis 22.000 €, linear skaliert"),
                ("Bundeszuschuss (EAG-Investitionszuschuss)", "nicht eingerechnet: für 2026 abgeschlossen (2026 galten 150 € je kWp bis 10 kWp und 150 € je kWh Speicher); ab 2027 Systemförderung laut BMWET geplant, Höhe offen",
                 "EAG-Abwicklungsstelle, BMWET-Eckpunkte Oktober 2026"),
                ("Landespauschale Kärnten", "3.000 € für eine Neuanlage ab 5 kWp mit neuem Speicher ab 5 kWh, getrennt ausgewiesen; ohne Speicher keine Pauschale",
                 "Land Kärnten, Landesförderung 2026"),
                ("Amortisation und Rendite", "Richtpreis (Mitte der Spanne) / Ersparnis pro Jahr, einmal ohne Förderung, einmal abzüglich Kärnten-Pauschale; ohne Strompreissteigerung, Wartung, Degradation",
                 "konservative Wirtschaftlichkeitsberechnung"),
                ("Finanzierung", f"Rate linear aus {F['beispiel_gross']['rate']} für {F['beispiel_gross']['betrag']} über 25 Jahre",
                 f"Finanzierungspartner {F['partner']}, Beispiele Stand September 2026"),
            ],
            note="Alle Werte sind Richtwerte. Speichergröße kWh wird mit 1 kWh je kWp angesetzt, die Finanzierungsrate ist ohne Förderung gerechnet.",
            anchor="methodik",
        ),
        _table_section(
            eyebrow="Beispielrechnungen",
            h2="Beispielrechnungen: 5, 8, 10 und 15 kWp mit Speicher",
            intro=("Vier typische Anlagen, gerechnet mit genau der Logik des Rechners: Eigenheim, Südausrichtung, 28 ct Strompreis, "
                   "Speicher 1 kWh je kWp, Verbrauch passend zur Anlagengröße. PV Rechner mit Speicher und ohne unterscheiden sich "
                   "vor allem in der Eigenverbrauchsquote: 30 statt 70 Prozent."),
            headers=["Anlage", "Jahresverbrauch", "Ertrag / Dachfläche*", "Eigenverbrauch / Autarkie*", "Ersparnis pro Jahr*",
                     "Richtpreis vor Förderung*", "Landespauschale Kärnten", "Amortisation*"],
            rows=examples,
            note=(f"*Richtwerte, Stand Oktober 2026. Einspeisung zu {OEMAG_STR} ct (OeMAG September 2026). Kärnten-Pauschale: 3.000 € "
                  "Landesförderung für Neuanlagen ab 5 kWp mit 5 kWh Speicher. Ein Bundeszuschuss ist nicht eingerechnet, er ist "
                  "für 2026 abgeschlossen. Ohne Speicher sinkt der "
                  "Richtpreis auf 1.000 bis 1.500 € je kWp, die Eigenverbrauchsquote auf rund 30 %."),
            anchor="beispiele",
            white=False,
        ),
        C.media_text(
            eyebrow="Förderung 2026",
            h2="Welche Förderung ist eingerechnet: Landespauschale Kärnten, Bund, Steiermark",
            paragraphs=[
                ("Getrennt ausgewiesen ist die Landespauschale Kärnten: 3.000 € für Neuanlagen ab 5 kWp mit neuem Speicher ab 5 kWh "
                 "(maximal 50 Prozent der Kosten), für die Speicher-Nachrüstung einer bestehenden Anlage 1.000 €. Sie verkürzt die "
                 "Amortisation um ein bis zwei Jahre. Die Steiermark zahlt derzeit keine PV-Landesförderung."),
                ("Nicht eingerechnet ist der Investitionszuschuss des Bundes: Er ist für PV und Speicher für 2026 ausgeschöpft "
                 "beziehungsweise abgeschlossen, neue Anlagen bekommen derzeit keinen Bundeszuschuss. Ab 2027 plant der Bund laut BMWET "
                 "eine Systemförderung für Speicher mit intelligenter Steuerung, beantragt nach der Installation; Höhe und Kriterien sind "
                 "offen. Wer jetzt plant, plant deshalb sinnvoll mit Speicher und Energiemanagement. Was gerade beantragbar ist, steht "
                 "tagesaktuell auf unserer Förderseite; wir prüfen es für Ihr Projekt und stellen die Anträge."),
            ],
            img=IMG["foerderung"],
            alt="Beratungsgespräch zur Photovoltaik-Förderung 2026 in Kärnten und der Steiermark",
            bullets=[
                a("foerderrechner", "Förderrechner: was heute beantragbar ist"),
                a("foerderung_kaernten", "Förderung Kärnten 2026: 3.000 € Pauschale"),
                a("foerderung_steiermark", "Förderung Steiermark: aktuelle Programme"),
            ],
            cta=("foerderungen", "Aktuelle Förderungen 2026"),
        ),
        C.media_text(
            eyebrow="Vom Richtwert zum Projekt",
            h2="Vom Richtwert zum Projektbericht mit 3D-Belegplan und Statikreport",
            paragraphs=[
                ("Der Rechner sagt, ob sich Photovoltaik für Sie rechnet. Ob Ihr Dach das trägt, wie viele Module wirklich Platz haben und "
                 "was Verschattung durch Kamin oder Nachbarhaus kostet, zeigt erst der Projektbericht: 3D-Belegplan Ihres Dachs, "
                 "Statikreport, Stückliste und Angebot mit Förderung. Kostenlos, nach einem Termin vor Ort in Kärnten oder der Steiermark."),
                ("Referenz: Einfamilienhaus Villach, 10 kWp Ost-West mit Notstrom, rund 11.000 kWh im Jahr und etwa 80 Prozent weniger Stromkosten. "
                 "Über 300 dokumentierte Projekte in 6 Bundesländern, 4,9 Sterne auf Google, bis zu 30 Jahre Leistungsgarantie."),
            ],
            img=IMG["ref_villach"],
            alt="Photovoltaikanlage auf einem Einfamilienhaus in Villach, 10 kWp Ost-West mit Notstrom",
            bullets=[
                "3D-Belegplan und Statikreport statt Schätzung",
                "Förderanträge inklusive",

                a("referenzen", "Referenzen") + " mit echten Erträgen",
            ],
            reverse=True,
            cta=("kontakt", "Projektbericht anfragen"),
        ),
        C.faq_section(SOLAR_FAQ),
        C.linkgrid_section("Weiterlesen", [
            ("/kosten-einer-solaranlage/", "Kosten einer Solaranlage 2026"),
            ("/photovoltaik-komplettanlage-10-kwp-mit-speicher-und-montage/", "10 kWp mit Speicher: Preis"),
            ("foerderung_kaernten", "Förderung Kärnten 2026"),
            ("foerderung_steiermark", "Förderung Steiermark"),
            ("/ab-wann-lohnt-sich-photovoltaik-mit-speicher/", "Ab wann lohnt sich PV mit Speicher"),
            ("batteriespeicher", "Batteriespeicher"),
            ("photovoltaik", "Photovoltaikanlage"),
            ("eg_rechner", "Energiegemeinschaft-Rechner"),
        ]),
        C.contact_section("Ergebnis prüfen lassen, kostenlos und ehrlich",
                          "Schicken Sie uns Ihr Ergebnis, wir rechnen es mit echten Dachdaten und aktuellen Förderungen nach.",
                          page_label="PV-Rechner"),
        C.finalcta("Vom Richtwert zum echten Projekt",
                   "Beratung vor Ort in Kärnten und der Steiermark, Projektbericht mit 3D-Belegplan und Statikreport, Förderabwicklung inklusive."),
        f"""
  <section class="section--tight" style="padding-bottom:40px">
    <div class="wrap">
      <p class="form-note">*Richtwerte, kein Angebot. Rechenwerte laut Methodik-Tabelle, Stand Oktober 2026. OeMAG-Marktpreis
      September 2026: {OEMAG_STR} ct je kWh als Rechenwert (Oktober 2026: {OEMAG_OKT_STR} ct, Stand November 2026, oem-ag.at; der Wert schwankt monatlich). Förderstand: Land Kärnten 2026, Bundeszuschuss für 2026 abgeschlossen (EAG-Abwicklungsstelle, BMWET). Fachlich
      geprüft von {AUTHOR}, {AUTHOR_ROLE}.</p>
    </div>
  </section>""",
    ])
    path = "/solarrechner/"
    title = "PV-Rechner Österreich: Ertrag, Kosten, Ersparnis | EBZ"
    desc = ("Kostenloser PV-Rechner für Österreich ohne Anmeldung: kWp, Ertrag, Ersparnis, Richtpreis, Förderung 2026 und "
            "Amortisation. Richtwerte aus 300+ Projekten.")
    html = page(title, desc, path, body, faq_jsonld_str=faq_jsonld(u(path), SOLAR_FAQ), og_image=IMG["gen_eigenheim"])
    return write_page("solarrechner/index.html", html)


# --- EG-Rechner ---------------------------------------------------------------

def eg_calc(ueb, bez, quote, bereich, einsp_ct=EG_EINSP, bezug_ct=EG_BEZUG, service_ct=SERVICE):
    """Python-Spiegel der JS-Logik (fuer die Beispieltabellen). Servicegebuehr auf zugeordneten Bezug und Einspeisung."""
    netz = NETZ_NE7 * RABATT[bereich]
    abgabe = 0 if bereich == "at" else (E_ABGABE + FOERDERBEITRAG)
    zug_u, zug_b = ueb * quote, bez * quote
    mehr = zug_u * (einsp_ct - OEMAG) / 100
    energie = zug_b * (LIEFERANT - bezug_ct) / 100
    netz_e = zug_b * netz / 100
    abg_e = zug_b * abgabe / 100
    service = (zug_u + zug_b) * service_ct / 100
    return dict(zug_u=zug_u, zug_b=zug_b, mehr=mehr, energie=energie, netz=netz_e, abgabe=abg_e, service=service,
                bezv=energie + netz_e + abg_e, gesamt=mehr + energie + netz_e + abg_e - service)


def eg_vorteil_kwh(bereich="lokal"):
    """Vorteil je zugeordneter Bezugs-kWh in ct (Energiepreis minus Servicegebuehr, Netzrabatt, Abgabe), netto."""
    return LIEFERANT - EG_BEZUG - SERVICE + NETZ_NE7 * RABATT[bereich] + E_ABGABE + FOERDERBEITRAG


def _ct1(v):
    return f"{v:.1f}".replace(".", ",")


_EX1 = eg_calc(0, 1927, 0.5, "lokal")
_EX4 = eg_calc(0, 4725, 0.5, "lokal")
_EX4R = eg_calc(0, 4725, 0.5, "regional")


EG_FORM = f"""
  <div class="field"><label for="e-rolle">Ihre Rolle in der Energiegemeinschaft</label>
    <select id="e-rolle"><option value="beide">Ich habe PV und beziehe auch Strom</option><option value="erzeuger">Ich speise nur Überschuss ein</option><option value="abnehmer">Ich beziehe nur Strom (keine PV)</option></select></div>
  <div class="field field--row">
    <div><label for="e-ueberschuss">Überschuss pro Jahr (kWh)</label><input id="e-ueberschuss" type="number" min="0" max="200000" step="100" value="4000" inputmode="numeric"></div>
    <div><label for="e-bezug">Netzbezug pro Jahr (kWh)</label><input id="e-bezug" type="number" min="0" max="200000" step="100" value="2500" inputmode="numeric"></div>
  </div>
  <div class="field"><label for="e-bereich">Nahbereich und Netzebene</label>
    <select id="e-bereich"><option value="lokal">Lokal: selber Trafo, Netzebene 7, Netzentgelt minus 57 %</option><option value="regional">Regional: selbes Umspannwerk, minus 28 %</option><option value="ne45">Netzebene 4/5 (Mittelspannung, Betrieb): minus 64 %</option><option value="at">Österreichweit (Bürgerenergiegemeinschaft), kein Rabatt</option></select></div>
  <div class="field"><label for="e-quote">Zuordnungsquote (%)</label>
    <input id="e-quote" type="number" min="10" max="100" step="5" value="50" inputmode="numeric">
    <p class="calc__hint">Anteil Ihres Stroms, der zeitgleich in der Gemeinschaft erzeugt oder verbraucht wird. Typisch 25 bis 60 %.</p></div>
  <div class="field field--row">
    <div><label for="e-einsp">EG-Einspeisepreis (ct/kWh)*</label><input id="e-einsp" type="number" min="0" max="30" step="0.01" value="{EG_EINSP:.2f}" inputmode="decimal"></div>
    <div><label for="e-bezugpreis">EG-Bezugspreis (ct/kWh)*</label><input id="e-bezugpreis" type="number" min="0" max="40" step="0.01" value="{EG_BEZUG:.2f}" inputmode="decimal"></div>
  </div>
  <div class="field"><label for="e-service">Servicegebühr je über die Gemeinschaft gehandelter kWh (ct)*</label>
    <input id="e-service" type="number" min="0" max="10" step="0.01" value="{SERVICE:.2f}" inputmode="decimal">
    <p class="calc__hint">Gerechnet auf zugeordneten Bezug und zugeordnete Einspeisung. Gemeinschaften mit Monatsbeitrag statt Servicegebühr: Beitrag pro Jahr durch die zugeordneten kWh teilen.</p></div>
  <div class="field"><label for="e-oemag">Vergleich: OeMAG-Marktpreis (ct/kWh)</label>
    <input id="e-oemag" type="number" min="0" max="40" step="0.001" value="{OEMAG}" inputmode="decimal">
    <p class="calc__hint">Was Sie ohne Gemeinschaft für die Einspeisung bekämen. Vorgabe: {OEMAG_STR} ct (September 2026). 2026 schwankte der Wert zwischen {OEMAG_JULI_STR} ct (Juli) und {OEMAG_OKT_STR} ct (Oktober), aktuell auf oem-ag.at.</p></div>
  <p class="form-note">*Vorgabe sind die Konditionen der EBZ-Energiegemeinschaft (Stand {EBZ_EG["stand"]}, netto): {EBZ_EG["einsp_str"]} ct Vergütung, {EBZ_EG["bezug_str"]} ct Bezug, {EBZ_EG["service_str"]} ct Servicegebühr je kWh. Für andere Gemeinschaften deren Preise eintragen. Der Rechner läuft nur in Ihrem Browser.</p>
"""

EG_RESULT = f"""
  <h3>Ihr Richtwert</h3>
  <p class="calc__big"><span id="e-gesamt">0 €</span><small>Vorteil pro Jahr nach Servicegebühr*</small></p>
  <div class="calc__grid">
    <div><b id="e-mehr">0 €</b><span>Einspeisung: EG-Preis gegenüber OeMAG-Marktpreis*</span></div>
    <div><b id="e-bezugv">0 €</b><span>Ersparnis Bezug (Energiepreis + Netzentgelt + Abgaben)*</span></div>
    <div><b id="e-zug">0 kWh</b><span>zugeordnete kWh pro Jahr</span></div>
    <div><b id="e-servicesum">0 €</b><span>Servicegebühr pro Jahr*</span></div>
  </div>
  <p class="calc__note" id="e-hinweis"></p>
  {eg_anmelden("Der EBZ-Energiegemeinschaft beitreten")}
  <a class="btn btn--light" id="e-cta" href="/kontakt/">Ergebnis prüfen lassen</a>
  <p class="calc__note">*Richtwerte mit den Konditionen der EBZ-Energiegemeinschaft (netto, exkl. Steuern und Abgaben) und einem Beispiel-Lieferantenpreis von {LIEFERANT:g} ct. Ob Ihr Zählpunkt im Nahbereich liegt, prüft der Netzbetreiber bei der Anmeldung.</p>
"""

EG_ASSUMPTIONS = [
    f"Einspeisung in der Gemeinschaft {EBZ_EG['einsp_str']} ct je kWh netto (EBZ-Energiegemeinschaft, änderbar) gegenüber dem OeMAG-Marktpreis, im Rechner änderbar (Vorgabe {OEMAG_STR} ct, September 2026; Juli 2026: {OEMAG_JULI_STR} ct, Oktober 2026: {OEMAG_OKT_STR} ct). Liegt der EG-Preis unter dem Marktpreis, wird die Differenz negativ ausgewiesen.",
    f"Bezug in der Gemeinschaft {EBZ_EG['bezug_str']} ct je kWh netto (EBZ-Energiegemeinschaft, änderbar) statt rund {LIEFERANT:g} ct* Energiepreis beim Lieferanten (Beispiel).",
    f"Servicegebühr {EBZ_EG['service_str']} ct je kWh netto (EBZ-Energiegemeinschaft), gerechnet auf zugeordneten Bezug und zugeordnete Einspeisung. Ein Monatsbeitrag fällt in diesen Konditionen nicht an.",
    f"Netznutzungs- und Netzverlustentgelt zusammen rund {_ct(NETZ_NE7)} ct je kWh (Netzebene 7): minus 57 % lokal, minus 28 % regional, minus 64 % bei ausschließlicher Teilnahme auf Netzebene 4/5, kein Abschlag österreichweit. Das sind die Werte der geltenden SNE-VO (E-Control) bis Ende 2026 für Mitglieder einer Erneuerbare-Energie-Gemeinschaft; laut E-Control-Entwurf fallen sie 2027 niedriger aus (49 % lokal, 22 % regional, Entwurf). Für Bürgerenergiegemeinschaft, Peer-to-Peer und Eigenversorgung im Nahbereich ist ein Rabatt voraussichtlich ab 1. Jänner 2027 vorgesehen, die Höhe legt die E-Control fest.",
    f"Elektrizitätsabgabe {_ct(E_ABGABE)} ct je kWh (Normalsatz ab 2027) entfällt für Strom aus Erneuerbare-Energie-Gemeinschaften (nicht in der Bürgerenergiegemeinschaft, für Peer-to-Peer nicht geregelt). 2026 gilt für Haushalte befristet 0,1 ct, für Unternehmen 0,82 ct, der Vorteil ist 2026 also kleiner. Den Erneuerbaren-Förderbeitrag setzt die Bundesregierung 2027 für alle Stromkunden aus, er ist deshalb kein EEG-Vorteil mehr und nicht eingerechnet.",
    "Zuordnungsquote: Nur zeitgleich erzeugter und verbrauchter Strom wird zugeordnet; typisch 25 bis 60 %, mit Speicher oder Energiemanagement mehr.",
    "Alle Werte netto. Umsatzsteuer 20 % nicht berücksichtigt, Haushalte sparen brutto entsprechend mehr.",
]

EG_JS = r"""
(function(){
  var OEMAG0=__OEMAG__, NETZ=__NETZ__, ABG=__ABG__, LIEF=__LIEF__;
  var RAB={lokal:0.57,regional:0.28,ne45:0.64,at:0};
  var $=function(id){return document.getElementById(id);};
  var eur=function(v){return Math.round(v).toLocaleString("de-DE")+" €";};
  var sgn=function(v){return (v<0?"minus ":"")+eur(Math.abs(v));};
  function calc(){
    var rolle=$("e-rolle").value, bereich=$("e-bereich").value;
    var quote=Math.max(10,Math.min(100,+$("e-quote").value||50))/100;
    var einsp=Math.max(0,Math.min(30,+$("e-einsp").value||0));
    var bezp=Math.max(0,Math.min(40,+$("e-bezugpreis").value||0));
    var sv=$("e-service"), serv=sv&&sv.value!==""?Math.max(0,Math.min(10,+sv.value||0)):0;
    var oe=$("e-oemag"), OEMAG=oe&&oe.value!==""?Math.max(0,Math.min(40,+oe.value||0)):OEMAG0;
    var ueb=rolle==="abnehmer"?0:Math.max(0,+$("e-ueberschuss").value||0);
    var bez=rolle==="erzeuger"?0:Math.max(0,+$("e-bezug").value||0);
    $("e-ueberschuss").disabled=rolle==="abnehmer"; $("e-bezug").disabled=rolle==="erzeuger";
    var netz=NETZ*(RAB[bereich]||0);
    var abgabe=bereich==="at"?0:ABG;
    var zugU=ueb*quote, zugB=bez*quote;
    var mehr=zugU*(einsp-OEMAG)/100;
    var bezv=zugB*((LIEF-bezp)+netz+abgabe)/100;
    var service=(zugU+zugB)*serv/100;
    var gesamt=mehr+bezv-service;
    $("e-mehr").textContent=sgn(mehr); $("e-bezugv").textContent=eur(bezv);
    $("e-zug").textContent=Math.round(zugU+zugB).toLocaleString("de-DE")+" kWh";
    $("e-servicesum").textContent=(service>0?"minus ":"")+eur(service);
    $("e-gesamt").textContent=sgn(gesamt);
    var hint="";
    if(zugU>0 && einsp-serv<OEMAG){ hint="Hinweis: Ihr EG-Einspeisepreis (nach Servicegebühr) liegt unter dem eingegebenen OeMAG-Marktpreis von "+OEMAG.toLocaleString("de-DE")+" ct. Der Vorteil kommt dann aus Bezug und Netzentgelt; der Marktpreis schwankt monatlich (2026 zwischen 6,146 und 14,874 ct), der EG-Preis ist fix vereinbart."; }
    if(bereich==="at"){ hint+=(hint?" ":"")+"Österreichweit teilen sieht das ElWG über eine Bürgerenergiegemeinschaft vor, über mehrere Netzbetreiber hinweg laut Koordinationsstelle voraussichtlich ab April 2027. Netzentgelt-Rabatt und Abgabenbefreiung gibt es dafür nicht, sie gelten nur im Nahbereich in der Erneuerbare-Energie-Gemeinschaft."; }
    $("e-hinweis").textContent=hint;
    var cta=$("e-cta"); var base=cta.getAttribute("href").split("?")[0];
    cta.setAttribute("href", base+"?anliegen="+encodeURIComponent("EG-Rechner: "+ueb+" kWh Überschuss, "+bez+" kWh Bezug, "+bereich+", Richtwert "+Math.round(gesamt)+" €/Jahr"));
  }
  ["e-rolle","e-ueberschuss","e-bezug","e-bereich","e-quote","e-einsp","e-bezugpreis","e-service","e-oemag"].forEach(function(id){ var el=$(id); if(el){ el.addEventListener("input",calc); el.addEventListener("change",calc);} });
  if($("e-rolle")) calc();
})();
""".replace("__OEMAG__", str(OEMAG)).replace("__NETZ__", str(NETZ_NE7)).replace("__ABG__", str(E_ABGABE + FOERDERBEITRAG)).replace("__LIEF__", str(LIEFERANT))

EG_FAQ = [
    ("Wie viel bringt eine Energiegemeinschaft pro Jahr?",
     f"Mit den Konditionen der EBZ-Energiegemeinschaft ({EBZ_EG['bezug_str']} ct Bezug plus {EBZ_EG['service_str']} ct Servicegebühr, netto) "
     f"sparen Sie als Abnehmer auf jede zugeordnete Kilowattstunde rund {_ct1(eg_vorteil_kwh('lokal'))} ct im lokalen und rund "
     f"{_ct1(eg_vorteil_kwh('regional'))} ct im regionalen Nahbereich (günstigerer Energiepreis gegenüber {LIEFERANT:g} ct* beim Lieferanten, "
     "weniger Netzentgelt, keine Elektrizitätsabgabe von 1,5 ct, Stand 2027). Ein 4-Personen-Haushalt mit 4.725 kWh und 50 Prozent Zuordnung "
     f"kommt so auf rund {_eur(_EX4['gesamt'])} im Jahr (lokal, regional rund {_eur(_EX4R['gesamt'])}), ein 1-Personen-Haushalt auf rund "
     f"{_eur(_EX1['gesamt'])}*. 2026 ist der Abgabenvorteil für Haushalte kleiner, weil die Elektrizitätsabgabe befristet nur 0,1 ct beträgt."),
    ("Wie hoch ist der Strompreis in einer Energiegemeinschaft?",
     f"Den Energiepreis legt jede Gemeinschaft selbst fest. In der EBZ-Energiegemeinschaft zahlen Abnehmer {EBZ_EG['bezug_str']} ct je kWh "
     f"plus {EBZ_EG['service_str']} ct Servicegebühr, Erzeuger bekommen {EBZ_EG['einsp_str']} ct (netto, Stand {EBZ_EG['stand']}). Marktüblich "
     f"sind 8 bis 12 ct für Erzeuger und 10 bis 14 ct für Abnehmer, im Vergleich zu rund {LIEFERANT:g} ct* beim Lieferanten. Dazu kommen Netzentgelt (im Nahbereich reduziert), Abgaben (in der EEG befreit) "
     "und Umsatzsteuer 20 %. Vergleichswerte für Ihren Lieferanten finden Sie im E-Control Preisportal."),
    ("Energiegemeinschaft oder OeMAG: was bringt mehr für meinen Überschuss?",
     f"Im Oktober 2026 zahlte die OeMAG {OEMAG_OKT_STR} ct je kWh, im September {OEMAG_STR} ct, im Juli {OEMAG_JULI_STR} ct. Ein EG-Preis um 10 ct liegt also je nach "
     "Monat über oder unter dem Marktpreis, im Oktober klar darunter. Das gilt auch für die 9,90 ct der EBZ-Energiegemeinschaft (abzüglich 1,40 ct Servicegebühr auf die gehandelte Menge). Der Unterschied: Der EG-Preis ist fix vereinbart, der Marktpreis schwankt. Dazu kommt, dass Sie als "
     "Erzeuger meist auch Abnehmer sind und dort sicher sparen. Der OeMAG-Vertrag bleibt für den nicht zugeordneten Rest bestehen."),
    ("Lohnt sich eine Energiegemeinschaft ohne eigene PV-Anlage?",
     "Ja, als reiner Abnehmer. Sie sparen Netzentgelt, Abgaben und die Differenz zwischen Lieferanten- und EG-Preis auf den zugeordneten Strom, "
     "ohne Investition und mit ein bis drei Monaten Kündigungsfrist. Entscheidend ist der Tagesverbrauch: Wer mittags Strom braucht "
     "(Homeoffice, Wärmepumpe, E-Auto), bekommt mehr zugeordnet."),
    ("Was kostet die Teilnahme pro Monat (Mitgliedsbeitrag)?",
     "Je nach Gemeinschaft 2 bis 8 € je Zählpunkt und Monat für Plattform und Abrechnung oder stattdessen 0,5 bis 2 ct je abgerechneter "
     f"Kilowattstunde. Die EBZ-Energiegemeinschaft verrechnet eine Servicegebühr von {EBZ_EG['service_str']} ct netto je Kilowattstunde, die "
     "über die Gemeinschaft bezogen bzw. gehandelt wird; der Rechner zieht sie ab. Einrichtungs- und Austrittsgebühren sind unüblich."),
    ("Was ist die Zuordnungsquote und warum ist sie so wichtig?",
     "Nur Strom, der in derselben Viertelstunde in der Gemeinschaft erzeugt und verbraucht wird, kann zugeordnet werden: Gleichzeitigkeit von "
     "Erzeugung und Verbrauch zählt. Bei einem Haushalt mit PV und Abendverbrauch sind das oft nur 25 Prozent, mit Wärmepumpe, E-Auto, Homeoffice "
     "oder Energiemanagement 40 bis 60 Prozent. Der Rest läuft wie bisher über Lieferant und OeMAG."),
    ("Kann ich meinen Solarstrom an den Nachbarn verkaufen?",
     "Ja, über eine Erneuerbare-Energie-Gemeinschaft im Nahbereich oder seit Oktober 2026 per "
     + a("/peer-to-peer-strom/", "Peer-to-Peer-Vertrag") + " direkt an eine Person, "
     "auch ohne Verein (in der Übergangsphase nur mit Zählpunkten beim selben Netzbetreiber). Den Netzentgelt-Rabatt bekommen von Oktober "
     "bis Dezember 2026 nur Mitglieder lokaler und regionaler EEGs; für Peer-to-Peer im Nahbereich ist er voraussichtlich ab 1. Jänner 2027 "
     "vorgesehen, die Höhe legt die E-Control fest. Österreichweites Teilen läuft als Bürgerenergiegemeinschaft ohne Netzrabatt, über mehrere "
     "Netzbetreiber hinweg laut Koordinationsstelle voraussichtlich ab April 2027."),
    ("Was ändert das ElWG für die Rechnung?",
     "Seit 1. Oktober 2026 kennt das Elektrizitätswirtschaftsgesetz fünf Modelle: Gemeinschaftliche Erzeugungsanlage, "
     "Erneuerbare-Energie-Gemeinschaft (EEG), Bürgerenergiegemeinschaft, Peer-to-Peer-Vertrag und Eigenversorgungsanlage; ein Zählpunkt "
     "darf an bis zu fünf davon teilnehmen. Der Rechner bildet die EEG ab, denn nur dort gibt es 2026 den reduzierten Netzarbeitspreis "
     "(57 Prozent lokal, 28 Prozent regional, 64 Prozent auf Netzebene 4/5) und die Abgabenbefreiung. Die Abschläge ab 2027 legt die "
     "E-Control per Verordnung neu fest, laut E-Control-Entwurf für 2027 49 Prozent lokal, 22 bzw. 58 Prozent regional (Entwurf); "
     "der Rechner rechnet bis dahin mit den geltenden Werten."),
    ("Welche Nachteile hat eine Energiegemeinschaft?",
     "Der Vorteil hängt an der Zuordnungsquote, der Rabatt gilt nur im Nahbereich, die Zählpunktanmeldung dauert bis zum Monatsersten, und der "
     "EG-Preis kann in einzelnen Monaten unter dem OeMAG-Marktpreis liegen. Dazu kommen Beitrag oder Servicegebühr der Gemeinschaft. Alle sieben Punkte bewertet der "
     "Ratgeber " + a("/energiegemeinschaft-nachteile/", "Energiegemeinschaft: Nachteile") + "."),
]


def _eg_examples():
    rows = []
    for label, kwh, quote, bereich in [("1-Personen-Haushalt", 1927, 0.5, "lokal"), ("4-Personen-Haushalt", 4725, 0.5, "lokal"),
                                       ("Betrieb 24.740 kWh (70 % EG-Anteil)", 24740, 0.7, "lokal")]:
        r = eg_calc(0, kwh, quote, bereich)
        rows.append((label, _kwh(kwh), f"{round(quote * 100)} % / {_kwh(r['zug_b'])}", _eur(r["energie"]), _eur(r["netz"]),
                     _eur(r["abgabe"]), f"minus {_eur(r['service'])}", f"<b>{_eur(r['gesamt'])}</b>"))
    return rows


def _eg_detail_rows():
    netz_l = NETZ_NE7 * (1 - RABATT["lokal"])
    return [
        ("Arbeitspreis ct/kWh (Energie)", f"{LIEFERANT:g} ct*", f"{EBZ_EG['bezug_str']} ct (EBZ-Energiegemeinschaft)", f"{_ct1(LIEFERANT - EG_BEZUG)} ct"),
        ("Servicegebühr je kWh", "0 ct", f"{EBZ_EG['service_str']} ct", f"minus {EBZ_EG['service_str']} ct"),
        ("Netznutzungsentgelt (bis 57 % lokal, 28 % regional, 64 % Netzebene 4/5)", "8 ct", "3,44 ct (lokal, minus 57 %)", "4,56 ct"),
        ("Netzverlustentgelt", "0,7 ct", "0,30 ct (minus 57 %)", "0,40 ct"),
        ("Elektrizitätsabgabe (Normalsatz ab 2027; 2026 Haushalte befristet 0,1 ct)", f"{_ct(E_ABGABE)} ct", "0 ct (EEG befreit)", f"{_ct(E_ABGABE)} ct"),
        ("Erneuerbaren-Förderbeitrag", "0 ct (2027 laut Bundesregierung ausgesetzt)", "0 ct", "0 ct"),
        ("Summe je zugeordneter kWh (netto)", f"rund {LIEFERANT + NETZ_NE7 + E_ABGABE + FOERDERBEITRAG:.1f} ct".replace(".", ","),
         f"rund {EG_BEZUG + SERVICE + netz_l:.1f} ct".replace(".", ","), f"<b>rund {_ct1(eg_vorteil_kwh('lokal'))} ct</b>"),
        ("Umsatzsteuer 20 %", "auf alles", "auf alles", "Ersparnis brutto plus 20 %"),
    ]


def _eg_page():
    body = "".join([
        C.page_hero(
            eyebrow="Energiegemeinschaft Rechner · kostenlos, ohne Anmeldung",
            h1="Energiegemeinschaft-Rechner: Was bringt Strom teilen pro Jahr?",
            lead=("Überschuss, Netzbezug, Nahbereich und EG-Preise eingeben, Vorteil pro Jahr ablesen. Der Rechner trennt sauber "
                  f"zwischen Einspeisung (EG-Preis gegenüber OeMAG-Marktpreis {OEMAG_STR} ct) und Ersparnis beim Bezug, und er sagt "
                  "ehrlich, wenn sich etwas nicht rechnet."),
            cta=("#rechner", "Jetzt rechnen"), cta2=("kontakt", "Lieber beraten lassen"),
        ),
        _calc_section("Ihr Vorteil pro Jahr",
                      "Der Rechner zieht die Servicegebühr ab, rechnet den Netzentgelt-Rabatt je Netzebene und weist eine negative Einspeise-Differenz offen aus.",
                      EG_FORM, EG_RESULT, EG_ASSUMPTIONS, EG_JS),
        C.text_block(
            eyebrow="Kurz erklärt",
            h2="Was ist ein Energiegemeinschaft-Rechner?",
            paragraphs=[
                ("Ein Energiegemeinschaft-Rechner berechnet aus Überschuss, Netzbezug, Zuordnungsquote und Nahbereich den jährlichen Vorteil "
                 "des Stromteilens: Mehrerlös oder Mindererlös für den PV-Überschuss gegenüber dem OeMAG-Marktpreis, Ersparnis beim Bezug durch "
                 "EG-Preis, bis zu 57 Prozent weniger Netzentgelt (lokal) und entfallende Abgaben, abzüglich Servicegebühr oder Mitgliedsbeitrag. Der EBZ-Rechner "
                 f"nutzt die Netzentgelte laut SNE-VO der E-Control und den OeMAG-Marktpreis {OEMAG_STR} ct (September 2026, Stand Oktober 2026)."),
                ("Die häufigste Frage lautet schlicht: Energiegemeinschaft lohnt sich? Die ehrliche Antwort hängt an drei Zahlen: der "
                 "Zuordnungsquote (Gleichzeitigkeit von Erzeugung und Verbrauch), dem Nahbereich (Netzebene und Rabatt) und dem Abstand "
                 "zwischen EG-Preis und Marktpreis. Vorgegeben sind die Konditionen der EBZ-Energiegemeinschaft, Beispielwerte sind mit Sternchen markiert. "
                 "Welche Modelle es seit dem ElWG gibt und wo der Rabatt gilt, erklärt der Leitartikel "
                 + a("eg", "Energiegemeinschaft") + "."),
            ],
        ),
        _table_section(
            eyebrow="Energiegemeinschaft Netzkosten Ersparnis je Netzebene",
            h2="So rechnet der Energiegemeinschaft-Rechner: Zuordnungsquote, EG-Preis, Netzentgelt",
            intro=("Jede Position im Ergebnis folgt einer offenen Annahme. Quellen: E-Control (SNE-VO, Preisportal), oem-ag.at, Ratgeber "
                   "Netzkosten und Kosten von EBZ, Parlament und BMF (Abgaben). Stand November 2026, Abgaben mit Stand 2027."),
            headers=["Größe", "Rechenwert", "Herkunft"],
            rows=[
                ("Zuordnungsquote", "Vorgabe 50 %, 10 bis 100 % wählbar; zugeordnet = Überschuss bzw. Netzbezug mal Quote",
                 "Viertelstundenwerte des Smart Meters; statische und dynamische Zuteilung je Gemeinschaft, Standardlastprofil nicht modelliert"),
                ("EG-Preis Einspeisung (marktüblich 8 bis 12 ct)", f"{EBZ_EG['einsp_str']} ct (EBZ-Energiegemeinschaft) vorgegeben, änderbar; Differenz zu OeMAG {OEMAG_STR} ct",
                 f"OeMAG-Marktpreis September 2026 (Juli: {OEMAG_JULI_STR} ct, Oktober: {OEMAG_OKT_STR} ct), oem-ag.at"),
                ("Bezugspreis / Reststrom vom Lieferanten", f"{EBZ_EG['bezug_str']} ct EG-Bezug (EBZ-Energiegemeinschaft) gegenüber {LIEFERANT:g} ct* Energiepreis Lieferant",
                 "Konditionen EBZ Energie GmbH (Stand November 2026); Lieferantenpreis marktüblich, E-Control Preisportal"),
                ("Netznutzungsentgelt und Netzverlustentgelt", f"{_ct(NETZ_NE7)} ct je kWh (Netzebene 7: 8 + 0,7); in der EEG minus 57 % lokal, 28 % regional, 64 % Netzebene 4/5, 0 % österreichweit",
                 "geltende SNE-VO (E-Control) bis Ende 2026, Ratgeber Netzkosten; laut E-Control-Entwurf 2027 niedriger (49 % lokal, 22 % regional), Höhe legt die E-Control fest"),
                ("Elektrizitätsabgabe", f"{_ct(E_ABGABE)} ct (Normalsatz ab 2027) entfällt in der EEG, nicht in der BEG; 2026 befristet 0,1 ct Haushalte, 0,82 ct Unternehmen",
                 "Elektrizitätsabgabegesetz, Nationalratsbeschluss Dezember 2025 (Parlament)"),
                ("Erneuerbaren-Förderbeitrag", "nicht eingerechnet: 2027 laut Bundesregierung für alle Stromkunden ausgesetzt, daher kein EEG-Vorteil",
                 "BMF, Pressemeldung November 2026"),
                ("Servicegebühr", f"{EBZ_EG['service_str']} ct je zugeordneter kWh (Bezug und Einspeisung), änderbar; kein Monatsbeitrag",
                 "Konditionen EBZ Energie GmbH; andere Gemeinschaften verlangen oft 2 bis 8 € je Monat"),
                ("Nicht eingerechnet", "Umsatzsteuer 20 %, Einrichtungskosten, Eigendeckung durch eigenen Speicher, Peer-to-Peer-Verträge",
                 "konservative Rechnung; Vergleich: Benefit-Tool energiegemeinschaften.gv.at"),
            ],
            anchor="methodik",
        ),
        _table_section(
            eyebrow="Energiegemeinschaft Ersparnis in drei Beispielen",
            h2="Drei Beispiele: 1-Personen-Haushalt, 4-Personen-Haushalt, Betrieb",
            intro=("Jahresverbrauch 1.927 kWh (1 Person) und 4.725 kWh (4 Personen) laut E-Control, Betrieb mit 24.740 kWh und 70 Prozent "
                   "EG-Anteil. Alle drei als reine Abnehmer in einer lokalen EEG (Netzebene 7), gerechnet mit der Logik des Rechners.*"),
            headers=["Beispiel", "Netzbezug", "Zuordnung / zugeordnete kWh", "Energiepreis-Vorteil*", "Netzentgelt minus 57 %", "Abgaben entfallen",
                     "Servicegebühr", "Vorteil pro Jahr*"],
            rows=_eg_examples(),
            note=(f"*Konditionen der EBZ-Energiegemeinschaft: Bezug {EBZ_EG['bezug_str']} ct plus {EBZ_EG['service_str']} ct Servicegebühr statt {LIEFERANT:g} ct beim Lieferanten (Beispiel), Netzentgelt {_ct(NETZ_NE7)} ct minus 57 %, Elektrizitätsabgabe "
                  f"{_ct(E_ABGABE)} ct entfällt (Stand 2027; 2026 für Haushalte befristet 0,1 ct, für Betriebe 0,82 ct), Erneuerbaren-Förderbeitrag 2027 laut "
                  f"Bundesregierung ausgesetzt und daher nicht eingerechnet, netto ohne Umsatzsteuer. "
                  "Mit eigener PV-Anlage (etwa 10 kWp, 4.000 kWh Überschuss, 50 % zugeordnet) kommt die Einspeise-Differenz dazu: Bei "
                  f"{EBZ_EG['einsp_str']} ct abzüglich {EBZ_EG['service_str']} ct Servicegebühr ist sie gegenüber dem Marktpreis September 2026 negativ "
                  f"(rund minus {_eur(2000 * (OEMAG - EG_EINSP + SERVICE) / 100)}), gegenüber dem Oktober-Wert von {OEMAG_OKT_STR} ct deutlich "
                  f"(rund minus {_eur(2000 * (14.874 - EG_EINSP + SERVICE) / 100)}), gegenüber dem Juli-Wert positiv (rund plus "
                  f"{_eur(2000 * (EG_EINSP - SERVICE - 6.146) / 100)}), jeweils aufs Jahr hochgerechnet."),
            anchor="beispiele",
            white=False,
        ),
        _table_section(
            eyebrow="Energiegemeinschaft Strompreis im Detail",
            h2="Bisher vs. mit Energiegemeinschaft: die Rechnung je Kilowattstunde",
            intro=("Was ein Haushalt je bezogener Kilowattstunde zahlt, bisher beim Lieferanten und mit zugeordnetem EG-Strom in einer lokalen "
                   "Erneuerbare-Energie-Gemeinschaft. Netzebene 7, Netzentgelt-Rabatt laut SNE-VO bis Ende 2026, Abgaben Stand 2027, netto."),
            headers=["Position", "Bisher (Lieferant)", "Mit Energiegemeinschaft (lokal)", "Ersparnis"],
            rows=_eg_detail_rows(),
            note=("Richtwerte laut Ratgeber " + a("/energiegemeinschaft-netzkosten/", "Netzkosten in der Energiegemeinschaft") + " und "
                  + a("/energiegemeinschaft-kosten/", "Kosten und Abrechnung") + ". Regional: Netzentgelte minus 28 %, Netzebene 4/5: minus 64 %."),
            anchor="detail",
        ),
        C.split_section(
            left={
                "title": "Energiegemeinschaft Vorteile ohne eigene PV-Anlage: lohnt sich das?",
                "dark": True,
                "items": [
                    f"Ja, als Abnehmer: rund {_ct1(eg_vorteil_kwh('lokal'))} ct (lokal) bzw. {_ct1(eg_vorteil_kwh('regional'))} ct (regional) Ersparnis je zugeordneter kWh mit den Konditionen der EBZ-Energiegemeinschaft (Stand 2027)*",
                    "Keine Investition, kein Lieferantenwechsel: Der bisherige Versorger liefert, was die Gemeinschaft nicht deckt",
                    "Je mehr Tagesverbrauch (Homeoffice, Wärmepumpe, E-Auto), desto höher die Zuordnung",
                    "Rabatt nur im Nahbereich: Nahbereichsabfrage beim Netzbetreiber zuerst",
                    a("eg_privat", "EBZ-Energiegemeinschaft: Konditionen und Anmeldung"),
                ],
            },
            right={
                "title": "Energiegemeinschaft Einspeisetarif oder OeMAG-Einspeisung?",
                "items": [
                    f"OeMAG-Marktpreis schwankt monatlich: {OEMAG_JULI_STR} ct im Juli, {OEMAG_STR} ct im September, {OEMAG_OKT_STR} ct im Oktober 2026",
                    f"EG-Preis fix vereinbart, in der EBZ-Energiegemeinschaft {EBZ_EG['einsp_str']} ct netto (abzüglich {EBZ_EG['service_str']} ct Servicegebühr): in manchen Monaten über, im Herbst 2026 unter dem Marktpreis",
                    "Der OeMAG-Vertrag bleibt für den nicht zugeordneten Überschuss bestehen",
                    "Mit eigenem Speicher steigt die Eigendeckung, der Überschuss sinkt: erst Speicher, dann Gemeinschaft rechnen",
                    a("/oemag-einspeisetarif/", "OeMAG-Einspeisetarif aktuell"),
                ],
                "note": f"*Konditionen der EBZ-Energiegemeinschaft, Stand {EBZ_EG['stand']}, netto; Lieferantenpreis {LIEFERANT:g} ct als Beispiel. Der Vorteil für Erzeuger entsteht aus Planbarkeit und aus dem eigenen Bezug, nicht aus einem garantierten Mehrerlös.",
            },
        ),
        C.faq_section(EG_FAQ),
        C.linkgrid_section("Weiterlesen", [
            ("eg_privat", "EBZ-Energiegemeinschaft beitreten"),
            ("/energiegemeinschaft-beitreten/", "Energiegemeinschaft beitreten: Ablauf"),
            ("/energiegemeinschaft-vergleich/", "Energiegemeinschaften im Vergleich"),
            ("eg_gewerbe", "Energiegemeinschaft für Betriebe und Gemeinden"),
            ("/energiegemeinschaft-kosten/", "Kosten und Abrechnung"),
            ("/energiegemeinschaft-netzkosten/", "Netzentgelt-Rabatt nach Netzebene"),
            ("/energiegemeinschaft-nachteile/", "7 Nachteile ehrlich bewertet"),
            ("/oemag-einspeisetarif/", "OeMAG-Einspeisetarif aktuell"),
            ("/energiegemeinschaft-privat/", "Energiegemeinschaft privat"),
            ("solarrechner", "PV-Rechner"),
        ]),
        C.contact_section("Ergebnis prüfen lassen, kostenlos und ehrlich",
                          "Nennen Sie uns Zählpunkt, Postleitzahl und Verbrauch: Wir fragen den Nahbereich beim Netzbetreiber ab und nennen die echten Konditionen der Gemeinschaft in Ihrer Nähe.",
                          page_label="Energiegemeinschaft-Rechner"),
        C.finalcta("Vom Richtwert zur passenden Gemeinschaft",
                   "Nahbereichsabfrage in einem Werktag, Abrechnung über energyfamily, Beratung aus Villach für Kärnten und die Steiermark."),
        f"""
  <section class="section--tight" style="padding-bottom:40px">
    <div class="wrap">
      <p class="form-note">*Richtwerte, kein Angebot. Vorgaben: Konditionen der EBZ-Energiegemeinschaft (Erneuerbare-Energie-Gemeinschaft, Stand {EBZ_EG['stand']}): Bezug und Vergütung je {EBZ_EG['bezug_str']} ct, Servicegebühr {EBZ_EG['service_str']} ct je über die Gemeinschaft bezogener bzw. gehandelter kWh, netto exkl. Steuern und Abgaben; Lieferantenpreis {LIEFERANT:g} ct ist ein Beispielwert. OeMAG-Marktpreis September 2026: {OEMAG_STR} ct je kWh
      (Rechenwert, oem-ag.at); Juli 2026: {OEMAG_JULI_STR} ct, Oktober 2026: {OEMAG_OKT_STR} ct (Stand November 2026). Netzentgelt-Abschlag und Abgabenbefreiung derzeit nur für Mitglieder
      einer Erneuerbare-Energie-Gemeinschaft, nur für die zugeordnete Menge und nur im Nahbereich (lokal 57 %, regional 28 %,
      Netzebene 4/5 bis 64 %), Werte der geltenden SNE-VO (E-Control); ElWG-Übergangsphase laut Koordinationsstelle
      energiegemeinschaften.gv.at (FAQ zum ElWG), Stand November 2026. Abgaben mit Stand 2027: Elektrizitätsabgabe 1,5 ct
      (2026 befristet 0,1 ct für Haushalte, 0,82 ct für Unternehmen), Erneuerbaren-Förderbeitrag 2027 laut Bundesregierung ausgesetzt.
      Quellen Abgaben: <a href="https://www.parlament.gv.at/aktuelles/news/Nationalrat-beschliesst-Senkung-der-Elektrizitaetsabgabe" rel="noopener" target="_blank">Parlament: Senkung der Elektrizitätsabgabe</a>, <a href="https://www.bmf.gv.at/presse/pressemeldungen/2026/november-2026/oekostrompauschale.html" rel="noopener" target="_blank">BMF: Aussetzung Ökostrompauschale und Förderbeitrag 2027</a>.
      Fachlich geprüft von {AUTHOR}, {AUTHOR_ROLE}.</p>
    </div>
  </section>""",
    ])
    path = "/energiegemeinschaft-rechner/"
    title = "Energiegemeinschaft-Rechner: Ersparnis pro Jahr | EBZ"
    desc = ("Energiegemeinschaft-Rechner: Ersparnis pro Jahr aus günstigerem Bezug, bis zu 57 % weniger Netzentgelt im Nahbereich "
            "und EG-Preis statt OeMAG-Marktpreis.")
    html = page(title, desc, path, body, faq_jsonld_str=faq_jsonld(u(path), EG_FAQ), og_image=IMG["eg_drohne"])
    return write_page("energiegemeinschaft-rechner/index.html", html)


def build():
    errors = []
    errors += _solar_page()
    errors += _eg_page()
    return errors
