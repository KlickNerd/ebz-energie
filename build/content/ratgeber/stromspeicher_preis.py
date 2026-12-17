"""Ratgeber: Stromspeicher Preis (Preis- und Kaufseite fuer Batteriespeicher 5 bis 15 kWh).

Neuer Artikel (kein WordPress-Vorgaenger), erstellt 2026-12-10.
Ziel-Keywords (Oesterreich, Monat): stromspeicher preis 260 (Maerz 480), stromspeicher kaufen 70,
batteriespeicher 10 kwh preis 20, notstromspeicher 20 (Jaenner 40).
Abgrenzung: /pv-speicher-nachruesten/ = Technik der Nachruestung (AC/DC), /batteriespeicher/ = Leistungsseite.
Dieser Artikel ist die Preis- und Kaufseite.

Faktenbasis (nur Repo): Richtwert 800 bis 1.200 EUR je kWh inkl. Installation und Tabelle 5/8/10 kWh
(pv_speicher_nachruesten.py, pages/batteriespeicher.py, Stand Oktober 2026); 15 kWh nur als eigene Rechnung
aus dem Richtwert; Groessen-Empfehlungen aus pages/batteriespeicher.py; Notstrom/Ersatzstrom aus notstrom.py
(kein Aufpreis belegt, daher keine Zahl); Foerderung aus build/seo/_fakten_2026-10.md (Kaernten 2. Call bis
31.12.2026, Bund 2026 beendet, Systemfoerderung 2027 laut BMWET geplant); EMS-Foerderung Klimafonds.
Rechenbeispiel Wirtschaftlichkeit: eigene Annahmen (300 volle Ladungen, 32 ct Bezug, OeMAG Juli 2026).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

import article as A
from common import a

ARTICLE = {
    "slug": "stromspeicher-preis",
    "path": "/stromspeicher-preis/",
    "cluster": "Speicher und Notstrom",
    "title": "Stromspeicher Preis 2026: 5 bis 15 kWh im Vergleich | EBZ",
    "description": ("Stromspeicher Preis 2026: 800 bis 1.200 € je kWh inkl. Installation, 10 kWh rund 8.000 bis "
                    "12.000 €. Notstrom, Größe, Förderung Kärnten bis 3.000 €."),
    "eyebrow": "Speicher · Preis und Kauf",
    "crumb_label": "Stromspeicher Preis",
    "h1": "Stromspeicher Preis 2026: Was 5, 8, 10 und 15 kWh kosten und wann sich der Kauf rechnet",
    "lead": ("Ein Stromspeicher für die Photovoltaikanlage kostet in Österreich rund 800 bis 1.200 Euro je "
             "Kilowattstunde inklusive Installation. Dieser Ratgeber zeigt die Preise nach Größe, was Notstrom, "
             "Technik und Montage ausmachen und wie Sie mit Förderung die passende Größe kaufen."),
    "chips": [
        "Richtwert: <b>800 bis 1.200 €</b> je kWh*",
        "10 kWh: <b>8.000 bis 12.000 €</b>*",
        "Kärnten: <b>3.000 €</b> mit neuer PV-Anlage",
        "Eigenverbrauch: <b>30 auf bis zu 80 %</b>",
    ],
    "date_published": "2026-12-10",
    "date_modified": "2026-12-10",
    "hero_img": "speicher",
    "hero_alt": "Batteriespeicher einer Photovoltaikanlage im Technikraum eines Einfamilienhauses",

    "tldr": [
        "Ein Stromspeicher kostet in Österreich rund 800 bis 1.200 Euro je kWh inklusive Installation*: 5 kWh "
        "rund 4.000 bis 6.000 Euro, 8 kWh rund 6.400 bis 9.600 Euro, 10 kWh rund 8.000 bis 12.000 Euro. Für 15 kWh "
        "ergibt der Richtwert rechnerisch 12.000 bis 18.000 Euro*.",
        "Den Preis treiben neben der Kapazität vier Punkte: Notstrom oder Ersatzstrom, Hybrid- oder "
        "AC-Speicher, Nachrüstung oder Kauf mit neuer Anlage und der Aufwand am Zählerschrank.",
        "Passende Größe: 1 bis 1,5 kWh je 1.000 kWh Jahresverbrauch. Familien mit 6.000 kWh liegen bei 8 bis "
        "10 kWh, mit Wärmepumpe oder E-Auto bei 10 bis 15 kWh.",
        "Förderung Stand Dezember 2026: Kärnten zahlt 3.000 Euro für PV ab 5 kWp mit Speicher ab 5 kWh oder "
        "1.000 Euro für die Nachrüstung (Einreichung bis 31. Dezember 2026). Der Bundeszuschuss 2026 ist beendet, "
        "ab 2027 ist laut BMWET eine Systemförderung geplant, die Höhe ist offen.",
        "Ein nachgerüsteter Speicher allein amortisiert sich in rund 8 bis 12 Jahren, eine neue PV-Anlage mit "
        "Speicher bei EBZ-Projekten typischerweise in 4 bis 6 Jahren.",
    ],
    "kpis": [
        ("800 bis 1.200 €", "Richtwert je kWh inkl. Installation*"),
        ("8.000 bis 12.000 €", "10-kWh-Speicher*"),
        ("bis zu 80 %", "Eigenverbrauch mit Speicher (statt rund 30 %)"),
        ("3.000 €", "Landespauschale Kärnten für PV mit Speicher"),
    ],

    "sections": [
        ("Was ein Stromspeicher 2026 kostet: Preise nach Größe", "preise", f"""
<p><b>Ein Stromspeicher (auch Batteriespeicher, PV-Speicher oder Solarspeicher) kostet in Österreich rund
800 bis 1.200 Euro je Kilowattstunde nutzbarer Kapazität, inklusive Installation und, bei AC-gekoppelten
Systemen, inklusive Batteriewechselrichter*.</b> Das ist der Richtwert, mit dem EBZ Energie im Oktober 2026
kalkuliert. Daraus ergeben sich diese Preise:</p>
{A.table(
    ["Speichergröße", "Preis inkl. Installation*", "Passend für Jahresverbrauch"],
    [
        ["5 kWh", "4.000 bis 6.000 €", "3.500 bis 5.000 kWh"],
        ["8 kWh", "6.400 bis 9.600 €", "5.500 bis 8.000 kWh"],
        ["10 kWh", "8.000 bis 12.000 €", "7.000 bis 10.000 kWh"],
        ["15 kWh (Rechnung aus dem Richtwert)**", "12.000 bis 18.000 €", "Haushalte mit Wärmepumpe oder E-Auto, 8.000 kWh und mehr"],
    ],
    hl_cols=(1,),
)}
<p>Die häufige Frage nach dem Batteriespeicher mit 10 kWh beantwortet sich damit mit rund 8.000 bis 12.000
Euro vor Förderung. Zur Einordnung des Gesamtsystems: Eine neue 10-kWp-Photovoltaikanlage ohne Speicher
liegt bei EBZ Energie bei rund 10.000 bis 15.000 Euro, mit Speicher bei rund 15.000 bis 22.000 Euro vor
Förderung, inklusive Module, Hybridwechselrichter, Montage und Anmeldung. Was in diesem Paket steckt, zeigt der
Ratgeber {a('/photovoltaik-komplettanlage-10-kwp-mit-speicher-und-montage/', 'PV-Komplettanlage 10 kWp mit Speicher')}.</p>
<p>Wichtig beim Preisvergleich: Vergleichen Sie immer den Preis je kWh <b>nutzbarer</b> Kapazität und
immer inklusive Installation. Ein Online-Angebot für das nackte Batteriemodul ist nicht mit einem
Fachbetriebsangebot vergleichbar, in dem Wechselrichter, Verkabelung, Einbindung in den Zählerschrank,
Inbetriebnahme und Anmeldung enthalten sind.</p>
<p><small>*Richtwerte für marktübliche Lithium-Speicher in Österreich, Stand Oktober 2026, inklusive 20 Prozent
Umsatzsteuer. Der tatsächliche Preis hängt von Hersteller, Kapazität, Kopplungsart und Aufwand vor Ort ab.
**Eigene Hochrechnung: 15 kWh mal 800 bis 1.200 Euro je kWh, kein Angebotspreis.</small></p>
"""),
        ("Wovon der Preis abhängt: Notstrom, Technik, Nachrüstung, Installation", "preisfaktoren", f"""
<p>Zwei Speicher mit 10 kWh können im Angebot einige tausend Euro auseinanderliegen. Das liegt selten an
der Batterie allein, sondern an diesen Punkten:</p>
<h3>Notstrom oder Ersatzstrom</h3>
<p>Ein Speicher liefert bei einem Stromausfall nicht automatisch Strom. Dafür braucht es einen
notstromfähigen Wechselrichter, einen dafür freigegebenen Speicher und eine Umschalteinrichtung, die das Haus
allpolig vom Netz trennt. <b>Notstrom</b> versorgt eine abgesicherte Steckdose aus dem Speicher, die Geräte
werden manuell angesteckt. <b>Ersatzstrom</b> versorgt automatisch ganze Stromkreise oder das ganze Haus, und
die PV-Anlage lädt den Speicher bei Sonne nach. Ersatzstrom kostet mehr, weil Umschalteinrichtung und
leistungsfähigere Komponenten dazukommen. Wer einen Notstromspeicher sucht, sollte das im Angebot getrennt
ausgewiesen bekommen. Zur Reichweite: Ein 10-kWh-Speicher deckt eine Dauerlast von 500 Watt rund
20 Stunden. Details im Ratgeber {a('/notstrom/', 'Notstrom mit Photovoltaik')}.</p>
<h3>Hybridspeicher (DC) oder AC-Speicher</h3>
<p>Bei einer neuen Anlage steuert ein Hybridwechselrichter Module und Speicher in einem Gerät, der Strom wird
direkt als Gleichstrom gespeichert. Das ist die effizienteste Variante und spart einen zweiten Wechselrichter.
Beim AC-gekoppelten Speicher bleibt der vorhandene PV-Wechselrichter, ein eigener Batteriewechselrichter
kommt dazu. Das funktioniert herstellerunabhängig und ist für Bestandsanlagen oft der einfachere Weg, der
Batteriewechselrichter steckt aber im Preis. Welche Kopplung zu Ihrer Bestandsanlage passt, erklärt der
Ratgeber {a('/pv-speicher-nachruesten/', 'PV-Speicher nachrüsten')}.</p>
<h3>Mit neuer Anlage kaufen oder nachrüsten</h3>
<p>Wer den Speicher gleich mit der Photovoltaikanlage plant, zahlt Gerüst, Elektroanschluss und Anmeldung nur
einmal und bekommt in Kärnten die höhere Förderung: 3.000 Euro für PV mit Speicher statt 1.000 Euro für die
reine Nachrüstung. Die Nachrüstung ist trotzdem sinnvoll, wenn die Anlage schon läuft und viel Strom zu
niedrigen Preisen ins Netz geht.</p>
<h3>Installation und Zählerschrank</h3>
<p>Ein Speicher wird ins Hausnetz und in den Zählerschrank eingebunden, das gehört in die Hände einer
Elektrofachkraft. Ist der Zählerschrank veraltet, kann eine Erneuerung nötig werden, die oft über 1.000 Euro
kostet. Seriöse Angebote weisen diese Position getrennt aus, ebenso Sonderwünsche wie Ersatzstrom für das
ganze Haus.</p>
{A.table(
    ["Preisfaktor", "Günstigere Variante", "Teurere Variante"],
    [
        ["Ausfallsicherheit", "ohne Notstrom", "Ersatzstrom für das ganze Haus mit automatischer Umschaltung"],
        ["Technik", "Hybridwechselrichter bei Neuanlage", "AC-Speicher mit eigenem Batteriewechselrichter"],
        ["Zeitpunkt", "gemeinsam mit der neuen PV-Anlage", "Nachrüstung als eigenes Projekt"],
        ["Elektrik", "Zählerschrank passt", "Zählerschrank-Erneuerung, oft über 1.000 €"],
        ["Kapazität", "passend zum Abendverbrauch", "überdimensioniert, wird im Winter nie voll"],
    ],
)}
"""),
        ("Welche Größe passt: 5, 8, 10 oder 15 kWh?", "groesse", f"""
<p><b>Die Faustformel lautet 1 bis 1,5 kWh Speicherkapazität je 1.000 kWh Jahresstromverbrauch, alternativ
rund 1 kWh je kWp Modulleistung.</b> Nicht der größte Speicher ist der beste, sondern der, der Ihren
Verbrauch am Abend und in der Nacht abdeckt. Ein zu großer Speicher wird im Winter nie voll und verlängert
die Amortisation, ein zu kleiner ist im Sommer schon mittags geladen.</p>
{A.table(
    ["Haushalt", "PV-Leistung", "Empfohlener Speicher"],
    [
        ["Kleiner Haushalt, 3.000 bis 4.500 kWh", "4 bis 7 kWp", "4 bis 8 kWh"],
        ["Familie, rund 6.000 kWh", "8 bis 10 kWp", "8 bis 10 kWh"],
        ["Mit Wärmepumpe oder E-Auto, 8.000 kWh und mehr", "10 kWp und mehr", "10 bis 15 kWh"],
    ],
    hl_cols=(2,),
)}
<p>Für die Kärntner Landesförderung reichen 5 kWh Speicher. Die meisten aktuellen Systeme sind modular: Sie
starten mit 5 oder 10 kWh und erweitern um Batteriemodule, wenn Wärmepumpe oder E-Auto dazukommen. Wer
Notstrom will, plant die Kapazität nach den Geräten, die bei einem Ausfall laufen müssen, etwa Kühlschrank,
Heizungspumpe und Router. Mehr zur Auslegung auf der Leistungsseite {a('batteriespeicher', 'Batteriespeicher')}.</p>
{A.box("Ein 10-kWh-Speicher an einem Haushalt mit 3.500 kWh Jahresverbrauch wird selten voll ausgenutzt. "
       "Entscheidend ist das Lastprofil am Abend, nicht die Modulleistung auf dem Dach.",
       label="Häufiger Fehler:")}
"""),
        ("Rechnet sich ein Stromspeicher? Eigenverbrauch und Rechenbeispiel", "wirtschaftlichkeit", f"""
<p>Ohne Speicher nutzt ein typischer Haushalt rund 30 Prozent seines Solarstroms selbst, der Rest geht ins Netz.
Mit passendem Speicher steigt der Eigenverbrauch auf 60 bis 80 Prozent, die Stromrechnung sinkt mit PV und
Speicher um bis zu 85 Prozent. Der Grund ist die Preisschere: Jede selbst genutzte Kilowattstunde ersetzt
Netzstrom für rund 32 Cent, eine eingespeiste bringt beim OeMAG-Marktpreis je nach Monat 6,146 Cent (Juli 2026)
bis 14,874 Cent (Oktober und November 2026).</p>
{A.table(
    ["Rechenbeispiel 10-kWh-Speicher (Nachrüstung)*", "Wert"],
    [
        ["Preis bei 1.000 € je kWh (Mitte der Spanne)", "10.000 €"],
        ["minus Landespauschale Kärnten für die Nachrüstung", "1.000 €"],
        ["Kosten nach Förderung", "9.000 €"],
        ["Zusätzlich selbst genutzter Solarstrom (rund 300 volle Ladungen im Jahr)", "3.000 kWh"],
        ["Vorteil je kWh: 32 ct Netzbezug minus 6,146 ct entgangene Einspeisung", "rund 25,9 ct"],
        ["Ersparnis pro Jahr", "rund 776 €"],
        ["Amortisation des Speichers allein", "rund 11,6 Jahre"],
    ],
    hl_cols=(1,),
)}
<p>Bei einer Lebensdauer von 15 bis 20 Jahren und 8.000 bis 10.000 Ladezyklen bleibt damit ein
Gewinnzeitraum. Für nachgerüstete Speicher rechnet man in Österreich mit 8 bis 12 Jahren Amortisation. Liegt
der Marktpreis höher, wie im Herbst 2026, ist die entgangene Einspeisung mehr wert und die Ersparnis kleiner;
steigen die Strompreise, rechnet sich der Speicher schneller. Deutlich besser sieht die Rechnung für ein
komplettes PV-System mit Speicher aus, das von Anfang an gemeinsam geplant und gefördert wird: Bei
EBZ-Projekten mit hohem Eigenverbrauch liegt die Amortisation typischerweise bei 4 bis 6 Jahren, wie der
Ratgeber {a('/ab-wann-lohnt-sich-photovoltaik-mit-speicher/', 'Ab wann lohnt sich Photovoltaik mit Speicher?')}
vorrechnet.</p>
<p>Was der Speicher nicht aufnimmt, müssen Sie nicht zum Marktpreis abgeben: Wie Sie den Rest am besten
verkaufen, steht im Ratgeber {a('/strom-verkaufen-photovoltaik/', 'Strom verkaufen mit Photovoltaik')}.</p>
<p><small>*Rechenbeispiel mit Annahmen, Stand Dezember 2026: Richtwert 1.000 Euro je kWh, 300 volle Ladungen
pro Jahr (im Winter wird der Speicher oft nicht voll), Netzbezug 32 Cent brutto, Einspeisung zum OeMAG-Marktpreis
Juli 2026, ohne Speicherverluste und Strompreisänderungen. Ihr Ergebnis hängt von Verbrauch, Anlage und Tarif ab.</small></p>
{A.cta("Speicherpreis für Ihr Haus berechnen lassen",
       "Wir prüfen Verbrauch, Anlage und Zählerschrank und legen Ihnen ein Festpreisangebot mit passender "
       "Speichergröße vor, auf Wunsch mit Notstrom oder Ersatzstrom.",
       secondary=("batteriespeicher", "Zum Batteriespeicher"))}
"""),
        ("Förderung für Stromspeicher 2026 und der Ausblick auf 2027", "foerderung", f"""
<p><b>Stand Dezember 2026 gibt es in Kärnten Geld für den Stromspeicher, vom Bund derzeit nicht.</b> Die
Übersicht für Ihre Kalkulation:</p>
{A.table(
    ["Förderung", "Höhe", "Bedingungen, Stand Dezember 2026"],
    [
        ["Land Kärnten: neue PV-Anlage mit Speicher", "3.000 € Pauschale",
         "PV ab 5 kWp mit gleichzeitig neuem Speicher ab 5 kWh, Anlagen ab 1. Jänner 2026 errichtet, höchstens 50 % der Baukosten, 2. Call bis 31. Dezember 2026"],
        ["Land Kärnten: Speicher-Nachrüstung", "1.000 € Pauschale",
         "Speicher ab 5 kWh an bestehender PV-Anlage, Antrag nach Fertigstellung, 2. Call bis 31. Dezember 2026"],
        ["Bund: EAG-Investitionszuschuss", "im Call 2026: 150 € je kWh",
         "nur mit neuer oder erweiterter PV-Anlage; der letzte Call endete am 22. Oktober 2026, derzeit nicht beantragbar"],
        ["Bund ab 2027: Systemförderung", "Höhe offen",
         "laut BMWET geplant, nicht beschlossen: Speicher mit intelligenter Steuerung, Antrag nach Installation und Rechnung, Nachrüstung soll förderbar werden"],
        ["Klima- und Energiefonds: Energiemanagement", "50 %, bis 600 €",
         "für Haushalte, Registrierung vor der Rechnung, bis 15. April 2027"],
    ],
    hl_cols=(1,),
)}
<p>Für die Planung heißt das: Wer jetzt kauft, kombiniert den Speicher sinnvoll mit einem
{a('ems', 'Energiemanagementsystem')}. Laut BMWET sollen Projekte mit intelligentem Speicher, die ab
1. November 2026 in Betrieb gehen, 2027 im neuen System beantragbar sein; Höhe und Technikkriterien sind
noch offen, versprechen kann das heute niemand. Die Kärntner Pauschale ist budgetiert, ob für 2027 ein neuer
Call kommt, ist nicht bekannt. In der Steiermark gibt es derzeit keine PV-Landesförderung. Die Förderungen
der anderen Bundesländer, etwa Oberösterreich mit 150 Euro je kWh für die Nachrüstung, stehen im Ratgeber
{a('/foerderung-fuer-pv-speicher/', 'Förderung für PV-Speicher')}, alle Kärntner Details unter
{a('/foerderung-pv-speicher-kaernten/', 'Förderung PV-Speicher Kärnten')}.</p>
<p><small>Stand Dezember 2026. Maßgeblich sind die Richtlinien des Landes Kärnten, der EAG-Abwicklungsstelle und
des Klima- und Energiefonds. Ob das Kärntner Budget für Ihren Antrag reicht, klären wir vor dem Angebot.</small></p>
"""),
        ("Stromspeicher kaufen: Checkliste für das Angebot", "kaufen", f"""
<p>Wer einen Stromspeicher kaufen will, bekommt Angebote, die schwer vergleichbar sind. Mit diesen Punkten
trennen Sie gute von teuren Angeboten:</p>
<ul>
  <li><b>Nutzbare Kapazität:</b> Die Entladetiefe aktueller Lithium-Eisenphosphat-Speicher liegt nahe an der
  Nennkapazität. Rechnen Sie den Preis immer auf die nutzbaren kWh um.</li>
  <li><b>Garantie:</b> Üblich sind 10 Jahre mit mindestens 80 Prozent Restkapazität. Hochwertige Speicher sind
  für 8.000 bis 10.000 Ladezyklen ausgelegt.</li>
  <li><b>Erweiterbarkeit:</b> Lässt sich der Speicher später um Module ergänzen, wenn Wärmepumpe oder E-Auto
  kommen?</li>
  <li><b>Notstrom:</b> Steht im Angebot, ob Notstromsteckdose, Ersatzstrom oder keins von beiden? Ist die
  Umschalteinrichtung enthalten?</li>
  <li><b>Komplettpreis:</b> Sind Wechselrichter, Installation, Zählerschrank-Anpassung, Inbetriebnahme und
  Anmeldung beim Netzbetreiber enthalten?</li>
  <li><b>Steuerung:</b> Kann der Speicher mit Energiemanagement, Wallbox und Wärmepumpe zusammenarbeiten? Das
  ist auch für die geplante Systemförderung 2027 relevant.</li>
  <li><b>Förderung:</b> Übernimmt der Betrieb den Förderantrag und achtet auf Fristen und Rechnungsdaten?</li>
</ul>
<h3>Finanzierung statt Einmalzahlung</h3>
<p>Mit neuer PV-Anlage müssen Sie den Speicher nicht auf einmal bezahlen: Die
{a('finanzierung', 'EBZ-Finanzierung')} startet ab 147 Euro im Monat inklusive Speicher*. Die Anlage gehört
Ihnen ab dem ersten Tag, und Sie erhalten die volle Förderung als Privatperson.</p>
<p><small>*Beispielkondition, abhängig von Anlagengröße, Laufzeit und Anzahlung.</small></p>
"""),
        ("So läuft der Speicherkauf bei EBZ Energie ab", "ablauf", f"""
{A.steps([
    ("Beratung und Bestandsaufnahme",
     "Wir sehen uns Verbrauch, Dach oder Bestandsanlage, Wechselrichter und Zählerschrank an und klären, ob "
     "Notstrom oder Ersatzstrom gewünscht ist."),
    ("Festpreisangebot",
     "Sie erhalten ein Angebot mit allen Komponenten, Montage und Anmeldung. Bei einer neuen Anlage gehört der "
     "Projektbericht mit 3D-Belegplan und Statikreport dazu, bei der Nachrüstung legen wir AC- und DC-Variante "
     "nebeneinander."),
    ("Förderung",
     "Wir prüfen die Kärntner Landesförderung und die Energiemanagement-Förderung und bereiten die Unterlagen "
     "vor, damit keine Frist verloren geht."),
    ("Installation",
     "Zertifizierte Fachkräfte installieren Speicher, Wechselrichter und Zählerkonfiguration. Eine Nachrüstung "
     "ist meist an einem Tag erledigt, eine neue Anlage mit Speicher in 2 bis 3 Tagen."),
    ("Inbetriebnahme und Übergabe",
     "Einrichtung der App, bei Notstrom ein Test mit simuliertem Netzausfall, Fertigstellungsmeldung an den "
     "Netzbetreiber und Endabrechnung der Förderung."),
])}
{A.cta("Jetzt Angebot für Ihren Stromspeicher anfordern",
       "Kostenlose Erstberatung, Festpreisangebot und Montage durch zertifizierte Fachkräfte in Kärnten und der "
       "Steiermark, auf Wunsch mit Finanzierung ab 147 Euro im Monat*.",
       primary=("kontakt", "Angebot anfordern"), secondary=("finanzierung", "Zur Finanzierung"))}
"""),
        ("Fazit: Der richtige Stromspeicher zum fairen Preis", "fazit", f"""
<p>Ein Stromspeicher kostet 2026 rund 800 bis 1.200 Euro je kWh inklusive Installation, ein 10-kWh-Speicher
also rund 8.000 bis 12.000 Euro vor Förderung. Am günstigsten kaufen Sie ihn gemeinsam mit einer neuen
PV-Anlage: ein Wechselrichter, eine Montage und in Kärnten 3.000 Euro Landespauschale statt 1.000 Euro für die
Nachrüstung. Entscheidend für die Wirtschaftlichkeit ist eine Größe, die zum Abendverbrauch passt, und ein
Angebot, in dem Notstrom, Zählerschrank und Anmeldung klar ausgewiesen sind.</p>
"""),
    ],

    "partner": {
        "h2": "Ihr Partner für Stromspeicher: EBZ Energie aus Villach",
        "toc": "Ihr Partner: EBZ Energie",
        "text": ("EBZ Energie plant und installiert Photovoltaik mit Batteriespeicher in Kärnten und der Steiermark, "
                 "mit zertifizierten Fachkräften und über 300 dokumentierten Projekten in 6 Bundesländern. Wir "
                 "rüsten Bestandsanlagen jeder Marke nach, planen Notstrom und Ersatzstrom und übernehmen Anmeldung "
                 "und Förderantrag."),
        "grid": [
            ("Größe nach Lastprofil", "Speicher passend zu Ihrem Abendverbrauch, nicht nach Katalog."),
            ("Notstrom mitgedacht", "Von der Notstromsteckdose bis zum Ersatzstrom für das ganze Haus."),
            ("Festpreis", "Angebot inklusive Installation, Anmeldung und getrennt ausgewiesenen Extras."),
            ("Förderung inklusive", "Kärntner Landespauschale und Energiemanagement-Förderung aus einer Hand."),
        ],
    },

    "faq": [
        ("Was kostet ein Stromspeicher mit 10 kWh?",
         "Ein 10-kWh-Speicher kostet in Österreich rund 8.000 bis 12.000 Euro inklusive Installation vor Förderung "
         "(Richtwert 800 bis 1.200 Euro je kWh, Stand Oktober 2026). In Kärnten gibt es 1.000 Euro für die "
         "Nachrüstung oder 3.000 Euro, wenn der Speicher mit einer neuen PV-Anlage ab 5 kWp kommt."),
        ("Was kostet ein Stromspeicher mit 15 kWh?",
         "Aus dem Richtwert von 800 bis 1.200 Euro je kWh ergeben sich rechnerisch rund 12.000 bis 18.000 Euro "
         "inklusive Installation. 15 kWh passen zu Haushalten mit Wärmepumpe oder E-Auto und 8.000 kWh "
         "Jahresverbrauch oder mehr. Den genauen Preis zeigt erst ein Angebot für Ihr Haus."),
        ("Was kostet ein Notstromspeicher?",
         "Zum Speicherpreis von 800 bis 1.200 Euro je kWh kommen ein notstromfähiger Wechselrichter und eine "
         "Umschalteinrichtung dazu. Eine einfache Notstromsteckdose ist günstiger als Ersatzstrom für das ganze "
         "Haus. Ein 10-kWh-Speicher versorgt 500 Watt Dauerlast rund 20 Stunden."),
        ("Lohnt sich ein Stromspeicher 2026?",
         "Meist ja, wenn er zum Verbrauch passt. Er hebt den Eigenverbrauch von rund 30 auf 60 bis 80 Prozent, jede "
         "gespeicherte kWh ersetzt Netzstrom für rund 32 Cent. Ein nachgerüsteter Speicher allein amortisiert "
         "sich in rund 8 bis 12 Jahren, eine neue PV-Anlage mit Speicher bei EBZ-Projekten in 4 bis 6 Jahren."),
        ("Welche Speichergröße brauche ich?",
         "Faustformel: 1 bis 1,5 kWh je 1.000 kWh Jahresverbrauch. Ein Haushalt mit 6.000 kWh liegt bei 8 bis "
         "10 kWh, mit Wärmepumpe oder E-Auto bei 10 bis 15 kWh. Für die Kärntner Landesförderung reichen 5 kWh."),
        ("Ist es günstiger, den Speicher gleich mit der PV-Anlage zu kaufen?",
         "In der Regel ja: Ein Hybridwechselrichter steuert Module und Speicher, Montage und Anmeldung fallen nur "
         "einmal an. In Kärnten gibt es für PV mit Speicher 3.000 Euro Landespauschale, für die reine "
         "Nachrüstung 1.000 Euro."),
        ("Gibt es eine Bundesförderung für Stromspeicher?",
         "Derzeit nicht. Der EAG-Zuschuss von 150 Euro je kWh galt im Call 2026 nur mit neuer PV-Anlage, der "
         "letzte Call endete am 22. Oktober 2026. Ab 2027 ist laut BMWET eine Systemförderung für Speicher mit "
         "intelligenter Steuerung geplant, auch für Nachrüstungen; Höhe und Kriterien sind offen."),
        ("Kann ich einen Stromspeicher finanzieren?",
         "Mit einer neuen PV-Anlage ja: Die EBZ-Finanzierung startet ab 147 Euro im Monat inklusive Speicher "
         "(Beispielkondition). Die Anlage gehört Ihnen ab dem ersten Tag, und Sie erhalten die volle private "
         "Förderung."),
    ],

    "author_note": ("Mario Zintl führt die EBZ Energie GmbH in Villach. Sein Team hat über 300 Photovoltaikprojekte "
                    "umgesetzt, viele davon mit Batteriespeicher und Notstrom. Die Preise in diesem Ratgeber sind "
                    "Richtwerte aus der Angebotspraxis, Förderangaben Stand Dezember 2026; maßgeblich sind das "
                    "individuelle Angebot und die offiziellen Richtlinien. Keine Rechts- oder Steuerberatung."),
    "sources": [
        ("EAG-Abwicklungsstelle: Investitionszuschuss Photovoltaik und Speicher",
         "https://www.eag-abwicklungsstelle.at/wissen/investitionszuschuss-photovoltaik-und-speicher/"),
        ("Förderportal des Landes Kärnten", "https://www.ktn.gv.at/"),
        ("Klima- und Energiefonds: Energiemanagement für Haushalte 2026",
         "https://www.klimafonds.gv.at/foerderung/energiemanagement-haushalte-2026/"),
        ("OeMAG: Marktpreis", "https://www.oem-ag.at/de/marktpreis/"),
    ],
    "related": [
        ("batteriespeicher", "Batteriespeicher: Technik und Auslegung"),
        ("/pv-speicher-nachruesten/", "PV-Speicher nachrüsten: AC oder DC"),
        ("/notstrom/", "Notstrom mit Photovoltaik"),
        ("/strom-verkaufen-photovoltaik/", "Strom verkaufen mit Photovoltaik"),
    ],
    "cta": {
        "h3": "Festpreis für Ihren Stromspeicher",
        "text": "Wir sagen Ihnen, welche Größe sich bei Ihrem Verbrauch rechnet, mit oder ohne Notstrom.",
        "primary": ("kontakt", "Angebot anfordern"),
    },
    "final_h2": "Ihr Stromspeicher aus einer Hand",
    "final_text": ("Kostenlose Erstberatung, ehrliche Zahlen und ein Team aus Villach, das Planung, "
                   "Montage und Förderabwicklung aus einer Hand übernimmt."),
}
