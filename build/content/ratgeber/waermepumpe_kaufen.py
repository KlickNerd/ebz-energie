"""Ratgeber: Wärmepumpe kaufen (Angebot, Paketpreise, Förderung, Ablauf).

Neuer Artikel, keine WordPress-Vorlage. Fokus Kaufabsicht ("wärmepumpe kaufen", "wärmepumpe angebot",
"wärmepumpe 10 kw preis"). Kostendetails liegen in /kosten-einer-waermepumpe/ und /luftwaermepumpe-preise/,
Förderdetails in /sanierungsoffensive-2026/; hier nur Kaufentscheidung und Angebot.

Zahlen: Paketpreise aus build/pages/waermepumpe.py (Stand Oktober 2026), Positionsspannen aus
luftwaermepumpe_preise.py, Förderung aus build/seo/_fakten_2026-10.md (Abschnitt "VERBINDLICH AB 19.11.2026").
Im Dezember 2026 selbst geprüft: Aktionsseite Kesseltausch Neuauflage (Registrierung geplanter ODER bereits
umgesetzter Projekte möglich, Leistungen ab 7.10.2026, Förderhöhe 2027 unverändert) und BMLUK-Seite
(2027: 179 Mio. € Kesseltausch, künftig zweistufiger Ablauf Antrag/Genehmigung, kein Starttermin genannt).
Keine Finanzierung für Wärmepumpen behauptet (belegt ist nur die PV-Finanzierung).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

import article as A
from common import a

ARTICLE = {
    "slug": "waermepumpe-kaufen",
    "path": "/waermepumpe-kaufen/",
    "cluster": "Wärmepumpe und Heizen",
    "title": "Wärmepumpe kaufen: Angebot, Preis, Förderung | EBZ",
    "description": ("Wärmepumpe kaufen: was ein seriöses Angebot enthält, Paketpreise ab 12.000 €, 5.000 € vom "
                    "Bund plus 3.000 € in Kärnten und der Ablauf bis zur Inbetriebnahme."),
    "eyebrow": "Wärmepumpe · Kaufen und Angebot",
    "crumb_label": "Wärmepumpe kaufen",
    "h1": "Wärmepumpe kaufen: So prüfen Sie das Angebot und sichern bis zu 8.000 € Förderung in Kärnten",
    "lead": ("Eine Luft-Wasser-Wärmepumpe kostet im Einfamilienhaus inklusive Montage rund 12.000 bis 22.000 Euro "
             "vor Förderung, der Bund zahlt beim Tausch einer Öl- oder Gasheizung 5.000 Euro. Dieser Ratgeber "
             "zeigt, was in ein seriöses Angebot gehört, in welcher Reihenfolge Sie vorgehen und wie der Kauf "
             "von der ersten Anfrage bis zur Inbetriebnahme abläuft."),
    "chips": [
        "Luft-Wasser: <b>12.000 bis 22.000 €</b> vor Förderung*",
        "Bund: <b>5.000 €</b> Kesseltausch",
        "Kärnten: <b>+3.000 €</b> vom Land",
        "Montage: <b>2 bis 4 Tage</b>",
    ],
    "date_published": "2026-12-05",
    "date_modified": "2026-12-05",
    "hero_img": "foerderung",
    "hero_alt": "Beratungsgespräch zum Kauf einer Wärmepumpe im Büro von EBZ Energie in Villach",

    "tldr": [
        "Paketpreise vor Förderung (EBZ-Richtwerte, Stand Oktober 2026): Luft-Wasser-Wärmepumpe im "
        "Einfamilienhaus 12.000 bis 22.000 €, im Altbau mit Anpassungen 15.000 bis 28.000 €, Erdwärme oder "
        "Grundwasser 22.000 bis 40.000 €, jeweils inklusive Montage.",
        "Ein seriöses Angebot beruht auf einer Heizlastberechnung und listet Gerät, Hydraulik, Speicher, "
        "Elektro, Aufstellung, Demontage der alten Heizung und Förderabwicklung als eigene Positionen.",
        "Förderung Stand Dezember 2026: Bund 5.000 € Pauschale beim Ersatz einer fossilen Heizung (Kesseltausch, "
        "Registrierung bis 31. Dezember 2026 oder bis das Budget aufgebraucht ist), Kärnten zusätzlich 3.000 €, "
        "zusammen bis 8.000 €*. Die Steiermark nimmt für neue Wärmepumpen derzeit keine Anträge an.",
        "Reihenfolge: Energieberatung des Landes, dann Registrierung beim Bund, dann verbindlich beauftragen. "
        "Die Registrierung reserviert das Budget 9 Monate, gefördert werden Leistungen ab 7. Oktober 2026.",
        "Die Montage dauert 2 bis 4 Tage inklusive Demontage der alten Heizung. Mit einer PV-Anlage sinken die "
        "Heizkosten im Beispielhaus auf 200 bis 500 € im Jahr*.",
    ],
    "kpis": [
        ("12.000 bis 22.000 €", "Luft-Wasser mit Montage, vor Förderung*"),
        ("bis 8.000 €", "Bund plus Land Kärnten beim Kesseltausch*"),
        ("31.12.2026", "letzter Registrierungstag beim Bund"),
        ("2 bis 4 Tage", "Montage inklusive Demontage der Altanlage"),
    ],

    "sections": [
        ("Wärmepumpe kaufen: die Entscheidung in fünf Fragen", "entscheidung", f"""
<p><b>Wer eine Wärmepumpe kaufen will, braucht zuerst eine Heizlastberechnung und ein Festpreisangebot mit
allen Positionen. Eine Luft-Wasser-Wärmepumpe kostet im Einfamilienhaus rund 12.000 bis 22.000 Euro inklusive
Montage vor Förderung, im Altbau 15.000 bis 28.000 Euro*.</b> Ersetzt sie eine Öl-, Gas- oder Kohleheizung,
zahlt der Bund im Kesseltausch 5.000 Euro Pauschale, Kärnten zusätzlich 3.000 Euro (Stand Dezember 2026).</p>
<p>Bevor Sie Angebote einholen, klären fünf Fragen den Rahmen. Sie entscheiden darüber, welches System in
Frage kommt und wie viel Förderung realistisch ist:</p>
<ol>
  <li><b>Welche Vorlauftemperatur braucht Ihr Haus?</b> Fußbodenheizung kommt mit rund 35 °C aus,
  teilsanierte Häuser mit Heizkörpern mit 50 bis 55 °C. Die Bundesförderung setzt höchstens 55 °C voraus.
  Wie das im Bestand gelingt, zeigt der Ratgeber {a('/waermepumpe-im-altbau/', 'Wärmepumpe im Altbau')}.</li>
  <li><b>Luft, Erde oder Grundwasser?</b> Die Luft-Wasser-Wärmepumpe ist die häufigste Wahl, weil sie keine
  Bohrung braucht. Erdwärme und Grundwasser sind effizienter, aber teurer und genehmigungsaufwendiger.</li>
  <li><b>Gibt es Fernwärme an Ihrer Adresse?</b> Beim Kesseltausch hat Fernwärme Vorrang. Ist ein Anschluss
  möglich und zumutbar, wird die Wärmepumpe vom Bund nicht gefördert.</li>
  <li><b>Was ersetzt die Wärmepumpe?</b> Nur der Tausch einer fossilen Heizung (Öl, Gas, Kohle, Koks,
  Elektrospeicheröfen) bringt die Bundespauschale. Für den Neubau gibt es sie nicht.</li>
  <li><b>Kommt eine PV-Anlage dazu?</b> Strom vom eigenen Dach senkt die Betriebskosten am stärksten. Planen
  Sie beides zusammen, auch wenn die PV-Anlage erst später folgt.</li>
</ol>
<p>Wer von Öl oder Gas umsteigt, findet den Ablauf des Tauschs Schritt für Schritt im Ratgeber
{a('/raus-aus-oel-und-gas/', 'Raus aus Öl und Gas')}.</p>
<p><small>*EBZ-Richtwerte, Stand Oktober 2026, inklusive Montage und USt. Den Festpreis erhalten Sie nach der
Vor-Ort-Prüfung.</small></p>
"""),
        ("Was ein seriöses Wärmepumpen-Angebot enthalten muss", "angebot-checkliste", f"""
<p>Ein Wärmepumpen-Angebot ist nur so gut wie seine Grundlage. Seriös ist es, wenn jemand vor Ort war, die
Heizlast berechnet hat und jede Leistung als eigene Position ausweist. Mit dieser Checkliste prüfen Sie jedes
Angebot, das Sie bekommen:</p>
{A.table(
    ["Position", "Was im Angebot stehen muss", "Richtwert*"],
    [
        ["Heizlastberechnung", "Berechnete Heizlast in kW und angenommene Vorlauftemperatur, nicht nur eine Schätzung nach Wohnfläche", "Grundlage, keine eigene Position nötig"],
        ["Gerät", "Hersteller, Modell, Heizleistung, Kältemittel, Schallleistung, Datenblatt", "8.000 bis 18.000 € (Luft-Wasser)"],
        ["Hydraulik und Montage", "Rohrführung, Pufferspeicher falls nötig, Anbindung an Heizkörper oder Fußbodenheizung, hydraulischer Abgleich", "3.000 bis 6.000 €"],
        ["Warmwasserspeicher", "Größe in Litern passend zur Personenzahl", "oft im Paket, sonst 1.500 bis 3.000 €"],
        ["Elektroinstallation", "eigener Stromkreis, Zählerplatz, Anmeldung beim Netzbetreiber, SG-Ready-Anbindung", "500 bis 1.500 €"],
        ["Aufstellung", "Fundament oder Wandkonsole, Kondensatablauf, Schallentkopplung, Aufstellort im Plan", "300 bis 1.000 €"],
        ["Demontage alt", "Ausbau des Kessels, Entsorgung von Öltank oder Gastherme, Kamin", "500 bis 2.000 €"],
        ["Förderabwicklung", "wer Energieberatung, Registrierung, Landesantrag und Endabrechnung übernimmt", "im Angebot ausgewiesen"],
        ["Inbetriebnahme", "Einregulierung, Einweisung, Übergabe der Unterlagen, Garantiebedingungen des Herstellers", "im Paket"],
    ],
    hl_cols=(1,),
)}
{A.box("Fehlt die Heizlastberechnung, wurde die Gerätegröße geschätzt. Eine zu große Wärmepumpe taktet "
       "häufig, eine zu kleine lässt an kalten Tagen den Heizstab einspringen. Beides kostet Strom und senkt "
       "die Jahresarbeitszahl.", label="Achtung:")}
<p>Fragen Sie außerdem nach dem Gesamtpreis inklusive aller Nebenleistungen. Ein scheinbar günstiges Angebot
wird teuer, wenn Pufferspeicher, Elektrik oder die Entsorgung der Ölheizung als Nachtrag kommen. Die
einzelnen Kostenblöcke erklärt der Ratgeber {a('/luftwaermepumpe-preise/', 'Luftwärmepumpe Preise')}.</p>
<p><small>*Richtwerte 2026 inklusive USt, vor Förderung, Quelle: EBZ-Ratgeber Luftwärmepumpe Preise. Ihr Preis
hängt von Heizlast, Heizsystem und Aufwand vor Ort ab.</small></p>
"""),
        ("Paketpreise: was eine Wärmepumpe mit Montage kostet", "preise", f"""
<p>Für die Kaufentscheidung zählt der Komplettpreis, nicht der Gerätepreis. Die folgenden Spannen gelten für
ein Einfamilienhaus inklusive Montage und Umsatzsteuer, vor Förderung:</p>
{A.table(
    ["System", "Paketpreis vor Förderung*", "Typischer Einsatz"],
    [
        ["Luft-Wasser-Wärmepumpe, Einfamilienhaus", "12.000 bis 22.000 €", "häufigste Wahl, keine Bohrung, Neubau und sanierter Bestand"],
        ["Luft-Wasser-Wärmepumpe, Altbau mit Anpassungen", "15.000 bis 28.000 €", "Heizungstausch, Heizkörper, mehr Hydraulik"],
        ["Erdwärme (Sole-Wasser)", "22.000 bis 40.000 €", "Erdkollektor oder Tiefenbohrung, keine Außeneinheit"],
        ["Grundwasser (Wasser-Wasser)", "22.000 bis 38.000 €", "Grundwasser und wasserrechtliche Bewilligung nötig"],
    ],
    hl_cols=(1,),
)}
<p>Wie hoch der Betrieb kommt, hängt von Wärmebedarf und Jahresarbeitszahl ab. Ein gut gedämmtes Haus mit
12.000 kWh Wärmebedarf braucht bei Jahresarbeitszahl 4 rund 3.000 kWh Strom, bei 30 Cent je kWh etwa
900 Euro im Jahr*. Alle Kostenblöcke von Anschaffung bis Wartung finden Sie im Ratgeber
{a('/kosten-einer-waermepumpe/', 'Kosten einer Wärmepumpe')}.</p>
<h3>Wärmepumpe 10 kW: welcher Preis ist realistisch?</h3>
<p>Viele suchen nach dem Preis für eine Wärmepumpe mit 10 kW. Die Leistung ist aber kein Wunschwert, sondern
das Ergebnis der Heizlastberechnung. Ergibt sie für Ihr Haus rund 10 kW, liegt eine Luft-Wasser-Wärmepumpe
in derselben Spanne von 12.000 bis 22.000 Euro inklusive Montage, im Altbau bis 28.000 Euro*. Wo Sie darin
landen, entscheiden weniger die Kilowatt als Hydraulik, Speicher, Elektrik und die Demontage der alten
Heizung. Für Erdwärme gilt die Faustregel: Ein Meter Erdsonde liefert 40 bis 60 Watt Heizleistung, ein Haus
mit 8 kW Heizlast braucht damit etwa 130 bis 200 Bohrmeter (Ratgeber
{a('/erdwaermepumpe-kosten/', 'Erdwärmepumpe Kosten')}).</p>
<p><small>*EBZ-Richtwerte, Stand Oktober 2026. Rechenbeispiel Betrieb: Ratgeber Kosten einer Wärmepumpe. Der
Festpreis folgt nach der Vor-Ort-Prüfung.</small></p>
"""),
        ("Angebote vergleichen: sieben Prüffragen", "angebote-vergleichen", f"""
<p>Liegen zwei oder drei Angebote auf dem Tisch, unterscheiden sie sich selten nur im Preis. Diese Fragen
zeigen, ob Sie Gleiches mit Gleichem vergleichen:</p>
<ul>
  <li><b>Gleiche Heizlast?</b> Rechnen alle Anbieter mit derselben Heizlast und Vorlauftemperatur? Weicht
  die Geräteleistung stark ab, fragen Sie nach der Berechnung.</li>
  <li><b>Welches Kältemittel?</b> Geräte mit R290 (Propan, GWP 3) erhalten die volle Bundesförderung. Bei
  Luft-Wasser-Wärmepumpen mit einem GWP von 150 bis 750, etwa mit R32, sinkt die Förderung um 20 %, also von
  5.000 auf 4.000 Euro. Geräte mit GWP über 750 sind nicht förderfähig.</li>
  <li><b>Steht das Gerät auf der Förderliste?</b> Der Bund verlangt die Kriterien des EHPA-Gütesiegels und
  einen Eintrag in der Liste förderungsfähiger Wärmepumpen.</li>
  <li><b>Wie laut ist die Außeneinheit?</b> Die Schallleistung steht im Datenblatt. Entscheidend ist der
  Aufstellort: Abstand zu Schlafzimmerfenstern und Nachbargrenze, nicht in Ecken.</li>
  <li><b>Kann die Wärmepumpe mit PV-Strom gesteuert werden?</b> Eine SG-Ready-Schnittstelle erlaubt, bei
  Sonnenüberschuss Puffer- und Warmwasserspeicher vorzuheizen.</li>
  <li><b>Was ist nicht enthalten?</b> Achten Sie auf Formulierungen wie „bauseits“ oder „nach Aufwand“ bei
  Elektrik, Fundament, Kernbohrung und Entsorgung.</li>
  <li><b>Wer übernimmt die Förderung?</b> Klären Sie schriftlich, wer Registrierung, Landesantrag und
  Endabrechnung erledigt und wer die Fristen überwacht.</li>
</ul>
<p>Wartung und Lebensdauer gehören ebenfalls in den Vergleich: Eine Wärmepumpe hält 15 bis 20 Jahre und
mehr, eine Inspektion alle 2 bis 3 Jahre kostet rund 150 bis 400 Euro*. Die Garantiebedingungen des
Herstellers sollten im Angebot stehen.</p>
{A.cta("Angebot mit Heizlastberechnung anfragen",
       "EBZ Energie kommt zu Ihnen, berechnet die Heizlast, prüft Aufstellort und Heizflächen und erstellt ein "
       "Festpreisangebot mit allen Positionen und der passenden Förderung.",
       primary=("kontakt", "Angebot anfragen"), secondary=("waermepumpe", "Zur Wärmepumpen-Seite"))}
<p><small>*Richtwerte EBZ Energie, Stand Oktober 2026.</small></p>
"""),
        ("Förderung beim Kauf: Bund, Kärnten und Steiermark", "foerderung", f"""
<p>Die Förderung ist beim Wärmepumpenkauf ein fester Teil der Kalkulation. Für Einfamilienhäuser in Kärnten
und der Steiermark gilt im Dezember 2026:</p>
{A.table(
    ["Förderstelle", "Betrag", "Bedingung"],
    [
        ["Bund: Kesseltausch (Neuauflage seit 2. November 2026)", "5.000 € Pauschale", "Ersatz einer fossilen Heizung, Registrierung bis 31.12.2026 oder Budgetende, Energieberatung vorher"],
        ["Bund: Bohrbonus", "+5.000 €", "Sole- oder Wasser-Wasser-Wärmepumpe mit Tiefenbohrung oder Brunnen"],
        ["Bund: Solarbonus", "+2.500 €", "thermische Solaranlage ab 6 m² (Photovoltaik zählt nicht)"],
        ["Land Kärnten 2026", "3.000 € Pauschale", "+1.500 € mit Solaranlage, +200 € hydraulischer Abgleich; ob das Budget reicht, klären wir vor dem Angebot"],
        ["Land Steiermark", "derzeit keine Anträge für neue Wärmepumpen", "nur Tausch mindestens 15 Jahre alter Wärmepumpen oder Biomassekessel, höchstens 1.500 €"],
        ["Kelag (nur Kelag-Stromkunden)", "1.200 € Prämie", "Gutschrift über zwei Jahre"],
    ],
    hl_cols=(1,),
)}
<p><b>Rechenbeispiel Kärnten:</b> Eine Luft-Wasser-Wärmepumpe ersetzt einen Ölkessel. Der Bund zahlt 5.000
Euro, das Land 3.000 Euro, zusammen bis 8.000 Euro*. Bei einem Paketpreis von 15.000 bis 28.000 Euro im Altbau
bleiben damit 7.000 bis 20.000 Euro*. In der Steiermark bleibt für denselben Tausch die Bundespauschale von
5.000 Euro. Alle Förderungen zusammen dürfen die Investitionskosten nicht übersteigen.</p>
<p>Mit der ausbezahlten Bundesförderung greift zusätzlich die
{a('/waermepumpe-steuerlich-absetzen-die-oeko-sonderausgabenpauschale-2026/', 'Öko-Sonderausgabenpauschale')}:
fünf Jahre lang je 400 Euro Sonderausgaben, wenn nach Abzug der Förderung mehr als 2.000 Euro Kosten bleiben.
Voraussetzungen, Ausschlüsse und den Stand der Neuauflage im Detail erklärt der Ratgeber
{a('/sanierungsoffensive-2026/', 'Sanierungsoffensive 2026')}; alle Bundesländer vergleicht
{a('/landesfoerderungen-fuer-die-waermepumpe/', 'Landesförderungen für die Wärmepumpe')}.</p>
<p><small>*Beispiel mit den Pauschalen laut Informationsblatt der KPC (Version 10/2026) und der
Landesförderung Kärnten 2026. Maßgeblich sind Anlage, Kältemittel, Budget und die Bedingungen der
Förderstellen.</small></p>
"""),
        ("Die richtige Reihenfolge: Energieberatung, Registrierung, Auftrag", "reihenfolge", f"""
<p>Beim Wärmepumpenkauf entscheidet die Reihenfolge darüber, ob die Bundesförderung sicher ist. Laut
Aktionsseite der Sanierungsoffensive können geplante und bereits umgesetzte Heizungstausche registriert
werden; gefördert werden Lieferungen und Leistungen ab 7. Oktober 2026. Die Registrierung ist trotzdem der
Schritt, den Sie vor dem verbindlichen Auftrag erledigen sollten: Erst sie reserviert das Budget.</p>
{A.steps([
    ("Energieberatung des Landes",
     "Bei der Registrierung muss ein Energieberatungsprotokoll Ihres Bundeslandes vorliegen. Die Beratung kann "
     "vor Ort, telefonisch oder digital stattfinden. Ein Energieausweis ersetzt das Protokoll nicht."),
    ("Angebot mit Heizlastberechnung",
     "Für die Registrierung brauchen Sie die geplante Maßnahme, die voraussichtlichen Kosten und den "
     "ausführenden Fachbetrieb. Das Angebot liefert diese Angaben."),
    ("Registrierung beim Bund",
     "Online auf sanierungsoffensive.gv.at, bis 31. Dezember 2026 oder bis das Budget aufgebraucht ist. Die "
     "Registrierung reserviert die Förderung für 9 Monate."),
    ("Verbindlich beauftragen",
     "Erst mit reserviertem Budget unterschreiben Sie den Auftrag. Kärnten: Den Weg zum Landesantrag klären wir "
     "vor dem Angebot mit dem Land."),
    ("Umsetzung und Endabrechnung",
     "Innerhalb von 9 Monaten ab Registrierung muss der Tausch abgeschlossen, abgerechnet und der Antrag mit den "
     "Rechnungen eingereicht sein. Rechnungen lauten auf Ihren Namen und sind bezahlt."),
])}
{A.box_dark("Kauf im Dezember 2026: Fristen im Blick",
    "Die Registrierung der Neuauflage ist längstens bis 31. Dezember 2026 offen und endet früher, wenn das "
    "Budget aufgebraucht ist; einen Budgetstand veröffentlicht die Aktionsseite nicht. Wer jetzt kaufen will, "
    "holt Energieberatung und Angebot sofort ein. Für 2027 sind laut BMLUK 179 Millionen Euro für den "
    "Kesseltausch vorgesehen, die Förderhöhe ändert sich laut Aktionsseite nicht. Künftig gilt laut BMLUK "
    "grundsätzlich ein zweistufiger Ablauf aus Antragstellung und Genehmigung mit anschließender "
    "Endabrechnung; einen Starttermin nennt das Ministerium noch nicht (Stand Dezember 2026).")}
"""),
        ("Wärmepumpe und Photovoltaik zusammen kaufen", "photovoltaik", f"""
<p>Eine Wärmepumpe braucht im Einfamilienhaus rund 3.000 bis 5.000 kWh Strom pro Jahr. Mit einer
{a('photovoltaik', 'PV-Anlage')} und Speicher sinken die Heizkosten im Beispielhaus von rund 900 Euro auf 200
bis 500 Euro im Jahr*. Für ein Haus mit Wärmepumpe empfehlen wir 10 bis 15 kWp Photovoltaik und 10 bis 12 kWh
Speicher. Ein Energiemanagement lädt über die SG-Ready-Schnittstelle bei Sonnenüberschuss den Puffer- und
Warmwasserspeicher vor.</p>
{A.box("Im Dezember und Jänner liefert eine PV-Anlage in Kärnten und der Steiermark nur einen kleinen Teil "
       "ihres Jahresertrags, genau dann heizt die Wärmepumpe am meisten. Die großen Einsparungen entstehen in "
       "der Übergangszeit und beim Warmwasser.", label="Ehrlich gerechnet:")}
<p>Beim gemeinsamen Kauf zählen zwei getrennte Förderwege: Die Photovoltaik ist nicht Teil des Kesseltauschs.
In Kärnten zahlt das Land für eine neue PV-Anlage ab 5 kWp mit Speicher ab 5 kWh eine Pauschale von 3.000
Euro (2. Call bis 31. Dezember 2026), der EAG-Bundeszuschuss für PV und Speicher ist seit dem letzten Call im
Oktober 2026 derzeit nicht beantragbar; ab 2027 ist laut BMWET eine Systemförderung für Speicher mit
intelligenter Steuerung geplant, nicht beschlossen. Vernetzt ein Energiemanagementsystem Wärmepumpe und
PV-Anlage, fördert der Klimafonds das EMS mit 50 % bis 600 Euro ({a('/ems-foerderung/', 'EMS-Förderung')}).
Eine PV-Anlage mit 10 kWp und Speicher kostet rund 15.000 bis 22.000 Euro vor Förderung und lässt sich ab 147
Euro im Monat inklusive Speicher {a('finanzierung', 'finanzieren')}; die Anlage gehört Ihnen ab Tag 1. Wie
Wärmepumpe und PV technisch zusammenspielen, zeigt der Ratgeber
{a('/photovoltaik-fuer-waermepumpe/', 'Photovoltaik für die Wärmepumpe')}.</p>
<p><small>*Rechenbeispiel EBZ Energie für ein Haus mit 12.000 kWh Wärmebedarf, Stand Oktober 2026. Ihr
Ergebnis hängt von Verbrauch, Dach und Stromtarif ab.</small></p>
"""),
        ("So läuft der Kauf bei EBZ Energie ab", "ablauf-ebz", f"""
<p>Von der ersten Anfrage bis zur warmen Stube vergehen einige Wochen, weil Beratung, Förderung und Lieferung
Zeit brauchen. Die Arbeit im Haus selbst dauert 2 bis 4 Tage. So gehen wir vor:</p>
{A.steps([
    ("Anfrage und Erstberatung",
     "Heizbedarf, Gebäude und Ziele. Kostenlos und ohne Verkaufsdruck, telefonisch oder bei Ihnen."),
    ("Vor-Ort-Prüfung",
     "Heizraum, Heizflächen, Dämmung, Elektrik und Aufstellort. Daraus entstehen Heizlastberechnung und "
     "Festpreisangebot mit allen Positionen."),
    ("Förderung prüfen",
     "Vor dem Auftrag klären wir, was Bund und Land aktuell zahlen, ob das Budget reicht und welche Schritte "
     "in welcher Reihenfolge nötig sind. Bei Energieberatung und Registrierung unterstützen wir Sie."),
    ("Auftrag und Terminplanung",
     "Gerät, Liefertermin und Montage stimmen wir so ab, dass die Fristen der Förderung passen."),
    ("Montage",
     "Demontage der alten Heizung, Einbau, Sanitär und Elektro in 2 bis 4 Tagen, mit einem festen "
     "Ansprechpartner von der Planung bis zur Übergabe."),
    ("Inbetriebnahme und Endabrechnung",
     "Einregulierung, Einweisung, Übergabe der Unterlagen und Endabrechnung der Förderung. Danach bleiben wir "
     "für Wartung und Fragen erreichbar."),
])}
<p>Wir planen herstellerunabhängig und setzen bevorzugt auf österreichische Hersteller wie iDM, Ochsner oder
Lambda, je nach Gebäude, Vorlauftemperatur und Budget. Das Gerät steht mit Datenblatt im Festpreisangebot.
Mehr zur Leistung lesen Sie auf der Seite {a('waermepumpe', 'Wärmepumpen-Installateur')}, Projekte aus der
Region unter {a('referenzen', 'Referenzen')}.</p>
"""),
        ("Fazit: Erst rechnen, dann registrieren, dann kaufen", "fazit", f"""
<p>Eine Wärmepumpe kauft man nicht nach Gerätepreis, sondern nach Heizlast, Gesamtangebot und Förderweg. Ein
seriöses Angebot zeigt die berechnete Heizlast, alle Positionen von der Hydraulik bis zur Entsorgung und wer
sich um die Förderung kümmert. Wer eine fossile Heizung ersetzt, holt im Dezember 2026 Energieberatung und
Angebot ein und registriert bis 31. Dezember beim Bund: 5.000 Euro Pauschale, in Kärnten zusammen mit dem
Land bis 8.000 Euro*. Mit einer PV-Anlage dazu wird der Betrieb dauerhaft günstig.</p>
{A.cta("Ihre Wärmepumpe: Festpreis statt Schätzung",
       "Wir berechnen die Heizlast vor Ort, erstellen ein Angebot mit allen Positionen und klären vor dem "
       "Auftrag, welche Förderung für Ihr Haus gilt.",
       primary=("kontakt", "Angebot anfragen"), secondary=("waermepumpe", "Mehr zur Wärmepumpe"))}
<p><small>*Beispiel Kärnten, Wärmepumpe ersetzt Ölkessel. Maßgeblich sind die Bedingungen der
Förderstellen.</small></p>
"""),
    ],

    "partner": {
        "h2": "Ihr Partner für den Wärmepumpenkauf: EBZ Energie",
        "toc": "Ihr Partner: EBZ Energie",
        "text": ("EBZ Energie aus Villach plant und installiert Wärmepumpen und Photovoltaik in Kärnten und der "
                 "Steiermark, mit zertifizierten Fachkräften und einem festen Ansprechpartner von der Planung bis "
                 "zur Übergabe. Sie bekommen eine Heizlastberechnung vor Ort, ein Festpreisangebot mit allen "
                 "Positionen und Unterstützung bei Energieberatung, Registrierung und Landesantrag."),
        "grid": [
            ("Heizlast statt Schätzung", "Gerätegröße nach Berechnung, nicht nach Quadratmetern."),
            ("Festpreisangebot", "Gerät, Hydraulik, Speicher, Elektro und Demontage als eigene Positionen."),
            ("Förderung im Blick", "Bund und Land Kärnten geprüft, bevor Sie unterschreiben."),
            ("Wärmepumpe und PV", "Beides aufeinander abgestimmt, auf Wunsch mit Energiemanagement."),
        ],
    },

    "faq": [
        ("Was kostet eine Wärmepumpe mit Einbau?",
         "Eine Luft-Wasser-Wärmepumpe kostet im Einfamilienhaus inklusive Montage rund 12.000 bis 22.000 Euro "
         "vor Förderung, im Altbau mit Anpassungen 15.000 bis 28.000 Euro. Erdwärme oder Grundwasser liegen bei "
         "22.000 bis 40.000 Euro (EBZ-Richtwerte, Stand Oktober 2026). Den Festpreis gibt es nach der "
         "Vor-Ort-Prüfung."),
        ("Was muss in einem Wärmepumpen-Angebot stehen?",
         "Die berechnete Heizlast und Vorlauftemperatur, Gerät mit Datenblatt und Kältemittel, Hydraulik, "
         "Speicher, Elektroinstallation, Aufstellung, Demontage der alten Heizung und wer die Förderung abwickelt. "
         "Jede Leistung sollte als eigene Position mit Preis ausgewiesen sein, damit Sie Angebote vergleichen "
         "können."),
        ("Was kostet eine Wärmepumpe mit 10 kW?",
         "Ergibt die Heizlastberechnung rund 10 kW, liegt eine Luft-Wasser-Wärmepumpe inklusive Montage meist in "
         "der Spanne von 12.000 bis 22.000 Euro, im Altbau bis 28.000 Euro (Richtwerte vor Förderung). Den "
         "Unterschied machen Hydraulik, Speicher, Elektrik und Demontage, weniger die Kilowatt."),
        ("Muss ich mich für die Förderung vor dem Kauf registrieren?",
         "Laut Aktionsseite können geplante und bereits umgesetzte Projekte registriert werden, gefördert werden "
         "Leistungen ab 7. Oktober 2026. Erst die Registrierung reserviert aber das Budget für 9 Monate, deshalb "
         "registrieren Sie am besten vor dem verbindlichen Auftrag. Vorher braucht es ein "
         "Energieberatungsprotokoll Ihres Bundeslandes."),
        ("Wie viel Förderung bekomme ich in Kärnten und der Steiermark?",
         "In Kärnten zahlt der Bund beim Ersatz einer fossilen Heizung 5.000 Euro und das Land 3.000 Euro, "
         "zusammen bis 8.000 Euro (Beispiel, Budget vorausgesetzt). In der Steiermark nimmt das Land für neue "
         "Wärmepumpen derzeit keine Anträge an, dort bleibt die Bundespauschale von 5.000 Euro. Bei R32-Geräten "
         "kürzt der Bund um 20 %."),
        ("Brauche ich für eine Luft-Wasser-Wärmepumpe eine Genehmigung?",
         "Für Luft-Wasser-Wärmepumpen ist in der Regel keine Baugenehmigung nötig, in manchen Gemeinden aber eine "
         "Anzeige. Erdwärme mit Tiefenbohrung und Grundwasser brauchen eine Anzeige oder wasserrechtliche "
         "Bewilligung, die Kosten dafür liegen bei einigen hundert Euro. Die Anmeldung beim Netzbetreiber gehört "
         "in jedes Angebot."),
        ("Wie lange dauert es vom Angebot bis zur Inbetriebnahme?",
         "Die Montage im Haus dauert 2 bis 4 Tage inklusive Demontage der alten Heizung. Davor liegen "
         "Vor-Ort-Prüfung, Angebot, Energieberatung, Registrierung und Lieferung, insgesamt meist einige Wochen. "
         "Nach der Registrierung haben Sie 9 Monate für Umsetzung und Antrag."),
        ("Lohnt es sich, auf die Förderung 2027 zu warten?",
         "Für 2027 sind laut BMLUK 179 Millionen Euro für den Kesseltausch vorgesehen, die Förderhöhe soll gleich "
         "bleiben. Einen Starttermin gibt es noch nicht (Stand Dezember 2026). Wer bis 31. Dezember 2026 "
         "registriert, sichert sich die 5.000 Euro jetzt und hat danach 9 Monate Zeit."),
    ],

    "author_note": ("Mario Zintl führt die EBZ Energie GmbH in Villach. Sein Team plant und installiert "
                    "Wärmepumpen und Photovoltaik in Kärnten und der Steiermark und begleitet Kundinnen und Kunden "
                    "von der Heizlastberechnung bis zur Endabrechnung der Förderung. Förderangaben laut "
                    "Informationsblatt der KPC (Version 10/2026), Aktionsseite der Sanierungsoffensive und BMLUK, "
                    "geprüft im Dezember 2026. Keine Rechts- oder Steuerberatung, maßgeblich sind die offiziellen "
                    "Förderbedingungen."),
    "sources": [
        ("Sanierungsoffensive: Aktionsseite Kesseltausch Neuauflage Ein-/Zweifamilienhaus oder Reihenhaus",
         "https://www.sanierungsoffensive.gv.at/kesseltausch/neuauflage-ein-/zweifamilienhaus-oder-reihenhaus"),
        ("KPC: Informationsblatt Kesseltausch 2026, Neuauflage ab 2.11.2026 (Version 10/2026)",
         "https://www.sanierungsoffensive.gv.at/fileadmin/user_upload/2026/Infoblatt_Neuauflage_Kesseltausch_2026_EFH.pdf"),
        ("KPC: Häufig gestellte Fragen Kesseltausch 2026 und Neuauflage",
         "https://www.sanierungsoffensive.gv.at/fileadmin/user_upload/2026/faq_Kesseltausch_2026_EFH.pdf"),
        ("BMLUK: Sanierung und Kesseltausch 2027",
         "https://www.bmluk.gv.at/themen/klima-und-umwelt/klima/klima-initiativen-und-foerderungen/ufg/sanierung-kesselaustausch-2027.html"),
        ("Förderblatt Kärnten 2026: Thermische Sanierung und Kesseltausch (PDF)",
         "https://www.maria-saal.gv.at/fileadmin/maria_saal/user_upload/Foerderungen_2026.pdf"),
        ("Land Steiermark: Förderung für Heizungen (Wohnbau, Stand 10. Oktober 2026)",
         "https://www.wohnbau.steiermark.at/cms/ziel/164947118/DE/"),
    ],
    "related": [
        ("/kosten-einer-waermepumpe/", "Kosten einer Wärmepumpe 2026"),
        ("/raus-aus-oel-und-gas/", "Raus aus Öl und Gas: Heizungstausch Schritt für Schritt"),
        ("/sanierungsoffensive-2026/", "Sanierungsoffensive 2026: Kesseltausch"),
        ("waermepumpe", "Wärmepumpen-Installateur EBZ Energie"),
    ],
    "cta": {
        "h3": "Wärmepumpe kaufen",
        "text": "Heizlastberechnung vor Ort, Festpreisangebot mit allen Positionen und Förderung geprüft, bevor Sie unterschreiben.",
        "primary": ("kontakt", "Angebot anfragen"),
    },
    "final_h2": "Ihre Wärmepumpe zum Festpreis",
    "final_text": ("Kostenlose Erstberatung, Heizlastberechnung vor Ort und ein Team aus Villach, das Planung, "
                   "Montage und Förderabwicklung aus einer Hand übernimmt."),
}
