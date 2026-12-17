"""Ratgeber: Raus aus Öl und Gas (Ölheizung oder Gasheizung durch Wärmepumpe ersetzen, Ablauf).

Neuer Artikel, keine WordPress-Vorlage. Suchbegriffe: "raus aus öl und gas", "ölheizung ersetzen",
"wärmepumpe statt ölheizung", "gasheizung tauschen". Abgrenzung: Förderdetails in /sanierungsoffensive-2026/,
Kaufentscheidung und Angebot in /waermepumpe-kaufen/, hier der Ablauf des Tauschs.

Begriff selbst geprüft (Dezember 2026): "raus aus Öl und Gas" war der Name der befristeten Förderungsaktion
des Bundes im Rahmen der Sanierungsoffensive (FAQ der KPC "raus aus Öl und Gas, Ein-/Zweifamilienhaus/
Reihenhaus", Version 12/2024, umweltfoerderung.at), mitfinanziert aus dem EU-Aufbauplan (Bundeskanzleramt,
Projekt "Raus aus Öl und Gas"). Die aktuelle Aktion heißt "Kesseltausch 2026"; auf der Aktionsseite der
Neuauflage und der BMLUK-Seite kommt der Name nicht vor.
Förderzahlen: build/seo/_fakten_2026-10.md (VERBINDLICH AB 19.11.2026), Aktionsseite und BMLUK im Dezember
2026 erneut geöffnet. Kosten aus build/pages/waermepumpe.py und luftwaermepumpe_preise.py.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

import article as A
from common import a

ARTICLE = {
    "slug": "raus-aus-oel-und-gas",
    "path": "/raus-aus-oel-und-gas/",
    "cluster": "Wärmepumpe und Heizen",
    "title": "Raus aus Öl und Gas: Heizung tauschen in 9 Schritten | EBZ",
    "description": ("Raus aus Öl und Gas: Ölheizung oder Gasheizung durch eine Wärmepumpe ersetzen, in 9 Schritten. "
                    "Kosten, 5.000 € Bundesförderung, Öltank und typische Fehler."),
    "eyebrow": "Wärmepumpe · Heizungstausch",
    "crumb_label": "Raus aus Öl und Gas",
    "h1": "Raus aus Öl und Gas: Ölheizung oder Gasheizung in 9 Schritten durch eine Wärmepumpe ersetzen",
    "lead": ("Wer eine Öl- oder Gasheizung durch eine Wärmepumpe ersetzt, bekommt vom Bund 5.000 Euro Pauschale, in "
             "Kärnten zusätzlich 3.000 Euro vom Land. Dieser Ratgeber führt Schritt für Schritt durch den Tausch: "
             "von der Bestandsaufnahme über Registrierung und Öltank bis zur Endabrechnung."),
    "chips": [
        "Bund: <b>5.000 €</b> für die Wärmepumpe",
        "Kärnten: <b>+3.000 €</b> vom Land",
        "Registrierung <b>bis 31.12.2026</b>",
        "Umbau: <b>2 bis 4 Tage</b>",
    ],
    "date_published": "2026-12-05",
    "date_modified": "2026-12-05",
    "hero_img": "waermepumpe",
    "hero_alt": "Luft-Wasser-Wärmepumpe an einem Einfamilienhaus nach dem Tausch der Ölheizung",

    "tldr": [
        "„Raus aus Öl und Gas“ hieß die Bundesförderung für den Heizungstausch in der Aktion 2023/2024. Heute heißt die "
        "Aktion „Kesseltausch“ und ist Teil der Sanierungsoffensive; der Begriff steht weiter für den Umstieg von "
        "fossiler Heizung auf Wärmepumpe, Fernwärme oder Holz.",
        "Förderung Stand Dezember 2026: 5.000 € Pauschale für die Wärmepumpe, +5.000 € bei Erdwärme mit Bohrung, "
        "+2.500 € mit thermischer Solaranlage. Registrierung bis 31. Dezember 2026 oder bis das Budget "
        "aufgebraucht ist. Kärnten zahlt zusätzlich 3.000 €, die Steiermark fördert neue Wärmepumpen derzeit nicht.",
        "Der Tausch in 9 Schritten: Bestandsaufnahme, Fernwärme prüfen, Heizlast, Angebot, Energieberatung und "
        "Registrierung, Tausch, Öltank, Inbetriebnahme, Abrechnung. Die Arbeit im Haus dauert 2 bis 4 Tage.",
        "Kosten: Luft-Wasser-Wärmepumpe im Altbau 15.000 bis 28.000 € vor Förderung, in Kärnten nach Bund und "
        "Land 7.000 bis 20.000 €*. Heizkosten im Beispielhaus: Öl 1.500 bis 2.200 € im Jahr, Wärmepumpe 700 bis "
        "1.100 €*.",
        "Für 2027 sind laut BMLUK 179 Millionen Euro für den Kesseltausch vorgesehen, die Förderhöhe soll gleich "
        "bleiben. Ein Starttermin ist noch nicht veröffentlicht.",
    ],
    "kpis": [
        ("5.000 €", "Bundespauschale Wärmepumpe (Kesseltausch)"),
        ("bis 8.000 €", "Bund plus Land Kärnten*"),
        ("9 Monate", "für Umsetzung und Antrag ab Registrierung"),
        ("700 bis 1.100 €", "Heizkosten Wärmepumpe statt 1.500 bis 2.200 € Öl*"),
    ],

    "sections": [
        ("Was „Raus aus Öl und Gas“ bedeutet", "begriff", f"""
<p><b>„Raus aus Öl und Gas“ bezeichnet den Umstieg von einer Öl- oder Gasheizung auf ein klimafreundliches
Heizsystem, meist eine Wärmepumpe. Unter diesem Namen lief in der Aktion 2023/2024 die Bundesförderung für den
Heizungstausch; heute heißt sie „Kesseltausch“ und zahlt seit 2. November 2026 eine Pauschale von 5.000 Euro für
die Wärmepumpe</b> (Registrierung bis 31. Dezember 2026 oder bis das Budget aufgebraucht ist, Stand Dezember
2026).</p>
<p>Der Name geht auf eine befristete Förderungsaktion des Bundes im Rahmen der Sanierungsoffensive zurück. Die
Kommunalkredit Public Consulting (KPC) führte sie für Ein- und Zweifamilienhäuser und Reihenhäuser als „raus
aus Öl und Gas“, die letzte Fassung der Fragen und Antworten dazu stammt aus Dezember 2024. Laut
Bundeskanzleramt war die Förderung des Austauschs von Öl- und Gasheizungen auch ein Projekt des
EU-Aufbauplans. Die aktuelle Aktion heißt „Kesseltausch 2026, Ein-/Zweifamilienhaus/Reihenhaus“; auf der
Aktionsseite kommt der alte Name nicht mehr vor. Gefördert wird weiterhin dasselbe Ziel: Eine fossile Heizung
(Öl, Gas, Kohle oder Koks, Elektrospeicheröfen) wird vollständig durch Nah- oder Fernwärme, eine
Holzzentralheizung oder eine Wärmepumpe ersetzt.</p>
<p>Dieser Ratgeber beschreibt den Ablauf des Tauschs. Alle Förderbedingungen im Detail stehen im Ratgeber
{a('/sanierungsoffensive-2026/', 'Sanierungsoffensive 2026')}, worauf Sie beim Angebot achten, im Ratgeber
{a('/waermepumpe-kaufen/', 'Wärmepumpe kaufen')}.</p>
"""),
        ("Lohnt sich der Umstieg? Heizkosten im Vergleich", "heizkosten", f"""
<p>Eine Wärmepumpe macht aus 1 kWh Strom 4 bis 5 kWh Wärme, im Altbau mit höherer Vorlauftemperatur liegt die
Jahresarbeitszahl meist bei 3,0 bis 3,5. Für ein Einfamilienhaus mit 12.000 kWh Wärmebedarf ergeben sich
diese Heizkosten:</p>
{A.table(
    ["Heizsystem", "Heizkosten pro Jahr*"],
    [
        ["Ölheizung", "1.500 bis 2.200 €"],
        ["Gasheizung", "1.400 bis 1.900 €"],
        ["Luft-Wasser-Wärmepumpe mit Netzstrom", "700 bis 1.100 €"],
        ["Wärmepumpe mit Photovoltaik und Speicher", "200 bis 500 €"],
    ],
    hl_cols=(1,),
)}
<p>Dazu kommt der Wegfall von Heizölbestellung, Gaspreis und CO₂-Abgabe. Statt der jährlichen Abgasmessung wie
bei Gas braucht die Wärmepumpe alle 2 bis 3 Jahre eine Inspektion für rund 150 bis 400 Euro*. Die Amortisation einer
Wärmepumpe liegt typischerweise bei 8 bis 15 Jahren, je nach Gebäude, Förderung und Strompreis. Ein Altbau
aus 1985 mit 160 m², teilweise gedämmt, kommt bei Jahresarbeitszahl 2,8 bis 3,2 auf 1.680 bis 1.920 Euro
Stromkosten statt 2.400 bis 3.000 Euro mit Gas*. Ob Ihr Haus geeignet ist, entscheidet die Vorlauftemperatur,
nicht das Baujahr: Gefördert werden Wärmepumpen mit höchstens 55 °C. Wie das mit Heizkörpern gelingt, zeigt
der Ratgeber {a('/waermepumpe-mit-heizkoerpern/', 'Wärmepumpe mit Heizkörpern')}.</p>
<p><small>*Richtwerte und Rechenbeispiele von EBZ Energie (Ratgeber Luftwärmepumpe Preise, Kosten einer
Wärmepumpe, Leistungsseite Wärmepumpe), Stand Oktober 2026, bei rund 30 Cent je kWh Strom. Ihre Kosten hängen
von Wärmebedarf, Jahresarbeitszahl und Tarif ab.</small></p>
"""),
        ("Ölheizung ersetzen in 9 Schritten", "schritte", f"""
<p>Der Tausch selbst dauert im Haus 2 bis 4 Tage. Die Vorbereitung braucht mehr Zeit, weil Förderung, Angebot
und Lieferung zusammenpassen müssen. So gehen Sie vor:</p>
{A.steps([
    ("Bestandsaufnahme",
     "Alter und Zustand des Kessels, Verbrauch der letzten Jahre (Liter Heizöl oder kWh Gas), Heizkörper oder "
     "Fußbodenheizung, Warmwasser, Zählerplatz. Der bisherige Verbrauch ist die beste Grundlage für die "
     "Heizlast."),
    ("Fernwärme prüfen",
     "Beim Kesseltausch hat Fernwärme Vorrang. Die Wärmepumpe wird gefördert, wenn ein Anschluss technisch "
     "nicht möglich oder wirtschaftlich nicht zumutbar ist (Alternative mindestens 25 % günstiger als der "
     "Anschluss). Legt der Fernwärmebetreiber binnen drei Monaten ab Anfrage kein Angebot, ist die Wärmepumpe "
     "laut KPC ebenfalls förderbar. Auf dem Land gibt es meist kein Netz."),
    ("Heizlast und Vorlauftemperatur",
     "Der Fachbetrieb berechnet vor Ort, wie viel Leistung Ihr Haus am kältesten Tag braucht und welche "
     "Vorlauftemperatur die Heizkörper benötigen. Höchstens 55 °C sind Fördervoraussetzung."),
    ("Angebot einholen",
     "Festpreis mit allen Positionen: Gerät, Hydraulik, Speicher, Elektro, Aufstellung, Demontage von Kessel und "
     "Tank, Förderabwicklung. Die Checkliste dazu steht im Ratgeber Wärmepumpe kaufen."),
    ("Energieberatung und Registrierung",
     "Zuerst die Energieberatung Ihres Bundeslandes (Protokoll), dann die Online-Registrierung auf "
     "sanierungsoffensive.gv.at, bis 31. Dezember 2026 oder bis das Budget aufgebraucht ist. Die Registrierung "
     "reserviert die Förderung für 9 Monate. Erst danach verbindlich beauftragen."),
    ("Heizungstausch",
     "Ausbau des alten Kessels, Einbau der Wärmepumpe, Anbindung an das bestehende Heizsystem, Elektro. Im "
     "Einfamilienhaus 2 bis 4 Tage, in dieser Zeit ist die Heizung meist kurz außer Betrieb."),
    ("Öltank und Altanlage",
     "Fossile Heizung und Tanks werden stillgelegt und entsorgt. Tanks, die sich nicht entsorgen lassen, werden "
     "entleert, gereinigt und verplombt. Die Demontage der Altanlage kostet rund 500 bis 2.000 Euro*."),
    ("Inbetriebnahme",
     "Einregulierung der Wärmepumpe, hydraulischer Abgleich, Einweisung und Übergabe der Unterlagen. In Kärnten "
     "bringt der hydraulische Abgleich 200 Euro Landesförderung extra."),
    ("Abrechnung der Förderung",
     "Innerhalb von 9 Monaten ab Registrierung laden Sie Endabrechnungsformular und alle Rechnungen hoch. Die "
     "Rechnungen lauten auf Ihren Namen und sind bezahlt. Den Landesantrag in Kärnten stellen Sie über das "
     "Förderportal des Landes."),
])}
<p><small>*Richtwert EBZ Energie inklusive USt (Ratgeber Luftwärmepumpe Preise).</small></p>
"""),
        ("Gasheizung tauschen: was anders ist als beim Öl", "gasheizung", f"""
<p>Wer eine Gasheizung tauscht, hat keinen Tank zu entsorgen und meist weniger Platzbedarf im Keller. Die
Förderung ist dieselbe: 5.000 Euro Pauschale vom Bund für die Wärmepumpe, in Kärnten 3.000 Euro vom Land.
Drei Punkte unterscheiden sich in der Praxis:</p>
<ul>
  <li><b>Gasanschluss:</b> Den Gaszähler und die Stilllegung des Anschlusses klären Sie mit Ihrem
  Gasnetzbetreiber; Fristen und Kosten legt der Netzbetreiber fest. Bleibt Gas für einen Herd in Betrieb,
  sprechen Sie das vor der Registrierung mit uns ab, denn gefördert wird der vollständige Ersatz der fossilen
  Heizung.</li>
  <li><b>Gastherme in der Wohnung:</b> Die Aktion für Einfamilienhäuser gilt für Ein-, Zweifamilien- und
  Reihenhäuser. Für Wohnungen in Gebäuden ab drei Wohneinheiten gibt es eine eigene Aktion für den
  mehrgeschossigen Wohnbau.</li>
  <li><b>Heizkörper:</b> Gasthermen versorgen oft Heizkörper mit hoher Vorlauftemperatur. Ob einzelne
  Heizkörper getauscht werden müssen, um auf 55 °C zu kommen, zeigt die Heizlastberechnung. Eine Nachrüstung
  von Fußbodenheizung ist nicht zwingend, kostet bei Bedarf rund 50 bis 120 Euro je m²*.</li>
</ul>
<p>Für die Suche „Wärmepumpe statt Ölheizung“ gilt dasselbe wie beim Gas: Entscheidend ist nicht der alte
Brennstoff, sondern ob das Haus mit 55 °C warm wird und wo die Außeneinheit stehen kann.</p>
<p><small>*Richtwert EBZ Energie, Stand Oktober 2026.</small></p>
"""),
        ("Was der Heizungstausch kostet", "kosten", f"""
<p>Beim Umstieg von Öl oder Gas liegt der Paketpreis meist höher als im Neubau, weil die Hydraulik an das
bestehende Heizsystem angepasst und die Altanlage entfernt wird:</p>
{A.table(
    ["Position", "Richtwert vor Förderung*"],
    [
        ["Luft-Wasser-Wärmepumpe im Altbau, inklusive Montage", "15.000 bis 28.000 €"],
        ["Erdwärme oder Grundwasser, inklusive Montage", "22.000 bis 40.000 €"],
        ["darin: Demontage der Altanlage (Kessel, Öltank, Kamin)", "500 bis 2.000 €"],
        ["darin: Heizflächen, einzelne größere Heizkörper", "0 bis 5.000 €"],
        ["darin: Elektroinstallation und Anmeldung", "500 bis 1.500 €"],
    ],
    hl_cols=(1,),
)}
<p><b>Nach Förderung in Kärnten:</b> 15.000 bis 28.000 Euro minus 5.000 Euro Bund und 3.000 Euro Land ergeben
7.000 bis 20.000 Euro*. In der Steiermark, wo das Land neue Wärmepumpen derzeit nicht fördert, bleiben nach
der Bundespauschale 10.000 bis 23.000 Euro*. Wie sich die Spannen zusammensetzen, erklären die Ratgeber
{a('/kosten-einer-waermepumpe/', 'Kosten einer Wärmepumpe')} und
{a('/luftwaermepumpe-preise/', 'Luftwärmepumpe Preise')}.</p>
<p><small>*EBZ-Richtwerte, Stand Oktober 2026, inklusive USt. Förderbeispiel mit den Pauschalen laut
Informationsblatt der KPC (Version 10/2026) und der Landesförderung Kärnten 2026; maßgeblich sind Anlage,
Kältemittel, Budget und die Bedingungen der Förderstellen.</small></p>
"""),
        ("Förderung für den Umstieg: Stand Dezember 2026", "foerderung", f"""
<p>Für den Tausch einer Öl- oder Gasheizung gegen eine Wärmepumpe im Einfamilienhaus gilt im Dezember 2026:</p>
<ul>
  <li><b>Bund, Kesseltausch:</b> 5.000 Euro Pauschale, +5.000 Euro Bohrbonus bei Sole- oder
  Wasser-Wasser-Wärmepumpen mit Tiefenbohrung oder Brunnen, +2.500 Euro mit thermischer Solaranlage ab 6 m²
  (Photovoltaik zählt nicht). Bei Luft-Wasser-Wärmepumpen mit Kältemittel-GWP 150 bis 750, etwa R32, 20 %
  weniger. Nur Privatpersonen, keine Einkommensprüfung, kein Hauptwohnsitz nötig, kein Mindestalter der alten
  Heizung. Registrierung seit 2. November 2026, bis 31. Dezember 2026 oder bis das Budget aufgebraucht ist.</li>
  <li><b>Land Kärnten:</b> 3.000 Euro Pauschale für die Wärmepumpe, +1.500 Euro bei Errichtung einer
  Solaranlage, +200 Euro hydraulischer Abgleich. Mit dem Bund kombinierbar, zusammen bis 8.000 Euro*. Ob das
  Landesbudget reicht, klären wir vor dem Angebot.</li>
  <li><b>Land Steiermark:</b> Für neue Wärmepumpen derzeit keine Anträge. Gefördert wird nur der Tausch
  mindestens 15 Jahre alter erneuerbarer Heizungen, für Wärmepumpen höchstens 1.500 Euro. Der Umstieg von Öl
  oder Gas ist vom Land nicht gefördert.</li>
  <li><b>Kelag:</b> Kelag-Stromkunden erhalten 1.200 Euro Wärmepumpen-Prämie als Gutschrift über zwei
  Jahre.</li>
  <li><b>Steuer:</b> Mit ausbezahlter Bundesförderung greift die
  {a('/waermepumpe-steuerlich-absetzen-die-oeko-sonderausgabenpauschale-2026/', 'Öko-Sonderausgabenpauschale')}:
  fünf Jahre je 400 Euro Sonderausgaben.</li>
</ul>
<p>Alle Förderungen zusammen dürfen die Investitionskosten nicht übersteigen. Gefördert werden Lieferungen und
Leistungen ab 7. Oktober 2026. „Sauber Heizen für Alle“ bleibt geschlossen. Die technischen Kriterien
(EHPA-Gütesiegel, Förderliste, unter 100 kW, Installation durch eine Fachkraft) und den Ablauf im Portal
erklärt der Ratgeber {a('/sanierungsoffensive-2026/', 'Sanierungsoffensive 2026')}; den Vergleich aller
Länder {a('/landesfoerderungen-fuer-die-waermepumpe/', 'Landesförderungen für die Wärmepumpe')}.</p>
{A.cta("Heizungstausch mit Förderung planen",
       "Wir prüfen Fernwärme, Heizlast und Heizkörper vor Ort, erstellen ein Festpreisangebot und unterstützen "
       "bei Energieberatung, Registrierung und Landesantrag.",
       primary=("kontakt", "Angebot anfragen"), secondary=("waermepumpe", "Zur Wärmepumpen-Seite"))}
<p><small>*Beispiel Kärnten, Wärmepumpe ersetzt Ölkessel: 5.000 Euro Bund plus 3.000 Euro Land.</small></p>
"""),
        ("Was für 2027 bekannt ist", "2027", f"""
<p>Die Registrierung der Neuauflage endet spätestens am 31. Dezember 2026. Für das kommende Jahr gibt es
Eckpunkte, aber noch keine Informationsblätter (Stand Dezember 2026):</p>
<ul>
  <li><b>Budget:</b> Laut BMLUK sind 2027 im Rahmen der Sanierungsoffensive 179 Millionen Euro für den
  Kesseltausch vorgesehen.</li>
  <li><b>Förderhöhe:</b> Laut Aktionsseite der Neuauflage ändert sich die Höhe der Förderung 2027 nicht. Die
  konkreten Beträge und Bedingungen werden laut BMLUK in den jeweiligen Informationsblättern veröffentlicht.</li>
  <li><b>Ablauf:</b> Laut BMLUK gilt künftig grundsätzlich ein zweistufiger Ablauf aus Antragstellung und
  Genehmigung mit anschließender Endabrechnung. Einen Starttermin nennt das Ministerium noch nicht.</li>
  <li><b>Einkommensschwache Haushalte:</b> „Sauber Heizen für Alle“ soll laut BMLUK in die Sanierungsoffensive
  integriert werden. Details gibt es noch nicht.</li>
</ul>
{A.box("Wer bis 31. Dezember 2026 registriert, hat die 5.000 Euro reserviert und danach 9 Monate Zeit für "
       "Tausch und Antrag. Wer auf 2027 wartet, kennt Starttermin und Ablauf noch nicht. Ein Heizungstausch im "
       "Frühjahr lässt sich mit einer Registrierung im Dezember gut planen.", label="Unsere Einschätzung:")}
"""),
        ("Typische Fehler beim Heizungstausch", "fehler", f"""
<p>Die meisten Probleme beim Umstieg entstehen nicht bei der Montage, sondern in der Planung und bei der
Förderung. Diese Fehler sehen wir am häufigsten:</p>
<ul>
  <li><b>Ohne Energieberatung registrieren wollen:</b> Ohne Protokoll des Bundeslandes ist keine Registrierung
  möglich, ein Energieausweis ersetzt es nicht.</li>
  <li><b>Erst bestellen, dann an die Förderung denken:</b> Erst die Registrierung reserviert das Budget. Wer
  vorher unterschreibt und das Budget ist aufgebraucht, trägt die Kosten allein.</li>
  <li><b>Gerät nach Quadratmetern statt nach Heizlast:</b> Zu große Geräte takten, zu kleine heizen mit dem
  Heizstab nach. Beides verschlechtert die Jahresarbeitszahl.</li>
  <li><b>Kältemittel übersehen:</b> R32 kostet 20 % der Bundesförderung, ein GWP über 750 die ganze. R290 ist
  voll förderfähig.</li>
  <li><b>Vorlauftemperatur nicht geprüft:</b> Über 55 °C keine Bundesförderung und schlechtere Effizienz. Oft
  reicht der Tausch einzelner Heizkörper.</li>
  <li><b>Fernwärme nicht abgeklärt:</b> Ist ein zumutbarer Anschluss möglich, gibt es für die Wärmepumpe keine
  Bundesförderung.</li>
  <li><b>Öltank vergessen:</b> Stilllegung und Entsorgung gehören zur Förderbedingung und ins Angebot.</li>
  <li><b>Eigenleistung und fremde Rechnungen:</b> In Eigenregie errichtete Anlagen sind nicht förderfähig,
  Rechnungen müssen auf die antragstellende Person lauten.</li>
  <li><b>9-Monats-Frist verpassen:</b> Wird der Antrag nicht innerhalb von 9 Monaten ab Registrierung
  eingereicht, verfällt die Reservierung.</li>
</ul>
"""),
        ("Fazit: Der Umstieg lohnt sich, die Reihenfolge entscheidet", "fazit", f"""
<p>Raus aus Öl und Gas heißt heute Kesseltausch: 5.000 Euro vom Bund für die Wärmepumpe, in Kärnten 3.000 Euro
vom Land dazu, und Heizkosten, die im Beispielhaus von 1.500 bis 2.200 Euro auf 700 bis 1.100 Euro im Jahr
sinken*. Der Weg führt über Bestandsaufnahme, Fernwärme-Prüfung, Heizlast und Angebot zur Energieberatung und
Registrierung, erst dann wird beauftragt. Wer jetzt plant, registriert bis 31. Dezember 2026 und tauscht im
Frühjahr. Mit einer {a('photovoltaik', 'PV-Anlage')} auf dem Dach sinken die Heizkosten weiter auf 200 bis 500
Euro im Jahr*; wie beides zusammenspielt, zeigt der Ratgeber
{a('/photovoltaik-fuer-waermepumpe/', 'Photovoltaik für die Wärmepumpe')}.</p>
{A.cta("Ihr Heizungstausch aus einer Hand",
       "Bestandsaufnahme, Heizlastberechnung, Festpreisangebot, Demontage von Kessel und Tank, Montage und "
       "Förderabwicklung mit einem festen Ansprechpartner.",
       primary=("kontakt", "Angebot anfragen"), secondary=("waermepumpe", "Mehr zur Wärmepumpe"))}
<p><small>*Richtwerte EBZ Energie für ein Haus mit 12.000 kWh Wärmebedarf, Stand Oktober 2026.</small></p>
"""),
    ],

    "partner": {
        "h2": "Ihr Partner für den Umstieg auf die Wärmepumpe: EBZ Energie",
        "toc": "Ihr Partner: EBZ Energie",
        "text": ("EBZ Energie aus Villach ersetzt Öl- und Gasheizungen durch Wärmepumpen in Kärnten und der "
                 "Steiermark, mit zertifizierten Fachkräften und einem festen Ansprechpartner von der "
                 "Bestandsaufnahme bis zur Übergabe. Wir planen nach Heizlast, demontieren Kessel und Tank und "
                 "unterstützen bei Energieberatung, Registrierung beim Bund und Landesantrag."),
        "grid": [
            ("Bestandsaufnahme vor Ort", "Heizraum, Heizkörper, Dämmung, Elektrik und Aufstellort."),
            ("Altanlage inklusive", "Ausbau des Kessels, Stilllegung und Entsorgung des Öltanks."),
            ("Förderung in der richtigen Reihenfolge", "Energieberatung, Registrierung, Auftrag, Abrechnung."),
            ("Wärmepumpe und PV", "Auf Wunsch mit Photovoltaik und Energiemanagement geplant."),
        ],
    },

    "faq": [
        ("Gibt es „Raus aus Öl und Gas“ noch?",
         "Unter diesem Namen lief die Bundesförderung in der Aktion 2023/2024. Heute heißt die Aktion „Kesseltausch“ und ist Teil "
         "der Sanierungsoffensive: Seit 2. November 2026 gibt es 5.000 Euro Pauschale für die Wärmepumpe, "
         "Registrierung bis 31. Dezember 2026 oder bis das Budget aufgebraucht ist."),
        ("Wie viel Förderung bekomme ich, wenn ich die Ölheizung ersetze?",
         "Der Bund zahlt 5.000 Euro für die Wärmepumpe, bei Erdwärme mit Bohrung 5.000 Euro mehr, mit "
         "thermischer Solaranlage 2.500 Euro mehr. In Kärnten kommen 3.000 Euro vom Land dazu, zusammen bis "
         "8.000 Euro für eine Luft-Wasser-Wärmepumpe (Beispiel). Die Steiermark fördert neue Wärmepumpen derzeit "
         "nicht."),
        ("Was kostet es, eine Ölheizung durch eine Wärmepumpe zu ersetzen?",
         "Eine Luft-Wasser-Wärmepumpe kostet im Altbau inklusive Montage rund 15.000 bis 28.000 Euro vor "
         "Förderung, die Demontage von Kessel und Öltank 500 bis 2.000 Euro davon. In Kärnten bleiben nach Bund "
         "und Land 7.000 bis 20.000 Euro (Richtwerte)."),
        ("Was passiert mit dem Öltank?",
         "Fossile Heizung und Tanks werden stillgelegt und entsorgt, das ist Bedingung der Bundesförderung. Tanks, "
         "die sich nicht entsorgen lassen, werden entleert, gereinigt und verplombt. EBZ Energie nimmt die "
         "Demontage in das Angebot auf."),
        ("Funktioniert eine Wärmepumpe statt Ölheizung auch mit Heizkörpern?",
         "Ja, wenn das Haus mit höchstens 55 °C Vorlauftemperatur warm wird. In teilsanierten Häusern ist das "
         "häufig der Fall, oft reicht der Tausch einzelner Heizkörper. Die Heizlastberechnung vor Ort zeigt, "
         "welche Räume angepasst werden müssen."),
        ("Muss ich zuerst Fernwärme prüfen?",
         "Ja. Beim Kesseltausch hat Fernwärme Vorrang, die Wärmepumpe wird gefördert, wenn ein Anschluss technisch "
         "nicht möglich oder wirtschaftlich nicht zumutbar ist. Legt der Fernwärmebetreiber binnen drei Monaten "
         "kein Angebot, ist die Wärmepumpe laut KPC ebenfalls förderbar."),
        ("Wie lange dauert der Heizungstausch?",
         "Im Haus dauert der Tausch 2 bis 4 Tage inklusive Demontage der alten Heizung. Davor liegen "
         "Bestandsaufnahme, Angebot, Energieberatung, Registrierung und Lieferung. Nach der Registrierung haben "
         "Sie 9 Monate für Umsetzung und Antrag."),
        ("Soll ich mit dem Tausch auf 2027 warten?",
         "Für 2027 sind laut BMLUK 179 Millionen Euro für den Kesseltausch vorgesehen, die Förderhöhe soll gleich "
         "bleiben. Starttermin und Informationsblatt gibt es noch nicht (Stand Dezember 2026). Mit einer "
         "Registrierung bis 31. Dezember 2026 sind die 5.000 Euro reserviert."),
    ],

    "author_note": ("Mario Zintl führt die EBZ Energie GmbH in Villach. Sein Team ersetzt Öl- und Gasheizungen "
                    "durch Wärmepumpen in Kärnten und der Steiermark und begleitet die Förderung von der "
                    "Registrierung bis zur Endabrechnung. Förderangaben laut Informationsblatt der KPC "
                    "(Version 10/2026), Aktionsseite der Sanierungsoffensive und BMLUK, geprüft im Dezember 2026. "
                    "Keine Rechts- oder Steuerberatung, maßgeblich sind die offiziellen Förderbedingungen."),
    "sources": [
        ("Sanierungsoffensive: Aktionsseite Kesseltausch Neuauflage Ein-/Zweifamilienhaus oder Reihenhaus",
         "https://www.sanierungsoffensive.gv.at/kesseltausch/neuauflage-ein-/zweifamilienhaus-oder-reihenhaus"),
        ("KPC: Informationsblatt Kesseltausch 2026, Neuauflage ab 2.11.2026 (Version 10/2026)",
         "https://www.sanierungsoffensive.gv.at/fileadmin/user_upload/2026/Infoblatt_Neuauflage_Kesseltausch_2026_EFH.pdf"),
        ("BMLUK: Sanierung und Kesseltausch 2027",
         "https://www.bmluk.gv.at/themen/klima-und-umwelt/klima/klima-initiativen-und-foerderungen/ufg/sanierung-kesselaustausch-2027.html"),
        ("KPC: Häufig gestellte Fragen „raus aus Öl und Gas“, Ein-/Zweifamilienhaus/Reihenhaus (Version 12/2024)",
         "https://www.umweltfoerderung.at/uploads/faq_raus_aus_Oel_2023_2024_EFH.pdf"),
        ("Bundeskanzleramt: „Raus aus Öl und Gas“, Projekt im EU-Aufbauplan",
         "https://www.bundeskanzleramt.gv.at/eu-aufbauplan/projekte/raus-aus-oel-und-gas-foerderung-des-austauschs-von-oel-und-gasheizungen.html"),
        ("Förderblatt Kärnten 2026: Thermische Sanierung und Kesseltausch (PDF)",
         "https://www.maria-saal.gv.at/fileadmin/maria_saal/user_upload/Foerderungen_2026.pdf"),
        ("Land Steiermark: Förderung für Heizungen (Wohnbau, Stand 10. Oktober 2026)",
         "https://www.wohnbau.steiermark.at/cms/ziel/164947118/DE/"),
    ],
    "related": [
        ("/waermepumpe-kaufen/", "Wärmepumpe kaufen: Angebot prüfen"),
        ("/sanierungsoffensive-2026/", "Sanierungsoffensive 2026: Förderdetails"),
        ("/waermepumpe-im-altbau/", "Wärmepumpe im Altbau"),
        ("waermepumpe", "Wärmepumpen-Installateur EBZ Energie"),
    ],
    "cta": {
        "h3": "Raus aus Öl und Gas",
        "text": "Bestandsaufnahme, Festpreisangebot und Förderung in der richtigen Reihenfolge: Registrierung beim Bund bis 31. Dezember 2026.",
        "primary": ("kontakt", "Angebot anfragen"),
    },
    "final_h2": "Ihr Umstieg auf die Wärmepumpe",
    "final_text": ("Kostenlose Erstberatung, Heizlastberechnung vor Ort und ein Team aus Villach, das Planung, "
                   "Montage und Förderabwicklung aus einer Hand übernimmt."),
}
