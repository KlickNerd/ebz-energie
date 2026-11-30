"""Leistungsseite EBZ-Energiegemeinschaft (/leistungen/energiegemeinschaft/).

Seit 30.11.2026 Beitrittsseite der EBZ-Energiegemeinschaft (Kunden-Mail an Bestandskunden): eine
Erneuerbare-Energie-Gemeinschaft (EEG), Registrierung und Abrechnung ueber energyfamily (efy.at).
Konditionen zentral in common.EBZ_EG: Bezug 9,90 ct, Verguetung 9,90 ct, Servicegebuehr 1,40 ct je ueber die
Gemeinschaft bezogener bzw. gehandelter kWh, alles netto exkl. Steuern und Abgaben. Hauptweg = Anmeldelink
(neuer Tab, Klickmessung data-track="eg-anmeldung" nur mit Einwilligung), zweiter Weg = Beratung (Formular), dazu
andere Formen des Energieteilens (P2P, GEA, eigene EEG), bei denen EBZ laut Kunde unterstuetzt.

Rechnungen: Python-Spiegel des EG-Rechners (pages/rechner.py, eg_calc), Servicegebuehr konservativ auf Bezug UND
Einspeisung (Annahme, beim Kunden offen). Lieferantenpreis 17 ct und Netzentgelt-Richtwerte bleiben Beispielwerte (*).
Offen beim Kunden: lokal oder regional, Netzgebiet, Preisbindung/Kuendigungsfrist -> nichts davon behaupten,
Nahbereich "prueft der Netzbetreiber bei der Anmeldung".

Pflicht: Netzentgelt-Rabatt 57 % lokal / 28 % regional NUR im Nahbereich (EEG), oesterreichweit = BEG ohne Rabatt,
netzuebergreifend voraussichtlich ab April 2027 (Faktenliste, Abschnitte "VERBINDLICH AB 20.11.2026").
energyfamily nur als Text-Badge (Logo-Freigabe offen). Die Ads-LP (pages/landingpages.py) nutzt body() und setzt den
Rechner hinter den Abschnitt mit <div class="steps">.
"""

import importlib.util
import os

from common import IMG, NAP, AUTHOR, AUTHOR_ROLE, EBZ_EG, EBZ_EG_LINK_ATTR, faq_jsonld, u, a, write_page, load_reviews, \
    eg_anmelden, tel_link
from layout import page
import components as C

_spec = importlib.util.spec_from_file_location("eg_privat_rechner", os.path.join(os.path.dirname(os.path.abspath(__file__)), "rechner.py"))
R = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(R)

PATH = "/leistungen/energiegemeinschaft/"
TITLE = "Energiegemeinschaft beitreten: 9,90 ct netto je kWh | EBZ"
DESC = ("EBZ-Energiegemeinschaft (EEG): Strom aus der Region für 9,90 ct netto je kWh beziehen oder PV-Überschuss "
        "einspeisen. Liefervertrag bleibt, Anmeldung online.")

OEMAG_OKT = "14,874"   # aktueller Wert, Stand November 2026
OEMAG_SEPT = "10,168"
OEMAG_JULI = "6,146"

B, E, SV = EBZ_EG["bezug_str"], EBZ_EG["einsp_str"], EBZ_EG["service_str"]
V_LOKAL, V_REG = R._ct1(R.eg_vorteil_kwh("lokal")), R._ct1(R.eg_vorteil_kwh("regional"))
EFY = EBZ_EG["anmelden"]


def _eur(v):
    return R._eur(v)


FAQ = [
    ("Was kostet der Strom in der EBZ-Energiegemeinschaft?",
     f"Strom aus der Gemeinschaft kostet {B} ct je kWh netto, dazu kommt eine Servicegebühr von {SV} ct je kWh, die nur auf "
     f"die über die Gemeinschaft bezogene bzw. gehandelte Menge verrechnet wird. Für Haushalte sind das mit 20 Prozent "
     f"Umsatzsteuer {EBZ_EG['bezug_brutto_str']} ct plus {EBZ_EG['service_brutto_str']} ct. Für diesen Strom sinkt in der "
     "Erneuerbare-Energie-Gemeinschaft zusätzlich das Netzentgelt (minus 57 Prozent lokal, minus 28 Prozent regional, Werte bis "
     "Ende 2026), und die Elektrizitätsabgabe entfällt. Gegenüber rund 17 ct* Energiepreis beim Lieferanten bleiben netto rund "
     f"{V_LOKAL} ct (lokal) bzw. {V_REG} ct (regional) je zugeordneter kWh (Abgaben Stand 2027)."),
    ("Was bekomme ich für meinen eingespeisten PV-Strom?",
     f"{E} ct je kWh netto für den Überschuss, der in der Gemeinschaft verbraucht wird; auf die gehandelte Menge fällt die "
     f"Servicegebühr von {SV} ct an. Der Preis ist fix, der OeMAG-Marktpreis schwankt: {OEMAG_JULI} ct im Juli, {OEMAG_SEPT} ct "
     f"im September, {OEMAG_OKT} ct im Oktober 2026. Im Herbst 2026 lag der Marktpreis also darüber, im Sommer darunter. Was die "
     "Gemeinschaft nicht abnimmt, geht wie bisher an Ihren OeMAG- oder Abnahmevertrag. Der sichere Vorteil für Erzeuger liegt "
     "beim eigenen Bezug am Abend und im Winter."),
    ("Muss ich meinen Stromanbieter wechseln?",
     "Nein. Ihr bestehender Stromliefervertrag bleibt unverändert. Sollte einmal nicht genügend Strom aus der Energiegemeinschaft "
     "verfügbar sein, etwa nachts oder im Winter, werden Sie wie gewohnt von Ihrem bisherigen Energieversorger beliefert."),
    ("Wer kann der EBZ-Energiegemeinschaft beitreten?",
     "Haushalte mit und ohne Photovoltaikanlage, Mieter mit eigenem Zählpunkt, kleine und mittlere Unternehmen, Gemeinden und "
     "Vereine. Weil die EBZ-Energiegemeinschaft eine Erneuerbare-Energie-Gemeinschaft ist, muss Ihr Zählpunkt im Nahbereich der "
     "Gemeinschaft liegen. Das prüft der Netzbetreiber bei der Anmeldung. Voraussetzung ist ein Smart Meter mit aktivierten "
     "Viertelstundenwerten."),
    ("Wie melde ich mich an?",
     "In vier Schritten: Registrierungslink öffnen, auf der Plattform unseres Abrechnungspartners energyfamily registrieren, "
     "Daten ergänzen (vor allem die 33-stellige Zählpunktnummer von der Stromrechnung) und die Teilnahme bestätigen. Nach der "
     "Freigabe Ihres Smart Meters durch den Netzbetreiber sind Sie Teil der Gemeinschaft. Bei Fragen helfen wir Ihnen gerne bei "
     "der Anmeldung."),
    ("Brauche ich eine eigene PV-Anlage?",
     "Nein. Sie können einfach regional erzeugten Strom beziehen. Mit eigener Anlage sind Sie Erzeuger und Abnehmer zugleich: "
     "Ihr Überschuss geht tagsüber in die Gemeinschaft, abends beziehen Sie Strom aus ihr."),
    ("Was, wenn mein Zählpunkt nicht im Nahbereich liegt?",
     "Dann gibt es andere Formen des Energieteilens, bei deren Umsetzung wir Sie unterstützen: den Peer-to-Peer-Vertrag direkt "
     "mit einer Person, die Gemeinschaftliche Erzeugungsanlage im Mehrparteienhaus oder eine eigene Erneuerbare-Energie-"
     "Gemeinschaft in Ihrem Ort. Strom österreichweit teilen geht über eine Bürgerenergiegemeinschaft, aber ohne "
     "Netzentgelt-Rabatt und über mehrere Netzbetreiber hinweg laut Koordinationsstelle voraussichtlich erst ab April 2027."),
    ("Welche Änderungen gelten für Energiegemeinschaften ab Oktober 2026?",
     "Seit 1. Oktober 2026 gelten die Regeln des Elektrizitätswirtschaftsgesetzes (ElWG) zur gemeinsamen Energienutzung mit fünf "
     "Modellen: Gemeinschaftliche Erzeugungsanlage, Erneuerbare-Energie-Gemeinschaft (EEG), Bürgerenergiegemeinschaft, "
     "Peer-to-Peer-Vertrag und Eigenversorgungsanlage. Den reduzierten Netzarbeitspreis bekommen von Oktober bis Dezember 2026 "
     "nur Mitglieder lokaler und regionaler EEGs, also auch die EBZ-Energiegemeinschaft; die Höhe ab 2027 legt die E-Control per "
     "Verordnung fest. Bestehende Gemeinschaften werden ins neue System übergeführt."),
    ("Kann ich zusätzlich an einer anderen Gemeinschaft teilnehmen?",
     "Ja. Seit dem ElWG darf jeder Zählpunkt an bis zu fünf Bürgerenergie-Modellen teilnehmen, ein Teilnahmefaktor (in Summe "
     "höchstens 100 Prozent) legt fest, welcher Anteil wohin geht. Liegen die Zählpunkte bei verschiedenen Netzbetreibern, ist das "
     "laut Koordinationsstelle voraussichtlich erst ab April 2027 umsetzbar."),
]


def _konditionen():
    rows = [
        ("Strombezug aus der Gemeinschaft", f"<b>{B} ct/kWh</b>", f"{EBZ_EG['bezug_brutto_str']} ct/kWh",
         "zugeordneter Strom, den Sie aus der Gemeinschaft beziehen"),
        ("Vergütung für eingespeisten Strom", f"<b>{E} ct/kWh</b>", "netto, Umsatzsteuer je nach Ihrer Steuerpflicht",
         "Überschuss Ihrer PV-Anlage, der in der Gemeinschaft verbraucht wird"),
        ("Servicegebühr", f"<b>{SV} ct/kWh</b>", f"{EBZ_EG['service_brutto_str']} ct/kWh",
         "ausschließlich die über die Gemeinschaft bezogene bzw. gehandelte Energiemenge"),
        ("Netzentgelt für den EG-Strom", "minus 57 % lokal, minus 28 % regional", "verrechnet der Netzbetreiber",
         "Erneuerbare-Energie-Gemeinschaft im Nahbereich, Werte der SNE-VO bis Ende 2026"),
        ("Elektrizitätsabgabe für den EG-Strom", "entfällt", "2026 für Haushalte befristet 0,1 ct, ab 2027 wieder 1,5 ct",
         "Befreiung für Erneuerbare-Energie-Gemeinschaften"),
        ("Reststrom", "bisheriger Tarif", "Ihr Liefervertrag bleibt", "wenn nicht genügend Gemeinschaftsstrom verfügbar ist"),
    ]
    trs = "".join(f"<tr><td class=\"hl\">{p}</td><td>{n}</td><td>{b}</td><td>{g}</td></tr>" for p, n, b, g in rows)
    return f"""
  <section class="section" id="konditionen" style="background:#fff;border-block:1px solid var(--line)">
    <div class="wrap">
      <p class="eyebrow center eg-reveal">Konditionen der EBZ-Energiegemeinschaft · Stand {EBZ_EG['stand']}</p>
      <h2 class="center eg-reveal">Unsere Konditionen: {B} ct Bezug, {E} ct Vergütung, {SV} ct Servicegebühr</h2>
      <p class="lead center eg-reveal" style="max-width:72ch;margin-inline:auto">Erzeuger und Verbraucher bekommen denselben
      Preis je Kilowattstunde. Die Servicegebühr für Plattform und Abrechnung fällt nur auf den Strom an, der tatsächlich
      über die Gemeinschaft läuft.</p>
      <div class="art-tablewrap eg-reveal" style="margin-top:32px">
        <table class="art-table">
          <thead><tr><th>Position</th><th>netto</th><th>brutto (Haushalte, 20 % USt)</th><th>gilt für</th></tr></thead>
          <tbody>{trs}</tbody>
        </table>
      </div>
      <p class="form-note center eg-reveal" style="margin-top:18px">Die angegebenen Preise verstehen sich exklusive gesetzlicher
      Steuern und Abgaben. Die Servicegebühr wird ausschließlich auf die über die Energiegemeinschaft bezogene bzw. gehandelte
      Energiemenge verrechnet. Netzentgelt-Abschlag laut Systemnutzungsentgelte-Verordnung der E-Control, gilt nur für die
      zugeordnete Menge im Nahbereich.</p>
      <div class="center eg-reveal" style="margin-top:26px">
        {eg_anmelden("Jetzt anmelden")}
        {a('#rechenbeispiel', 'Was bringt mir das?', cls='btn btn--ghost btn--lg')}
      </div>
    </div>
  </section>"""


def _rechenbeispiel():
    """Zwei Beispielhaushalte mit den EBZ-Konditionen, gerechnet mit der Logik des EG-Rechners."""
    ab_l = R.eg_calc(0, 4725, 0.5, "lokal")
    ab_r = R.eg_calc(0, 4725, 0.5, "regional")
    pv_l = R.eg_calc(4000, 2000, 0.5, "lokal")
    pv_r = R.eg_calc(4000, 2000, 0.5, "regional")
    zug_u = pv_l["zug_u"]
    einsp = {m: zug_u * (EBZ_EG["einsp"] - w) / 100 for m, w in (("juli", 6.146), ("sept", 10.168), ("okt", 14.874))}

    def sg(v):
        return ("plus " if v >= 0 else "minus ") + _eur(abs(v))

    rows = [
        ("Ausgangslage",
         "4.725 kWh Netzbezug (4 Personen), 50 % zugeordnet: 2.363 kWh aus der Gemeinschaft",
         "10 kWp, 4.000 kWh Überschuss und 2.000 kWh Netzbezug, je 50 % zugeordnet: 2.000 kWh eingespeist, 1.000 kWh bezogen"),
        (f"Energiepreis: {B} ct statt 17 ct* beim Lieferanten",
         f"<b>{_eur(ab_l['energie'])}</b>", f"<b>{_eur(pv_l['energie'])}</b>"),
        ("Netzentgelt minus 57 % lokal / minus 28 % regional",
         f"<b>{_eur(ab_l['netz'])}</b> / {_eur(ab_r['netz'])}", f"<b>{_eur(pv_l['netz'])}</b> / {_eur(pv_r['netz'])}"),
        ("Elektrizitätsabgabe 1,5 ct entfällt (Stand 2027)",
         f"<b>{_eur(ab_l['abgabe'])}</b>", f"<b>{_eur(pv_l['abgabe'])}</b>"),
        (f"Einspeisung: {E} ct statt OeMAG-Marktpreis ({OEMAG_JULI} ct Juli, {OEMAG_SEPT} ct September, {OEMAG_OKT} ct Oktober 2026)",
         "entfällt",
         f"{sg(einsp['juli'])} (Juli-Wert), {sg(einsp['sept'])} (September-Wert), {sg(einsp['okt'])} (Oktober-Wert)"),
        (f"Servicegebühr {SV} ct auf bezogene und eingespeiste kWh",
         f"minus {_eur(ab_l['service'])}", f"minus {_eur(pv_l['service'])}"),
        ("Vorteil im Jahr, netto",
         f"<b>rund {_eur(ab_l['gesamt'])}</b> lokal, rund {_eur(ab_r['gesamt'])} regional",
         f"<b>rund {_eur(pv_l['gesamt'] - pv_l['mehr'] + einsp['sept'])}</b> lokal mit dem September-Wert, "
         f"rund {_eur(pv_r['gesamt'] - pv_r['mehr'] + einsp['sept'])} regional; je nach Marktpreis "
         f"{sg(pv_l['gesamt'] - pv_l['mehr'] + einsp['okt'])} (Oktober-Wert) bis {sg(pv_l['gesamt'] - pv_l['mehr'] + einsp['juli'])} (Juli-Wert), lokal"),
    ]
    trs = "".join(f"<tr><td>{p}</td><td class=\"hl\">{m}</td><td class=\"hl\">{o}</td></tr>" for p, m, o in rows)
    return f"""
  <section class="section" id="rechenbeispiel">
    <div class="wrap">
      <p class="eyebrow center eg-reveal">Energiegemeinschaft Strompreis: was Sie zahlen und bekommen</p>
      <h2 class="center eg-reveal">Rechenbeispiel: ein Jahr in der EBZ-Energiegemeinschaft</h2>
      <p class="lead center eg-reveal" style="max-width:72ch;margin-inline:auto">Vergünstigt wird nur Strom,
      der in derselben Viertelstunde in der Gemeinschaft erzeugt und verbraucht wird (Zuordnungsquote: etwa 25 % ohne
      Tagesverbrauch, 40 bis 60 % mit Wärmepumpe, E-Auto oder Homeoffice*). Wo die Grenzen liegen, bewertet der Ratgeber
      {a('/energiegemeinschaft-nachteile/', 'Nachteile einer Energiegemeinschaft')}.</p>
      <div class="art-tablewrap eg-reveal" style="margin-top:32px">
        <table class="art-table">
          <thead><tr><th>Position</th><th>Haushalt ohne PV-Anlage</th><th>Haushalt mit 10-kWp-Anlage</th></tr></thead>
          <tbody>{trs}</tbody>
        </table>
      </div>
      <p class="form-note center eg-reveal" style="margin-top:18px">Konditionen der EBZ-Energiegemeinschaft (Stand
      {EBZ_EG['stand']}, netto): Bezug und Vergütung {B} ct, Servicegebühr {SV} ct, im Beispiel auf bezogene und eingespeiste
      Kilowattstunden gerechnet. *Beispielwerte: Lieferantenpreis 17 ct, Netznutzung 8 ct und Netzverlust 0,7 ct je kWh
      (Netzebene 7, Richtwerte 2026), Netzentgelt-Abschlag laut geltender SNE-VO. Abgaben mit Stand 2027: Elektrizitätsabgabe
      1,5 ct (2026 für Haushalte befristet 0,1 ct), den Erneuerbaren-Förderbeitrag setzt die Bundesregierung 2027 für alle
      Stromkunden aus, er ist daher nicht eingerechnet. Die Einspeise-Spanne rechnet einzelne Monatswerte des OeMAG-Marktpreises
      aufs Jahr hoch; die OeMAG vergütet jeden Monat zum jeweiligen Marktpreis. Umsatzsteuer nicht eingerechnet.</p>
      <div class="center eg-reveal" style="margin-top:26px">
        {a('eg_rechner', 'Mit eigenen Zahlen rechnen: Energiegemeinschaft-Rechner', cls='btn btn--primary btn--lg')}
        {a('/energiegemeinschaft-netzkosten/', 'Rechnung Position für Position', cls='btn btn--ghost btn--lg')}
      </div>
    </div>
  </section>"""


def _anmelden_band():
    return f"""
  <section class="section" id="anmelden">
    <div class="wrap" style="max-width:860px">
      <div class="form-card eg-reveal" style="text-align:center">
        <p class="eyebrow">Jetzt direkt anmelden</p>
        <h2>In wenigen Minuten registriert</h2>
        <p class="lead">Der Link führt zur Registrierung der EBZ-Energiegemeinschaft bei unserem Abrechnungspartner
        energyfamily. Halten Sie Ihre Stromrechnung mit der Zählpunktnummer bereit.</p>
        <div style="display:flex;flex-wrap:wrap;gap:12px;justify-content:center;margin-top:18px">
          {eg_anmelden("Jetzt anmelden")}
          {tel_link(cls='btn btn--ghost btn--lg', label='☎ ' + NAP['phone_display'])}
        </div>
        <p class="form-note" style="margin-top:14px">Der Link öffnet die Plattform energyfamily in einem neuen Tab. Ob Ihr Zählpunkt
        im Nahbereich der Gemeinschaft liegt, prüft der Netzbetreiber bei der Anmeldung.</p>
      </div>
    </div>
  </section>"""


def body():
    """Inhalt der Seite (auch fuer die Ads-Landingpage unter der alten Adresse, siehe pages/landingpages.py)."""
    rating, count, reviews = load_reviews()
    body = "".join([
        C.hero(
            eyebrow="EBZ-Energiegemeinschaft · Erneuerbare-Energie-Gemeinschaft · mit oder ohne PV-Anlage",
            h1=f"Energie&shy;gemeinschaft beitreten: Strom aus der Region für {B} ct netto je kWh",  # &shy;: 52px-Hero bricht sonst mitten im Wort
            lead=("Die EBZ-Energiegemeinschaft ist eine Erneuerbare-Energie-Gemeinschaft (EEG). Sie beziehen Solarstrom aus "
                  f"PV-Anlagen in Ihrer Nähe oder geben Ihren Überschuss in die Gemeinschaft, jeweils zu {B} ct netto je kWh. "
                  "Ihr Stromliefervertrag bleibt unverändert, für den Gemeinschaftsstrom sinkt das Netzentgelt. Die Anmeldung "
                  "läuft online über unseren Abrechnungspartner energyfamily."),
            badges=[(f"{B} ct", "Bezug netto je kWh"),
                    (f"{E} ct", "Vergütung netto je kWh"),
                    (f"{SV} ct", "Servicegebühr nur auf EG-Strom")],
            img=IMG["eg_drohne"],
            img_alt="Ortschaft mit Photovoltaik auf mehreren Dächern, typisches Netzgebiet einer lokalen Energiegemeinschaft",
            float_num=rating,
            float_label=f"aus {count} Google Bewertungen" if count else "auf Google",
            cta_primary=(EFY, "Jetzt anmelden"),
            cta_secondary=("#konditionen", "Konditionen ansehen"),
        ),
        C.kpis([
            (f"{B} ct", "Bezug und Vergütung, netto je kWh"),
            ("bis zu 57 %", "weniger Netzentgelt auf EG-Strom (regional 28 %)"),
            (f"{V_LOKAL} ct", "Vorteil je zugeordneter kWh als Abnehmer (lokal)*"),
            ("Kein Wechsel", "Ihr Stromliefervertrag bleibt bestehen"),
        ]),
        _konditionen(),
        C.text_block(
            eyebrow="Kurz erklärt",
            h2="Was ist die EBZ-Energiegemeinschaft und wer kann mitmachen?",
            paragraphs=[
                ("Eine Energiegemeinschaft ist ein Zusammenschluss von mindestens zwei Teilnehmern, die Solarstrom über das "
                 "öffentliche Netz teilen. Der Netzbetreiber misst Erzeugung und Verbrauch über den Smart Meter in "
                 "Viertelstundenwerten und ordnet zu, was zeitgleich erzeugt und verbraucht wird. Die EBZ-Energiegemeinschaft "
                 "ist eine Erneuerbare-Energie-Gemeinschaft (EEG): Für den zugeordneten Strom sinkt das Netznutzungsentgelt im "
                 "Nahbereich um 57 Prozent (lokal) oder 28 Prozent (regional), und die Elektrizitätsabgabe entfällt (Quellen: "
                 "E-Control SNE-VO, energiegemeinschaften.gv.at, Stand November 2026)."),
                ("Mitmachen können Haushalte mit und ohne PV-Anlage, Mieter mit eigenem Zählpunkt, kleine und mittlere "
                 "Unternehmen, Gemeinden und Vereine, deren Zählpunkt im Nahbereich der Gemeinschaft liegt. Das prüft der "
                 "Netzbetreiber bei der Anmeldung. Sie brauchen einen Smart Meter mit aktivierten Viertelstundenwerten (ein "
                 "früheres Opt-out muss zurückgenommen werden). Seit dem ElWG gibt es neben der EEG vier weitere Modelle, darunter "
                 + a("/peer-to-peer-strom/", "Peer-to-Peer-Verträge") + " und die "
                 + a("/gemeinschaftliche-erzeugungsanlage/", "Gemeinschaftliche Erzeugungsanlage") + "; einen Überblick gibt "
                 "der Leitartikel " + a("eg", "Energiegemeinschaft in Österreich") + ", den Ablauf im Detail der Ratgeber "
                 + a("/energiegemeinschaft-beitreten/", "Energiegemeinschaft beitreten") + "."),
            ],
        ),
        C.split_section(
            left={
                "title": "Ich habe keine PV-Anlage: Strom aus der Region beziehen",
                "dark": True,
                "items": [
                    f"{B} ct netto je kWh plus {SV} ct Servicegebühr, nur auf den Strom aus der Gemeinschaft",
                    "Bis zu 57 % weniger Netznutzungsentgelt auf den EG-Strom (regional 28 %), Elektrizitätsabgabe entfällt",
                    f"Vorteil rund {V_LOKAL} ct (lokal) bzw. {V_REG} ct (regional) je zugeordneter kWh gegenüber 17 ct* beim Lieferanten",
                    "Keine Investition, kein Lieferantenwechsel: Was die Gemeinschaft nicht deckt, liefert Ihr bisheriger Versorger",
                    "Je mehr Verbrauch tagsüber (Homeoffice, Wärmepumpe, E-Auto), desto mehr wird zugeordnet",
                ],
            },
            right={
                "title": "Ich habe eine PV-Anlage: Überschuss in die Gemeinschaft",
                "items": [
                    f"{E} ct netto je kWh für den Überschuss, den die Gemeinschaft abnimmt; {SV} ct Servicegebühr auf die gehandelte Menge",
                    f"Ehrlich: Der OeMAG-Marktpreis lag 2026 zwischen {OEMAG_JULI} ct (Juli) und {OEMAG_OKT} ct (Oktober). Im Herbst bringt die OeMAG mehr, im Sommer die Gemeinschaft",
                    "Der EG-Preis ist fix, Ihr OeMAG- oder Abnahmevertrag bleibt für den Rest bestehen",
                    "Abends und im Winter beziehen Sie selbst aus der Gemeinschaft, mit Netzentgelt-Rabatt",
                    "Speicher und Energiemanagement auf die Gemeinschaft abgestimmt: " + a("/energiemanagementsystem/", "EMS"),
                ],
                "note": "*Lieferantenpreis 17 ct netto als Beispielwert, Abgaben Stand 2027. Konditionen der EBZ-Energiegemeinschaft netto, Stand November 2026.",
            },
        ),
        C.problem_compare(
            eyebrow="Wo der Vorteil entsteht",
            h2="Was eine Kilowattstunde kostet: Lieferant oder EBZ-Energiegemeinschaft",
            intro=("Je bezogener Kilowattstunde zahlen Sie beim Lieferanten den Energiepreis (im Beispiel 17 ct*), rund 8,7 ct "
                   "Netznutzungs- und Netzverlustentgelt und ab 2027 wieder 1,5 ct Elektrizitätsabgabe (Netzebene 7, netto). "
                   f"Aus der EBZ-Energiegemeinschaft sind es {B} ct plus {SV} ct Servicegebühr, das Netzentgelt sinkt um 57 % "
                   "(lokal) oder 28 % (regional), die Elektrizitätsabgabe entfällt."),
            bars=[
                ("Lieferant: Energie, Netzentgelt, Abgabe (Stand 2027)", 100, "bad", "rund 27,2 ct"),
                ("EBZ-Energiegemeinschaft, regional", round(100 * (27.2 - R.eg_vorteil_kwh("regional")) / 27.2), "good",
                 f"rund {R._ct1(27.2 - R.eg_vorteil_kwh('regional'))} ct"),
                ("EBZ-Energiegemeinschaft, lokal", round(100 * (27.2 - R.eg_vorteil_kwh("lokal")) / 27.2), "good",
                 f"rund {R._ct1(27.2 - R.eg_vorteil_kwh('lokal'))} ct"),
            ],
            aside=("Ihre Vorteile auf einen Blick", [
                ("⌖", "Strom aus der Region", "Zugeordnet wird Solarstrom aus PV-Anlagen der Gemeinschaft, viertelstundengenau gemessen."),
                ("€", "Fixe Preise, offen genannt", f"{B} ct Bezug, {E} ct Vergütung, {SV} ct Servicegebühr, netto."),
                ("◇", "Weniger Netzentgelt", "Minus 57 % lokal oder 28 % regional auf den EG-Strom, die Elektrizitätsabgabe entfällt."),
                ("⌂", "Liefervertrag bleibt", "Reicht der Gemeinschaftsstrom nicht, liefert Ihr bisheriger Versorger wie gewohnt."),
            ]),
        ),
        _rechenbeispiel(),
        C.steps_section(
            eyebrow="So einfach geht es",
            h2="Der EBZ-Energiegemeinschaft beitreten: 4 Schritte",
            steps=[
                ("Link öffnen",
                 "Klicken Sie auf „Jetzt anmelden“. Sie landen auf der Registrierung der EBZ-Energiegemeinschaft bei energyfamily.",
                 "1 Minute"),
                ("Registrieren",
                 "Legen Sie auf der Plattform Ihr Konto an.",
                 "5 Minuten"),
                ("Daten ergänzen und bestätigen",
                 "Zählpunktnummer (33-stellig, beginnt mit AT, steht auf der Stromrechnung), Adresse und, falls vorhanden, Ihre "
                 "PV-Anlage eintragen. Dann bestätigen Sie die Teilnahme.",
                 "10 Minuten"),
                ("Freigabe durch den Netzbetreiber",
                 "Nach der Freigabe Ihres Smart Meters durch den Netzbetreiber sind Sie Teil der Gemeinschaft. In der "
                 "energyfamily-App sehen Sie monatlich, was Sie bezogen oder geliefert haben.",
                 "nach Freigabe"),
            ],
        ),
        _anmelden_band(),
        C.cards_section(
            eyebrow="Peer-to-Peer, GEA, eigene Gemeinschaft",
            h2="Lieber eine andere Form des Energieteilens?",
            intro=("Ihr Zählpunkt liegt nicht im Nahbereich, Sie wollen Strom gezielt an eine Person weitergeben oder im "
                   "Mehrparteienhaus teilen? Wir beraten Sie zu den anderen Modellen des ElWG und unterstützen Sie bei der "
                   "Umsetzung. " + a("kontakt", "Beratung anfragen") + " oder anrufen: " + tel_link() + "."),
            cards=[
                {"ic": "⇄", "title": "Peer-to-Peer-Vertrag (P2P)",
                 "text": "Strom direkt an eine Person verkaufen oder verschenken, etwa an Nachbarn oder Familie, ohne Verein. In der Übergangsphase nur mit Zählpunkten beim selben Netzbetreiber.",
                 "link_key": "/peer-to-peer-strom/", "link_text": "Peer-to-Peer-Strom erklärt"},
                {"ic": "⌂", "title": "Gemeinschaftliche Erzeugungsanlage (GEA)",
                 "text": "Eine PV-Anlage auf dem Mehrparteienhaus versorgt mehrere Wohnungen im selben Gebäude, ohne Umweg über das öffentliche Netz.",
                 "link_key": "/gemeinschaftliche-erzeugungsanlage/", "link_text": "GEA im Mehrparteienhaus"},
                {"ic": "◎", "title": "Eigene Erneuerbare-Energie-Gemeinschaft",
                 "text": "Für Gemeinden, Betriebe oder eine Siedlung: eine eigene EEG im Nahbereich, mit Netzentgelt-Rabatt und Abrechnung über energyfamily.",
                 "link_key": "eg_gewerbe", "link_text": "Für Betriebe und Gemeinden"},
            ],
        ),
        C.media_text(
            eyebrow="Noch keine PV-Anlage?",
            h2="Als Erzeuger in die Gemeinschaft: PV-Anlage von EBZ",
            paragraphs=[
                ("Wer selbst erzeugt, nutzt den Solarstrom zuerst im eigenen Haus, gibt den Überschuss tagsüber an die "
                 "Gemeinschaft und bezieht abends aus ihr. EBZ plant und montiert Ihre Photovoltaikanlage mit Speicher in "
                 "Kärnten und der Steiermark. Gefördert wird die Anlage: In Kärnten mit 3.000 € Pauschale für Neuanlagen ab "
                 "5 kWp mit 5 kWh Speicher, die Steiermark zahlt derzeit keine PV-Landesförderung. Ab 2027 plant der Bund laut "
                 "BMWET eine Systemförderung für Speicher mit intelligenter Steuerung."),
            ],
            img=IMG["gen_eigenheim"],
            alt="Einfamilienhaus mit Photovoltaikanlage, Erzeuger in einer Energiegemeinschaft",
            bullets=[
                a("photovoltaik", "Photovoltaik von EBZ") + ": 10 kWp mit Speicher rund 15.000 bis 22.000 € vor Förderung",
                a("foerderung_kaernten", "Kärnten: 3.000 € Landespauschale") + " für PV mit Speicher",
                a("/ems-foerderung/", "EMS-Förderung des Klimafonds") + " bis 600 € für Haushalte",
                a("finanzierung", "Finanzierung") + " ab 147 € im Monat inkl. Speicher, Eigentum ab Tag 1",
            ],
            reverse=True,
            cta=("photovoltaik", "PV-Anlage anfragen"),
        ),
        C.facts_panel(
            eyebrow="Rechtsrahmen seit 1. Oktober 2026",
            h2="Was das ElWG für Energiegemeinschaften regelt",
            intro=("Mit 1. Oktober 2026 gelten die Bestimmungen des Elektrizitätswirtschaftsgesetzes zur gemeinsamen "
                   "Energienutzung. Bestehende Gemeinschaften laufen weiter und werden ins neue System übergeführt (Quelle: "
                   "Koordinationsstelle, "
                   '<a href="https://energiegemeinschaften.gv.at/faqs-zum-elwg/" target="_blank" rel="noopener">FAQ zum ElWG</a>'
                   ", Stand November 2026)."),
            rows=[
                ("Fünf Modelle", "GEA im Mehrparteienhaus, EEG, Bürgerenergiegemeinschaft (BEG), Peer-to-Peer-Vertrag (P2P) und Eigenversorgungsanlage (EVA); je Zählpunkt bis zu 5 Modelle, Teilnahmefaktor in Summe höchstens 100 %"),
                ("Netzentgelt-Rabatt 2026", "Von Oktober bis Dezember 2026 nur für Mitglieder lokaler und regionaler EEGs wie der EBZ-Energiegemeinschaft; für BEG, P2P und EVA im Nahbereich voraussichtlich ab 1. Jänner 2027"),
                ("Netzentgelte ab 1. Jänner 2027", "Die Abschläge legt die E-Control per Verordnung (SNE-VO) neu fest; laut E-Control-Entwurf für 2027 49 % lokal, 22 % bzw. 58 % regional (Entwurf)"),
                ("Abgaben", "Die Elektrizitätsabgabe entfällt nur in der EEG: 2026 für Haushalte befristet 0,1 ct, ab 2027 wieder 1,5 ct je kWh. Den Erneuerbaren-Förderbeitrag setzt die Bundesregierung 2027 für alle Stromkunden aus"),
                ("Übergangsphase", "Neue Zuordnungen vorübergehend nur mit Zählpunkten beim selben Netzbetreiber, netzübergreifend und österreichweit voraussichtlich ab April 2027"),
                ("Ihre Voraussetzungen", "Eigener Zählpunkt, Smart Meter mit Viertelstundenwerten, Anschluss im Nahbereich der Gemeinschaft"),
            ],
            actions=[("ElWG-Änderungen im Leitartikel", "/energiegemeinschaft/#elwg", "")],
        ),
        C.facts_panel(
            eyebrow="Abrechnung und Verwaltung",
            h2="Abrechnung über unseren Partner energyfamily",
            intro=('<span class="hero__badge" style="background:var(--petrol);color:#fff"><b>Partner</b> energyfamily</span><br>'
                   "Registrierung, Verwaltung und Abrechnung der EBZ-Energiegemeinschaft laufen über die österreichische "
                   "Plattform energyfamily. Sie sehen monatlich in der App, was Sie geliefert oder bezogen haben, Gutschrift und "
                   "Rechnung laufen automatisch."),
            rows=[
                ("Plattform", "energyfamily, Datenverarbeitung in Österreich, DSGVO-konform"),
                ("Erfahrung", "rund 330 Gemeinschaften, rund 15.000 Nutzer"),
                ("Laufende Kosten", f"Servicegebühr {SV} ct netto je über die Gemeinschaft bezogener bzw. gehandelter kWh"),
                ("Anmeldung", "online über den Registrierungslink, auf Wunsch mit Unterstützung durch EBZ"),
            ],
            actions=[("Jetzt anmelden", EFY, " " + EBZ_EG_LINK_ATTR),
                     ("Kosten und Abrechnung im Detail", "/energiegemeinschaft-kosten/", "")],
        ),
        C.why_section(
            eyebrow="Ihr Partner vor Ort",
            h2="Warum die EBZ-Energiegemeinschaft",
            items=[
                ("⌂", "Regional verankert", "Sitz in Villach, Beratung und Betreuung in Kärnten und der Steiermark. Ansprechpartner statt Hotline."),
                ("€", "Offene Preise", f"{B} ct Bezug, {E} ct Vergütung, {SV} ct Servicegebühr, netto. Keine Rechnung mit Unbekannten."),
                ("✓", "Hilfe bei der Anmeldung", "Fragen zu Zählpunkt, Smart Meter oder Registrierung klären wir am Telefon."),
                ("☀", "Alles aus einer Hand", "PV-Anlage, Speicher, Wärmepumpe und Energiegemeinschaft vom selben Ansprechpartner, umgesetzt von zertifizierten Fachkräften."),
                ("⇄", "Auch P2P, GEA und EEG", "Passt die EBZ-Energiegemeinschaft nicht, unterstützen wir Sie bei einer anderen Form des Energieteilens."),
                ("◇", "Ehrliche Zahlen", "Wir rechnen mit der ganzen Spanne des OeMAG-Marktpreises. Was sich nicht rechnet, sagen wir."),
            ],
        ),
        C.founder_block(
            "Der Marktpreis sprang heuer zwischen sechs und fast fünfzehn Cent. In der Energiegemeinschaft bleibt der Strom im Ort, "
            "der Preis ist planbar, und der Mehrwert bleibt bei Ihnen und Ihren Nachbarn."
        ),
        C.reference_cards(
            eyebrow="Aus der Praxis",
            h2="Anlagen, die Gemeinschaften tragen",
            intro="Der stärkste Teilnehmer einer Energiegemeinschaft ist ein guter Erzeuger. Drei Anlagen aus über 300 Projekten.",
            items=[
                {"img": IMG["ref_villach"], "alt": "Photovoltaikanlage auf einem Einfamilienhaus in Villach",
                 "title": "Einfamilienhaus, Villach", "specs": "10 kWp Ost-West mit Notstrom, rund 11.000 kWh im Jahr.",
                 "result": "rund 80 %", "result_sub": "weniger Stromkosten"},
                {"img": IMG["ref_krumpendorf"], "alt": "Photovoltaikanlage auf einem Mehrparteienhaus in Krumpendorf",
                 "title": "Mehrparteienhaus, Krumpendorf", "specs": "25 kWp mit 25 kWh Speicher und Notstrom.",
                 "result": "4 Tage", "result_sub": "Bauzeit"},
                {"img": IMG["gewerbe_dach"], "alt": "Große Photovoltaikanlage auf einem Gewerbedach in Oberösterreich",
                 "title": "Gewerbe, Oberösterreich", "specs": "40 kWp Ost-West, 40 kWh Speicher, rund 40.000 kWh im Jahr.",
                 "result": "13.500 €", "result_sub": "Ersparnis pro Jahr"},
            ],
        ),
        C.reviews_slider(reviews, rating, count),
        C.faq_section(FAQ),
        C.linkgrid_section("Ratgeber rund um die Energiegemeinschaft", [
            ("eg", "Energiegemeinschaft: der Leitartikel"),
            ("eg_rechner", "Energiegemeinschaft-Rechner"),
            ("/energiegemeinschaft-beitreten/", "Beitreten: Ablauf, Dauer, Unterlagen"),
            ("/energiegemeinschaft-vergleich/", "Energiegemeinschaften im Vergleich"),
            ("/energiegemeinschaft-kosten/", "Kosten und Abrechnung"),
            ("/energiegemeinschaft-netzkosten/", "Netzkosten im Detail"),
            ("/energiegemeinschaft-kaernten/", "Energiegemeinschaft Kärnten"),
            ("/energiegemeinschaft-villach-klagenfurt/", "Energiegemeinschaft Villach und Klagenfurt"),
            ("/peer-to-peer-strom/", "Peer-to-Peer-Strom"),
            ("/energiegemeinschaft-nachteile/", "7 Nachteile ehrlich bewertet"),
            ("eg_gewerbe", "Für Betriebe und Gemeinden"),
            ("referenzen", "Referenzen"),
        ]),
        C.contact_section(
            "Fragen zur Anmeldung oder zu P2P, GEA und EEG?",
            ("Wir unterstützen Sie bei der Anmeldung in der EBZ-Energiegemeinschaft oder beraten Sie zu einer anderen Form "
             "des Energieteilens. Kostenlos und unverbindlich."),
            page_label="Leistungsseite EBZ-Energiegemeinschaft",
        ),
        C.finalcta(
            "Jetzt Teil der EBZ-Energiegemeinschaft werden",
            (f"Strom aus der Region für {B} ct netto je kWh, Überschuss für {E} ct einspeisen, Liefervertrag behalten. "
             "Die Anmeldung dauert wenige Minuten."),
            cta=(EFY, "Jetzt anmelden"),
            eyebrow="Mitmachen",
            trust=[(f"{NAP['rating']} auf Google", True), ("Liefervertrag bleibt", False),
                   (f"{B} ct netto je kWh", False), ("Hilfe bei der Anmeldung", False)],
        ),
        f"""
  <section class="section--tight" style="padding-bottom:40px">
    <div class="wrap">
      <p class="form-note">Konditionen der EBZ-Energiegemeinschaft, Stand {EBZ_EG['stand']}: Strombezug {B} ct/kWh netto,
      Vergütung {E} ct/kWh netto, Servicegebühr {SV} ct/kWh netto; die Preise verstehen sich exklusive gesetzlicher Steuern und
      Abgaben, die Servicegebühr wird ausschließlich auf die über die Energiegemeinschaft bezogene bzw. gehandelte Energiemenge
      verrechnet. *Beispielwerte: Lieferantenpreis 17 ct, Netzentgelte Netzebene 7 (Richtwerte 2026). OeMAG-Marktpreis Oktober
      2026: {OEMAG_OKT} ct je kWh (Stand November 2026, Quelle oem-ag.at); im September {OEMAG_SEPT} ct, im Juli {OEMAG_JULI} ct.
      Netzentgelt-Abschlag und Abgabenbefreiung gelten für Mitglieder einer Erneuerbare-Energie-Gemeinschaft, nur für die
      zugeordnete Menge und nur im Nahbereich (lokal 57 %, regional 28 %, Werte der geltenden SNE-VO der E-Control); die Höhe ab
      2027 legt die E-Control neu fest. Abgaben: Elektrizitätsabgabe 2026 befristet 0,1 ct für Haushalte, ab 2027 wieder 1,5 ct;
      Erneuerbaren-Förderbeitrag 2027 laut Bundesregierung ausgesetzt (Quellen: <a href="https://www.parlament.gv.at/aktuelles/news/Nationalrat-beschliesst-Senkung-der-Elektrizitaetsabgabe" target="_blank" rel="noopener">Parlament</a>, <a href="https://www.bmf.gv.at/presse/pressemeldungen/2026/november-2026/oekostrompauschale.html" target="_blank" rel="noopener">BMF</a>).
      ElWG-Übergangsphase laut Koordinationsstelle energiegemeinschaften.gv.at (FAQ zum ElWG), Stand November 2026. Keine
      Garantie, keine Steuerberatung. Fachlich geprüft von {AUTHOR}, {AUTHOR_ROLE}.</p>
    </div>
  </section>""",
    ])
    # Hero- und Final-CTA laufen ueber a(): Anmelde-Attribute (neuer Tab, Klickmessung) nachtragen
    plain = f'<a href="{EFY}" class="btn btn--primary btn--lg">'
    body = body.replace(plain, f'<a href="{EFY}" class="btn btn--primary btn--lg" {EBZ_EG_LINK_ATTR}>')
    return body


def build():
    html = page(TITLE, DESC, PATH, body(), faq_jsonld_str=faq_jsonld(u(PATH), FAQ),
                og_image=IMG["eg_drohne"])
    return write_page("leistungen/energiegemeinschaft/index.html", html)


if __name__ == "__main__":
    build()
