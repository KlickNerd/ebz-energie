"""Ratgeber: Einspeisetarif für Photovoltaik in Österreich (umfassender Leitfaden).

Zusammengeführt aus drei Live-Artikeln:
  /einspeisetarif-fuer-photovoltaik/ (Nov. 2025),
  /einspeisetarif-photovoltaik-oesterreich-vergleich/ (Juli 2025),
  /einspeiseverguetung/ (Nov. 2025).
OeMAG-Marktpreis auf Stand November 2026 (Oktober 2026: 14,874 ct aktuell, September 2026: 10,168 ct
und Juli 2026: 6,146 ct als Verlauf, Q3 2026: 10,923 ct, Q4 2026: 15,282 ct laut E-Control; andere Monate
ohne belegten Wert, nicht genannt), ältere Werte als Verlauf. Widersprüche der Quellen (quartalsweise vs. monatliche
Berechnung, Steuerpflicht vs. Freibetrag) zugunsten der aktuelleren Rechtslage aufgelöst.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

import article as A
from common import a

ARTICLE = {
    "slug": "einspeisetarif-fuer-photovoltaik",
    "path": "/einspeisetarif-fuer-photovoltaik/",
    "title": "Einspeisetarif Photovoltaik 2026: OeMAG, Anbieter, EG | EBZ",
    "description": ("Einspeisetarif Photovoltaik 2026: OeMAG-Marktpreis 14,874 ct (Oktober), Anbieter "
                    "4 bis 11 ct, Fixpreis oder variabel, Energiegemeinschaft, Steuerfreibetrag."),
    "eyebrow": "Stromtarife · Einspeisung",
    "crumb_label": "Einspeisetarif Photovoltaik",
    "h1": "Einspeisetarif für Photovoltaik 2026: OeMAG-Marktpreis, Anbietervergleich und Alternativen",
    "lead": ("Für eingespeisten Sonnenstrom gibt es in Österreich keinen garantierten Tarif mehr, sondern den "
             "monatlich schwankenden OeMAG-Marktpreis, Angebote privater Versorger und Energiegemeinschaften. "
             "Dieser Ratgeber zeigt, was die Modelle bringen, wo die Fallen liegen und warum Eigenverbrauch "
             "wichtiger bleibt als jeder Tarif."),
    "chips": [
        "OeMAG Oktober 2026: <b>14,874 ct/kWh</b>",
        "Anbietertarife: <b>4 bis 11 ct/kWh</b>",
        "Netzbezug: <b>rund 32 ct/kWh</b>",
        "Steuerfrei: <b>bis 12.500 kWh</b> pro Jahr",
    ],
    "date_published": "2025-06-20",
    "date_modified": "2026-11-20",
    "hero_img": "gen_hero",
    "hero_alt": "Photovoltaikanlage auf einem Hausdach bei Sonnenschein: Einspeisetarif für überschüssigen Solarstrom",

    "tldr": [
        "Der OeMAG-Marktpreis ist die gesetzliche Basisvergütung für Anlagen bis 500 kWp. Er wird seit 2024 "
        "monatlich rückwirkend aus den Börsenpreisen berechnet und beträgt für Oktober 2026 14,874 Cent je "
        "Kilowattstunde (Stand November 2026). Im September 2026 lag er bei 10,168 Cent, im Juli 2026 bei "
        "6,146 Cent; der Wert schwankt monatlich.",
        "Private Energieversorger zahlen je nach Modell 4 bis 11 Cent je kWh (Stand November 2025), koppeln "
        "den Einspeisetarif aber fast immer an einen Strombezugsvertrag mit Bindung und teils Grundgebühr.",
        "Eigenverbrauch schlägt jeden Tarif: Eine selbst genutzte Kilowattstunde spart rund 32 Cent Netzbezug, "
        "eine eingespeiste bringt rund 4 bis 15 Cent. Speicher, Wärmepumpe und E-Auto sind der größere Hebel.",
        "Energiegemeinschaften sind die Alternative: Der Preis wird in der Gemeinschaft vereinbart, in einer lokalen "
        "Erneuerbare-Energie-Gemeinschaft sinken zusätzlich die Netzentgelte um bis zu 57 Prozent.",
        "Einnahmen aus der Einspeisung sind für Privatpersonen bis 12.500 kWh pro Jahr einkommensteuerfrei "
        "(Anlagen bis 35 kWp). Der Nullsteuersatz bei der Anschaffung ist seit 1. April 2025 ausgelaufen.",
    ],
    "kpis": [
        ("14,874 ct", "OeMAG-Marktpreis Oktober 2026"),
        ("6,146 ct", "OeMAG-Marktpreis Juli 2026 (Untergrenze)"),
        ("4 bis 11 ct", "Spanne privater Anbieter (Nov. 2025)"),
        ("12.500 kWh", "steuerfreie Einspeisung pro Jahr"),
    ],

    "sections": [
        ("Was ist der Einspeisetarif und wer legt ihn fest?", "grundlagen", f"""
<p>Der Einspeisetarif (auch Einspeisevergütung) ist der Betrag, den Sie je Kilowattstunde (kWh) Solarstrom
erhalten, den Ihre Photovoltaikanlage erzeugt, Sie aber nicht selbst verbrauchen und daher ins öffentliche
Netz einspeisen. Unter dem alten Ökostromgesetz war das ein über Jahre staatlich garantierter Fixpreis, der
die Volleinspeisung attraktiv machte. Mit dem Erneuerbaren-Ausbau-Gesetz (EAG) hat sich das grundlegend
geändert: Solarstrom ist in den freien Markt integriert, es gibt marktpreisbasierte Vergütungen und
wettbewerbliche Angebote statt eines einheitlichen Tarifs.</p>
<p>Drei Akteure prägen das System. Die Abwicklungsstelle für Ökostrom (OeMAG) ist gesetzlich verpflichtet,
Strom aus PV-Anlagen bis 500 Kilowatt-Peak zum monatlich berechneten Marktpreis abzunehmen. Sie ist das
Sicherheitsnetz und der Referenzwert. Private Energieversorger werben mit eigenen Fix- und variablen Tarifen
um Ihren Überschuss. Und die E-Control als Regulierungsbehörde sorgt mit dem Tarifkalkulator für
Transparenz. Als vierte Option etablieren sich {a('eg', 'Energiegemeinschaften')}, in denen der Strom
direkt an Nachbarn, Betriebe oder Verwandte verkauft wird.</p>
<p>Die wichtigste Regel vorweg: Bei der Überschusseinspeisung, dem Standard für Privathaushalte, wird nur
eingespeist, was nach dem Eigenverbrauch übrig bleibt. Die Volleinspeisung, bei der der gesamte Strom
verkauft wird, ist bei Vergütungen unter 10 Cent und Bezugspreisen um 32 Cent wirtschaftlich kaum noch
sinnvoll.</p>
"""),
        ("Eigenverbrauch schlägt jeden Einspeisetarif", "eigenverbrauch", f"""
<p>Für eine selbst verbrauchte Kilowattstunde sparen Sie den vollen Bezugspreis, der inklusive Netzentgelte,
Abgaben und Steuern bei rund 32 Cent liegt. Für eine eingespeiste erhalten Sie je nach Monat und Abnehmer
rund 4 bis 15 Cent (OeMAG 2026: 6,146 bis 14,874 Cent). Jede selbst genutzte Kilowattstunde ist damit mindestens
doppelt so viel wert wie eine verkaufte. Der
Einspeisetarif ist deshalb nur die Optimierung für den unvermeidbaren Überschuss, nicht der Treiber der
Wirtschaftlichkeit.</p>
{A.table(
    ["Verwendung der Kilowattstunde", "Wert für Sie", "Hebel"],
    [
        ["Selbst verbraucht (direkt)", "rund 32 ct gespart", "Verbrauch in die Sonnenstunden legen"],
        ["Selbst verbraucht (aus dem Speicher)", "rund 32 ct gespart, abzüglich Speicherverluste", "Batteriespeicher, Eigenverbrauch 60 bis 80 %"],
        ["In der Energiegemeinschaft verkauft", "vereinbarter Preis, plus Netzentgelt-Rabatt in der EEG im Nahbereich", "lokale oder regionale EEG"],
        ["Ins Netz eingespeist", "rund 4 bis 15 ct Vergütung", "OeMAG oder Versorger, Tarifvergleich"],
    ],
    hl_cols=(1,),
)}
<p>Praktisch heißt das: Dimensionieren Sie die Anlage passend zum Verbrauch, setzen Sie auf einen
{a('batteriespeicher', 'Batteriespeicher')}, laden Sie das E-Auto zu Mittag und lassen Sie ein
{a('ems', 'Energiemanagementsystem')} Wärmepumpe und Wallbox steuern. Erst dann lohnt sich der Blick auf
den besten Abnehmer für den Rest.</p>
"""),
        ("Der OeMAG-Marktpreis: Basisvergütung mit Schwankung", "oemag-marktpreis", f"""
<p>Die OeMAG nimmt den Überschuss von PV-Anlagen bis 500 kWp zum sogenannten Marktpreis ab. Dieser wird
nicht mehr quartalsweise im Voraus festgelegt, sondern seit Anfang 2024 monatlich und rückwirkend aus dem
durchschnittlichen stündlichen Börsenpreis berechnet. Das bindet die Vergütung direkt ans Marktgeschehen,
überträgt aber auch das Preisrisiko auf Sie: Die Vergütung kann von Monat zu Monat erheblich schwanken.</p>
<p>Um Ausschläge zu dämpfen, gibt es einen Preiskorridor: Der Monatspreis darf den von der E-Control
festgelegten Quartals-Referenzmarktpreis nicht überschreiten und nicht unter 60 Prozent dieses Wertes
fallen. Das begrenzt das Risiko bei einem Preisverfall an der Börse, kappt aber auch Gewinnspitzen.</p>
{A.table(
    ["Zeitraum", "OeMAG-Marktpreis je kWh", "Einordnung"],
    [
        ["Jahresbeginn 2025", "über 9 ct", "Hochphase nach dem Winter"],
        ["Mitte 2025", "unter 6 ct", "Untergrenze des Korridors erreicht"],
        ["12-Monats-Schnitt bis November 2025", "rund 7 ct", "Verlauf laut Quelle, Stand November 2025"],
        ["Juli 2026", "6,146 ct", "an der Untergrenze des Korridors"],
        ["September 2026", "10,168 ct", "nahe der Obergrenze des dritten Quartals"],
        ["Referenzmarktpreis Q3 2026", "10,923 ct", "Obergrenze für die Monatspreise im Quartal"],
        ["Oktober 2026", "14,874 ct", "aktueller Wert, an der Obergrenze des vierten Quartals"],
        ["Referenzmarktpreis Q4 2026", "15,282 ct", "Obergrenze für Oktober bis Dezember 2026"],
    ],
    hl_cols=(1,),
)}
<p><small>Stand: November 2026 (Quellen: oem-ag.at/marktpreis, e-control.at). Der aktuelle Monatswert wird von der OeMAG veröffentlicht, die
laufende Entwicklung kommentieren wir im Ratgeber {a('marktpreis', 'Marktpreis 2026')}.</small></p>
<p>Der große Vorteil des OeMAG-Modells: Sie brauchen keinen gekoppelten Stromliefervertrag, zahlen keine
Grundgebühr und bleiben beim Stromlieferanten frei. Es eignet sich für Betreiber, deren Rechnung auf hohem
Eigenverbrauch beruht und für die die Einspeisung eine Nebenrolle spielt.</p>
"""),
        ("Die Modelle im Vergleich: OeMAG, Fixpreis, variabel, Direktvermarktung, Energiegemeinschaft", "modelle", f"""
<p>Welcher Weg der richtige ist, hängt von Risikobereitschaft, Planungssicherheit und dem Aufwand ab, den
Sie betreiben möchten. Die Übersicht zeigt die fünf Modelle mit ihren Konditionen:</p>
{A.table(
    ["Modell", "Vergütung", "Vorteile", "Nachteile"],
    [
        ["OeMAG-Marktpreis", "monatlicher Marktpreis, Oktober 2026: 14,874 ct (Juli: 6,146 ct)",
         "keine Bindung, keine Grundgebühr, freier Stromlieferant", "Preisrisiko, schwankende Einnahmen"],
        ["Fixpreis beim Versorger", "fester Satz für meist 12 Monate, Spanne 4 bis 11 ct (Nov. 2025)",
         "Planungssicherheit, Schutz vor fallenden Preisen", "kein Gewinn bei steigenden Preisen, Koppelvertrag"],
        ["Variabler Versorgertarif", "OeMAG-Preis plus Bonus oder minus Abschlag",
         "Chance bei steigenden Börsenpreisen, transparent", "Risiko bei fallenden Preisen, oft Koppelvertrag"],
        ["Direktvermarktung", "Erlös an der Börse abzüglich Dienstleisterentgelt",
         "Zugang zum Großhandelsmarkt", "vor allem für größere Anlagen und Betriebe sinnvoll"],
        ["Energiegemeinschaft", "in der Gemeinschaft vereinbarter Preis",
         "fixer, planbarer Preis unter dem Bezugspreis, Netzentgelt-Rabatt in der EEG im Nahbereich", "Gründung oder Beitritt nötig, Abrechnung über Plattform"],
    ],
    hl_cols=(1,),
)}
<h3>Fixpreis oder variabel?</h3>
<p>Ein Fixpreis-Tarif garantiert einen festen Satz je kWh für eine Laufzeit von meist 12 Monaten. Sie
wissen zu Beginn des Vertragsjahres genau, was Sie bekommen, profitieren aber nicht von steigenden
Börsenpreisen. Variable Tarife koppeln die Vergütung an den OeMAG-Marktpreis, manche Anbieter zahlen einen
Bonus obendrauf, andere ziehen eine Bearbeitungsgebühr ab. Liegt ein Fixpreis-Angebot deutlich unter dem
aktuellen Marktpreis, ist Vorsicht geboten. Liegt es darüber, kann es eine gute Absicherung sein.</p>
<h3>Direktvermarktung</h3>
<p>Bei der Direktvermarktung übernimmt ein Energiehändler die Vermarktung Ihres Stroms an der Börse und
behält dafür ein Entgelt ein. Für Anlagen über 500 kWp, für die die OeMAG-Abnahmepflicht nicht gilt, ist
das der Standardweg; für Gewerbeanlagen im Bereich von 50 bis 500 kWp kann es sich rechnen, wenn der
Erlös nach Abzug des Entgelts über dem Marktpreis liegt. Für private Dachanlagen bis 20 kWp spielt die
Direktvermarktung in der Praxis kaum eine Rolle.</p>
"""),
        ("Anbieter vergleichen: Checkliste und Werkzeuge", "anbietervergleich", f"""
<p>Die Bandbreite der Angebote ist groß: Einige Anbieter locken mit Tarifen über 10 Cent je kWh, andere
liegen deutlich darunter (Spanne 4 bis 11 Cent, Stand November 2025). Der höchste Cent-Betrag ist aber
nicht automatisch das beste Angebot. Ein Tarif mit hoher monatlicher Grundgebühr wird für eine kleine Anlage
mit geringer Einspeisung schnell unrentabel, und ein gekoppelter Strombezugsvertrag mit teurem Bezugstarif
frisst den Vorteil auf. Prüfen Sie bei jedem Angebot:</p>
<ul>
  <li><b>Tarifart:</b> Fixpreis oder an den OeMAG-Marktpreis gekoppelt? Bei variablen Tarifen: Bonus oder
  Abschlag auf den Marktpreis?</li>
  <li><b>Vergütungshöhe:</b> Cent je kWh, gestaffelt (höherer Satz für die ersten Kilowattstunden) oder
  einheitlich?</li>
  <li><b>Laufzeit und Kündigung:</b> Mindestlaufzeit, meist 12 Monate, und Kündigungsfrist.</li>
  <li><b>Kopplung an den Strombezug:</b> Müssen Sie den Reststrom vom selben Anbieter beziehen? Dann zählt
  das Gesamtpaket aus Einspeise- und Bezugstarif.</li>
  <li><b>Gebühren:</b> Grundgebühr, Verwaltungspauschale, Zählergebühren.</li>
  <li><b>Boni:</b> Sonderboni gelten oft nur für Bestandskunden und setzen den Koppelvertrag voraus.</li>
  <li><b>Abrechnung:</b> Monatlich, quartalsweise oder jährlich?</li>
</ul>
<p>Das wichtigste Werkzeug ist der Tarifkalkulator der E-Control, der Strombezug und Einspeisung
gemeinsam vergleicht. Ergänzend lohnt der Blick auf die Websites der Versorger, weil nicht alle Tarife auf
Portalen gelistet sind. Der Wechsel selbst ist standardisiert: Der neue Anbieter kündigt beim alten und
meldet beim Netzbetreiber um. Vergleichen Sie mindestens einmal im Jahr, spätestens vor Ablauf der
Bindung.</p>
{A.box("Rechnen Sie mit Ihrer tatsächlichen Einspeisemenge. Bei 10 kWp und 70 Prozent Autarkie mit "
       "Speicher bleiben oft nur 5.000 bis 6.500 kWh Einspeisung pro Jahr. Ein Cent Unterschied je kWh "
       "macht dann 50 bis 65 Euro im Jahr aus, eine Grundgebühr von 5 Euro im Monat kostet 60 Euro.",
       label="Rechenhilfe:")}
{A.cta("Anlage, Speicher und Tarif aus einer Hand planen",
       "Wir dimensionieren Ihre PV-Anlage auf hohen Eigenverbrauch und zeigen Ihnen, welches Modell für "
       "den Überschuss zu Ihrem Verbrauch passt.",
       secondary=("photovoltaik", "Zur Photovoltaik-Leistungsseite"))}
"""),
        ("Energiegemeinschaft: Strom teilen statt einspeisen", "energiegemeinschaft", f"""
<p>Die {a('eg', 'Energiegemeinschaft')} ist die Alternative zum Verkauf an OeMAG oder Versorger: Sie
teilen Ihren Überschuss mit Nachbarn, dem Betrieb ums Eck oder auch Verwandten in einem anderen
Bundesland. Der Preis wird innerhalb der Gemeinschaft fix vereinbart, ist damit planbar und liegt
typischerweise unter dem Netzbezugspreis: Der Abnehmer zahlt weniger als beim Versorger. Ob der Erzeuger mehr
bekommt als bei der Einspeisung, hängt vom Monat ab, denn der OeMAG-Marktpreis schwankte 2026 zwischen
6,146 Cent (Juli) und 14,874 Cent (Oktober).</p>
<p>Im Nahbereich kommt ein zweiter Vorteil dazu: Für Strom, der in einer lokalen Erneuerbare-Energie-
Gemeinschaft im selben Netzabschnitt verbraucht wird, sinken die Netzentgelte um bis zu 57 Prozent,
regional um 28 Prozent, auf Netzebene 4 und 5 um bis zu 64 Prozent. Beim österreichweiten Teilen in einer
{a('/buergerenergiegemeinschaft/', 'Bürgerenergiegemeinschaft')} gibt es diesen Rabatt nicht, der vereinbarte Preis gilt aber trotzdem. In der
Übergangsphase nach dem Elektrizitätswirtschaftsgesetz (ElWG) lassen sich neue Zuordnungen laut
Koordinationsstelle vorübergehend nur mit Zählpunkten beim selben Netzbetreiber umsetzen, netzübergreifend
(etwa Kärnten und Wien) voraussichtlich ab April 2027. Seit Oktober 2026 ist außerdem der
{a('/peer-to-peer-strom/', 'Peer-to-Peer-Vertrag')} möglich, ein direkter Verkauf an einen Nachbarn ohne Verein; den Netzentgelt-Rabatt bekommen bis Ende 2026 aber
nur Mitglieder einer EEG, Peer-to-Peer im Nahbereich nach heutigem Stand ab 1. Jänner 2027. Die
Abrechnung übernimmt eine Plattform wie energyfamily. Was Sie konkret sparen, rechnet der
{a('eg_rechner', 'EG-Rechner')} aus. Details zur OeMAG in der Energiegemeinschaft finden Sie im Ratgeber
{a('/oemag-einspeisetarif/', 'OeMAG-Einspeisetarif und Energiegemeinschaft')}.</p>
"""),
        ("Steuern: Was vom Einspeiseerlös bleibt", "steuern", f"""
<p>Einnahmen aus der Stromeinspeisung gelten grundsätzlich als Einkünfte aus Gewerbebetrieb. Für
Privatpersonen gibt es aber eine großzügige Befreiung: Einnahmen aus der Einspeisung von bis zu 12.500 kWh
pro Jahr sind einkommensteuerfrei, sofern die Anlage eine Engpassleistung von höchstens 35 kWp hat. Da
private Dachanlagen diese Grenzen praktisch nie überschreiten, bleiben die Erlöse in der Regel komplett
steuerfrei. Wer mehr einspeist, versteuert nur die Menge über 12.500 kWh, der Wert wirkt als Freibetrag.</p>
<p>Bei der Umsatzsteuer hat sich die Lage geändert: Der Nullsteuersatz auf Anschaffung und Installation von
PV-Anlagen bis 35 kWp ist mit 1. April 2025 ausgelaufen, seitdem gilt wieder der reguläre Satz von 20 Prozent.
Als Ausgleich war die EAG-Investitionsförderung 2026 wieder voll aktiv (150 Euro je kWp bis 10 kWp, 150 Euro
je kWh Speicher); der letzte Call endete am 22. Oktober 2026, derzeit ist kein Bundeszuschuss beantragbar,
ab 2027 ist laut BMWET eine Systemförderung geplant (nicht beschlossen), siehe {a('/photovoltaik-foerderung-oesterreich-2026/', 'Photovoltaik-Förderung Österreich 2026')}.
Unternehmerisch tätige Betreiber können weiterhin die Vorsteuer abziehen.</p>
{A.box("Dieser Abschnitt ersetzt keine Steuerberatung. Bei Anlagen über 35 kWp, bei gewerblicher Nutzung "
       "oder bei mehreren Zählpunkten klären Sie die Details mit Ihrer Steuerberatung.", label="Hinweis:")}
"""),
        ("Von der Planung zur ersten Gutschrift", "ablauf", f"""
{A.steps([
    ("Anlage auf Eigenverbrauch dimensionieren",
     "Der Fachbetrieb analysiert Verbrauch und Dach und plant Leistung und Speicher so, dass möglichst wenig "
     "Überschuss entsteht. Bei EBZ Energie mit Projektbericht, 3D-Belegplan und Statikreport."),
    ("Netzzugang sichern",
     "Der Netzzutrittsantrag beim Netzbetreiber liefert nach der technischen Prüfung die Zählpunktnummer, "
     "die für Förderung und Einspeisevertrag nötig ist."),
    ("Förderung klären",
     "Im Call 2026 wurde der EAG-Antrag mit der Zählpunktnummer vor der Inbetriebnahme gestellt (23. April "
     "bis 11. Mai, 16. bis 30. Juni, 8. bis 22. Oktober 2026); derzeit ist kein Bundeszuschuss beantragbar. Ab "
     "2027 soll laut BMWET eine Systemförderung mit Antrag nach der Installation folgen (nicht beschlossen). "
     "Landesförderungen wie die Kärntner Pauschale werden nach Fertigstellung beantragt."),
    ("Abnehmer wählen",
     "Anmeldung bei der OeMAG zum Marktpreis, Vertrag mit einem Versorger oder Beitritt zu einer "
     "Energiegemeinschaft. Ein Wechsel ist nach Ablauf der Bindung jederzeit möglich."),
    ("Inbetriebnahme und Abrechnung",
     "Der Fachbetrieb meldet die Anlage fertig, der Netzbetreiber installiert den Smart Meter und gibt die "
     "Einspeisung frei. Ab dann wird der Überschuss gutgeschrieben."),
])}
{A.cta("Wir kümmern uns um Netzzutritt, Förderung und Einspeisevertrag",
       "Von der Dimensionierung über den Netzzutrittsantrag bis zur Wahl des Abnehmers: EBZ Energie "
       "begleitet Sie durch jeden Schritt.",
       primary=("kontakt", "Kostenlose Beratung"), secondary=("eg", "Zur Energiegemeinschaft"))}
"""),
        ("Fazit: Erst Eigenverbrauch, dann Tarif", "fazit", f"""
<p>Der Einspeisetarif für Photovoltaik hat sich vom Subventionsmodell zum Marktinstrument gewandelt. Der
OeMAG-Marktpreis schwankte 2026 zwischen 6,146 Cent (Juli, Untergrenze) und 14,874 Cent (Oktober), private
Anbieter zahlen 4 bis 11 Cent mit Bindung, Energiegemeinschaften vereinbaren fixe Preise und sparen als EEG im Nahbereich Netzentgelte.
Der größte Hebel bleibt aber der Eigenverbrauch: Jede selbst genutzte Kilowattstunde ist mit rund 32 Cent
je nach Monat zwei- bis fünfmal so viel wert wie eine an die OeMAG verkaufte. Planen Sie die Anlage darauf, holen Sie sich für den
Rest den passenden Abnehmer und vergleichen Sie einmal im Jahr.</p>
"""),
    ],

    "partner": {
        "h2": "Ihr Partner für Photovoltaik und Einspeisung: EBZ Energie",
        "toc": "Ihr Partner: EBZ Energie",
        "text": ("EBZ Energie aus Villach plant und montiert Photovoltaikanlagen mit Speicher in Kärnten und der "
                 "Steiermark und betreut Energiegemeinschaften österreichweit. Wir dimensionieren auf hohen "
                 "Eigenverbrauch, erledigen Netzzutritt und Förderantrag und zeigen Ihnen, welches "
                 "Vergütungsmodell zu Ihrem Verbrauch passt."),
        "grid": [
            ("Eigenverbrauch zuerst", "Speicher, Wärmepumpe und Wallbox so geplant, dass wenig Überschuss bleibt."),
            ("Netzzutritt und Förderung", "Zählpunkt, Landesförderantrag und Fertigstellungsmeldung aus einer Hand."),
            ("Energiegemeinschaft", "Beitritt oder Gründung, Abrechnung über Plattform, netzübergreifend voraussichtlich ab April 2027."),
            ("Ehrliche Zahlen", "Tarifvergleich mit Ihrer tatsächlichen Einspeisemenge, keine Lockangebote."),
        ],
    },

    "faq": [
        ("Wie hoch ist der aktuelle Einspeisetarif für Photovoltaik in Österreich?",
         "Es gibt keinen einheitlichen Tarif mehr. Der OeMAG-Marktpreis als Referenz beträgt für Oktober 2026 "
         "14,874 Cent je kWh (Stand November 2026), im September 2026 lag er bei 10,168 Cent, im Juli 2026 bei "
         "6,146 Cent. Private "
         "Versorger zahlen je nach Modell 4 bis 11 Cent (Stand November 2025), meist gekoppelt an einen "
         "Strombezugsvertrag."),
        ("Lohnt es sich mehr, Solarstrom selbst zu verbrauchen oder einzuspeisen?",
         "Selbst verbrauchen. Eine eigene Kilowattstunde spart rund 32 Cent Netzbezug, eine eingespeiste bringt "
         "rund 4 bis 15 Cent. Speicher, Wärmepumpe, E-Auto und ein Energiemanagementsystem, das Verbraucher in die "
         "Sonnenstunden legt, sind deshalb der größere Hebel als jeder Tarifwechsel."),
        ("Wie wird der OeMAG-Marktpreis berechnet?",
         "Seit Anfang 2024 monatlich und rückwirkend aus dem durchschnittlichen stündlichen Börsenpreis. Ein "
         "Preiskorridor begrenzt den Wert: nicht über dem Quartals-Referenzmarktpreis der E-Control und nicht "
         "unter 60 Prozent davon. Die OeMAG nimmt Strom aus Anlagen bis 500 kWp zu diesem Preis ab."),
        ("Fixpreis oder variabler Einspeisetarif: Was ist besser?",
         "Ein Fixpreis für meist 12 Monate schützt vor fallenden Preisen, bringt aber nichts bei steigenden. "
         "Ein variabler Tarif folgt dem OeMAG-Marktpreis, teils mit Bonus oder Abschlag. Vergleichen Sie das "
         "Fixangebot mit dem aktuellen Marktpreis und prüfen Sie Grundgebühr, Bindung und den gekoppelten "
         "Bezugstarif."),
        ("Kann ich den Abnehmer für meinen Solarstrom frei wählen und wechseln?",
         "Ja. Sie entscheiden zwischen OeMAG, privatem Versorger und Energiegemeinschaft. Attraktive Versorgertarife "
         "setzen meist voraus, dass Sie auch Ihren Reststrom dort beziehen. Ein Wechsel ist nach Ablauf der "
         "Mindestlaufzeit, meist 12 Monate, unkompliziert: Der neue Anbieter kündigt beim alten und meldet beim "
         "Netzbetreiber um."),
        ("Was bringt eine Energiegemeinschaft im Vergleich zur Einspeisung?",
         "In der Energiegemeinschaft wird der Preis intern fix vereinbart und ist damit planbar, während der "
         "OeMAG-Marktpreis monatlich schwankt (2026 zwischen 6,146 und 14,874 Cent). Ob der Erzeuger mehr bekommt "
         "als bei der Einspeisung, hängt deshalb vom Monat ab; der Abnehmer zahlt meist weniger als beim Versorger. In einer "
         "lokalen EEG sinken zusätzlich die Netzentgelte um bis zu 57 Prozent (regional 28 Prozent). "
         "Österreichweites Teilen ist als Bürgerenergiegemeinschaft möglich, dann ohne Netzentgelt-Rabatt und über "
         "mehrere Netzbetreiber laut Koordinationsstelle voraussichtlich erst ab April 2027."),
        ("Muss ich Einnahmen aus der Einspeisung versteuern?",
         "Für Privatpersonen sind Einnahmen aus bis zu 12.500 kWh Einspeisung pro Jahr einkommensteuerfrei, "
         "wenn die Anlage höchstens 35 kWp Engpassleistung hat. Nur die Menge darüber ist steuerpflichtig. Die "
         "Umsatzsteuer auf die Anschaffung beträgt seit 1. April 2025 wieder 20 Prozent."),
        ("Was ist der Unterschied zwischen Überschuss- und Volleinspeisung?",
         "Bei der Überschusseinspeisung verbrauchen Sie zuerst selbst und speisen nur den Rest ein, das ist der "
         "Standard für Haushalte. Bei der Volleinspeisung wird der gesamte Strom verkauft. Bei Vergütungen unter "
         "10 Cent und Bezugspreisen um 32 Cent ist die Volleinspeisung für neue Privatanlagen wirtschaftlich "
         "nicht mehr sinnvoll."),
    ],

    "author_note": ("Mario Zintl führt die EBZ Energie GmbH in Villach. Sein Team plant PV-Anlagen mit Speicher in "
                    "Kärnten und der Steiermark und begleitet Energiegemeinschaften österreichweit. Die "
                    "OeMAG-Werte in diesem Ratgeber werden monatlich geprüft, Stand November 2026. Keine "
                    "Rechts- oder Steuerberatung, maßgeblich sind die Veröffentlichungen von OeMAG und E-Control."),
    "sources": [
        ("OeMAG: Abwicklungsstelle für Ökostrom, Marktpreis", "https://www.oemag.at/"),
        ("E-Control: Tarifkalkulator und Regulierung", "https://www.e-control.at/"),
        ("Koordinationsstelle: FAQs zum ElWG", "https://energiegemeinschaften.gv.at/faqs-zum-elwg/"),
        ("Koordinationsstelle: Peer-to-Peer-Vertrag", "https://energiegemeinschaften.gv.at/peer-to-peer/"),
    ],
    "related": [
        ("marktpreis", "OeMAG-Marktpreis 2026: aktuelle Entwicklung"),
        ("eg", "Energiegemeinschaft: Strom teilen statt einspeisen"),
        ("/kosten-einer-solaranlage/", "Kosten einer Solaranlage 2026"),
        ("batteriespeicher", "Batteriespeicher: Eigenverbrauch erhöhen"),
        ("/strom-verkaufen-photovoltaik/", "Strom verkaufen mit Photovoltaik: 4 Wege"),
    ],
    "cta": {
        "h3": "Mehr aus jeder Kilowattstunde",
        "text": "Wir planen Ihre Anlage auf hohen Eigenverbrauch und finden den passenden Abnehmer für den Rest.",
        "primary": ("kontakt", "Kostenlose Beratung"),
    },
    "final_h2": "Ihre Anlage, Ihr Strom, Ihr Tarif",
    "final_text": ("Kostenlose Erstberatung, ehrliche Zahlen und ein Team aus Villach, das Planung, "
                   "Montage und Förderabwicklung aus einer Hand übernimmt."),
}
