"""Ratgeber: PV-Anlage mit 15 kWp und Speicher (Kaufseite, Zielgruppe Haus mit Wärmepumpe und E-Auto).

Neuer Artikel (kein WordPress-Vorgänger), erstellt 2026-12-15 nach dem Vorbild der
10-kWp-Komplettanlage (/photovoltaik-komplettanlage-10-kwp-mit-speicher-und-montage/), eigene Texte.
Ziel-Keywords (Google Ads, Österreich): "pv anlage 15 kwp mit speicher" 50/Monat (Jänner bis April 70 bis 110),
"photovoltaik 15 kwp" 10.

Faktenbasis (alles aus dem Repo, Stand Dezember 2026):
  - Module, Dachfläche, Ertrag je kWp (1.000 bis 1.150 kWh), Speicher-Faustregel: pv_anlage_kwp_groessen.py
  - Preise: nur der freigegebene Richtpreis 10 kWp mit Speicher 15.000 bis 22.000 EUR, 10 kWp ohne Speicher
    10.000 bis 15.000 EUR (kosten_einer_solaranlage.py), Speicher 800 bis 1.200 EUR je kWh (pv_speicher_nachruesten.py).
    Für 15 kWp KEIN Festwert (Docstring-Regel in pv_anlage_kwp_groessen.py): nur die lineare Hochrechnung des
    10-kWp-Richtpreises als rechnerische Obergrenze, mit * gekennzeichnet.
  - Wärmepumpe 3.000 bis 5.000 kWh (photovoltaik_fuer_waermepumpe.py), E-Auto 2.000 kWh bei 12.000 km und
    100 km für 1 bis 3 EUR (pv_anlage_kwp_groessen.py, wallbox_foerderung_kosten.py)
  - Netzanschluss: ElWG §§ 75a, 76, 96, 101 laut elwg_beschluss_oesterreich.py; § 96 Abs. 5 am 17.12.2026 auf
    jusline.at selbst nachgelesen ("netzwirksame Leistung bis 15 kW", bestehender Bezugsanschluss).
  - Förderung: build/seo/_fakten_2026-10.md (Kärnten 2. Call bis 31.12.2026, EAG 2026 abgeschlossen,
    Systemförderung 2027 geplant, EMS bis 600 EUR, Kesseltausch 5.000 EUR, Kärnten Wärmepumpe 3.000 EUR)
  - Finanzierung: ab 147 EUR/Monat, Beispiel 10 kWp + 10 kWh ab 164 EUR über 300 Monate (finanzierung.py)
  - Referenzen: Stadthaus Graz 18 kWp/18 kWh, Niederösterreich 18 kWp/16 kWh, Wien 10,92 kWp/20 kWh,
    Krumpendorf 25 kWp (4 Tage) laut build/pages/referenz_projekte.py
Rechenbeispiel Ersparnis: eigene Annahmen (9.500 kWh Verbrauch, 6.000 kWh Eigenverbrauch, 30 ct Netzstrom),
OeMAG Juli und Oktober 2026 als Spanne, mit * gekennzeichnet.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

import article as A
from common import a

ARTICLE = {
    "slug": "pv-anlage-15-kwp-mit-speicher",
    "path": "/pv-anlage-15-kwp-mit-speicher/",
    "cluster": "Photovoltaik",
    "title": "PV-Anlage 15 kWp mit Speicher: Kosten und Ertrag | EBZ",
    "description": ("PV-Anlage mit 15 kWp und Speicher für Wärmepumpe und E-Auto: 15.000 bis 17.000 kWh im Jahr, "
                    "rund 75 m² Dach, 10 bis 15 kWh Speicher. Kosten und Förderung."),
    "eyebrow": "Photovoltaik · 15 kWp mit Speicher",
    "crumb_label": "PV-Anlage 15 kWp",
    "h1": "PV-Anlage mit 15 kWp und Speicher: Kosten, Ertrag und Auslegung für Wärmepumpe und E-Auto",
    "lead": ("Eine PV-Anlage mit 15 kWp erzeugt in Kärnten und der Steiermark rund 15.000 bis 17.000 Kilowattstunden "
             "im Jahr und braucht etwa 75 Quadratmeter Dach. Sie ist die passende Größe für Häuser, in denen "
             "Wärmepumpe und E-Auto am Strom hängen; dieser Ratgeber zeigt Speichergröße, Kosten, Förderung und "
             "Netzanschluss."),
    "chips": [
        "Ertrag: <b>15.000 bis 17.000 kWh</b> pro Jahr*",
        "Dach: <b>rund 75 m²</b> für etwa 35 Module",
        "Speicher: <b>10 bis 15 kWh</b> üblich",
        "Kärnten: <b>3.000 €</b> Landespauschale mit Speicher",
    ],
    "date_published": "2026-12-15",
    "date_modified": "2026-12-15",
    "hero_img": "pv_efh",
    "hero_alt": "Photovoltaikanlage auf dem Ziegeldach eines Einfamilienhauses, Beispiel für eine 15-kWp-Anlage mit Speicher",

    "tldr": [
        "Eine 15-kWp-Anlage besteht aus rund 35 Modulen auf etwa 75 Quadratmetern und erzeugt in Kärnten und der "
        "Steiermark bei guter Lage 15.000 bis 17.000 kWh im Jahr*. Sie passt zu Haushalten, die mit Wärmepumpe und "
        "E-Auto auf rund 9.000 bis 11.000 kWh Verbrauch kommen.",
        "Speicher: 10 bis 15 kWh sind üblich, nach der Faustregel 1 bis 1,5 kWh je 1.000 kWh Jahresverbrauch. "
        "Für die Kärntner Landespauschale braucht es mindestens 5 kWh.",
        "Preis: Freigegeben ist der Richtpreis für 10 kWp mit Speicher (15.000 bis 22.000 Euro vor Förderung). "
        "Größere Anlagen kosten je kWp weniger; linear hochgerechnet liegt die Obergrenze für 15 kWp bei "
        "22.500 bis 33.000 Euro*.",
        "Im Rechenbeispiel mit 9.500 kWh Verbrauch bringt die Anlage rund 2.400 bis 3.300 Euro im Jahr* aus "
        "gespartem Netzstrom und Einspeisung.",
        "Stand Dezember 2026: Kärnten zahlt 3.000 Euro (2. Call bis 31. Dezember 2026), der Bundeszuschuss ist für "
        "2026 abgeschlossen. Bis 15 kW netzwirksamer Leistung reicht der bestehende Hausanschluss ohne zusätzliches "
        "Netzanschlussentgelt.",
    ],
    "kpis": [
        ("15.000 bis 17.000 kWh", "Jahresertrag bei guter Lage*"),
        ("rund 75 m²", "Dachfläche für etwa 35 Module"),
        ("10 bis 15 kWh", "passende Speichergröße*"),
        ("bis zu 85 %", "weniger Stromkosten"),
    ],

    "sections": [
        ("Für wen sich 15 kWp mit Speicher eignen", "fuer-wen", f"""
<p><b>Eine PV-Anlage mit 15 kWp und Speicher ist die passende Größe für ein Haus, das mit Strom heizt und
fährt.</b> Sie erzeugt in Kärnten und der Steiermark bei guter Lage rund 15.000 bis 17.000 kWh im Jahr*,
belegt etwa 75 Quadratmeter Dach und wird meist mit einem Speicher von 10 bis 15 kWh kombiniert. Für einen
Haushalt ohne Wärmepumpe und ohne E-Auto ist sie in der Regel zu groß.</p>
<p>Faustregel: Jahresverbrauch in kWh geteilt durch 1.000 ergibt die Mindestgröße in kWp. Setzen Sie dabei den
künftigen Verbrauch an, nicht die letzte Stromrechnung.</p>
{A.table(
    ["Verbraucher", "Strombedarf pro Jahr*"],
    [
        ["Haushaltsstrom, Familie", "rund 4.000 kWh"],
        ["Wärmepumpe im Einfamilienhaus", "rund 3.000 bis 5.000 kWh"],
        ["E-Auto mit 12.000 km Fahrleistung", "rund 2.000 kWh"],
        ["Summe", "rund 9.000 bis 11.000 kWh"],
        ["Mindestgröße nach Faustregel (÷ 1.000)", "9 bis 11 kWp"],
    ],
    hl_cols=(1,),
)}
<p>Warum dann 15 und nicht 11 kWp? Die Wärmepumpe braucht ihren Strom vor allem von Oktober bis März, wenn die
Module am wenigsten liefern. Eine Anlage mit Reserve deckt auch in Frühjahr und Herbst einen spürbaren Teil des
Heizstroms und lädt das Auto an mehr Tagen mit Sonnenstrom. Weil Gerüst, Anfahrt und Netzanmeldung ohnehin
anfallen, kosten die zusätzlichen Module je kWp weniger als die ersten zehn.</p>
<p>Liegt Ihr Verbrauch deutlich darunter, ist die {a('/photovoltaik-komplettanlage-10-kwp-mit-speicher-und-montage/', 'Komplettanlage mit 10 kWp und Speicher')}
die wirtschaftlichere Wahl. Kommen ein zweites E-Auto, eine Einliegerwohnung oder ein Betrieb dazu, lesen Sie
weiter bei der {a('/pv-anlage-20-kwp-mit-speicher/', 'PV-Anlage mit 20 kWp und Speicher')}. Den Vergleich aller
Größen finden Sie im Ratgeber {a('/pv-anlage-kwp-groessen/', 'PV-Anlage mit 5, 10, 15 oder 20 kWp')}.</p>
<p><small>*Richtwerte. Wärmepumpen-Verbrauch je nach Gebäude, Dämmung und Heizlast; Ertrag bei 1.000 bis 1.150 kWh
je kWp, gute Ausrichtung, keine Verschattung.</small></p>
"""),
        ("Dachfläche, Module und Jahresertrag in Kärnten und der Steiermark", "dach-ertrag", f"""
<p>Mit Modulen um 430 Watt ergeben rund 35 Stück 15 kWp. Jedes kWp braucht etwa 5 Quadratmeter, die Anlage also
rund 75 Quadratmeter freie Fläche, ohne Randabstände, Dachfenster, Kamine und Gauben. Auf vielen
Einfamilienhäusern reicht dafür eine Dachseite nicht, die Module verteilen sich dann auf zwei oder drei Flächen.
Das ist kein Nachteil: Ein Einfamilienhaus in Niederösterreich aus unseren {a('referenzen', 'Referenzen')} hat
18 kWp auf einer Süd-, einer Ost- und einer Westfläche und erzeugt rund 18.000 kWh im Jahr.</p>
<p>Auch Flachdächer eignen sich: Das {a('/referenzen/projekt-stadthaus-in-graz/', 'Stadthaus in Graz')} trägt
18 kWp auf drei Flachdächern, aufgeständert und mit Gewichten gesichert, ohne Bohrung.</p>
<p>In Kärnten und der Steiermark liefert 1 kWp bei guter Lage grob 1.000 bis 1.150 kWh im Jahr. Für 15 kWp sind
das 15.000 bis 17.000 kWh*. Süddächer bringen den höchsten Ertrag, Ost-West-Dächer etwas weniger, dafür Strom am
Morgen und späten Nachmittag, wenn Wärmepumpe und Haushalt laufen. Wie viele
Module tatsächlich auf Ihr Dach passen und ob die Statik die zusätzliche Last trägt, steht im Projektbericht mit
3D-Belegplan und Statikreport. Eine erste Schätzung liefert der {a('solarrechner', 'EBZ-Solarrechner')}.</p>
"""),
        ("Welcher Speicher zu 15 kWp passt", "speicher", f"""
<p>Der Speicher richtet sich nach dem Abend- und Nachtverbrauch, nicht nach der Modulleistung allein. Bewährt
haben sich 1 bis 1,5 kWh Speicher je 1.000 kWh Jahresverbrauch. Bei 9.500 kWh Verbrauch ergibt das rund 10 bis
14 kWh; nach der einfachen 1:1-Regel zur Anlagenleistung wären es 15 kWh. Ein deutlich größerer Speicher wird im
Winter selten voll, ein kleinerer ist an Sommerabenden schnell leer.</p>
{A.table(
    ["Speicher zu 15 kWp*", "Passt, wenn"],
    [
        ["10 kWh", "das E-Auto meist tagsüber zu Hause lädt und der Abendverbrauch moderat ist"],
        ["15 kWh", "Wärmepumpe und E-Auto abends und nachts Strom ziehen, Faustregel 1:1"],
        ["20 kWh", "viel Verbrauch nach Sonnenuntergang anfällt oder Notstrom eine lange Reserve haben soll"],
    ],
)}
<p>Zum Vergleich aus unseren Projekten: Das Stadthaus in Graz kombiniert 18 kWp mit 18 kWh Speicher und einer
11-kW-Wallbox, das Einfamilienhaus in Niederösterreich 18 kWp mit 16 kWh, ein
{a('/referenzen/projekt-pv-wien/', 'Wohnhaus in Wien')} 10,92 kWp mit 20 kWh. Als Richtwert für die
Speicherkapazität gelten 800 bis 1.200 Euro je kWh inklusive Installation*. Moderne Systeme sind modular, Sie
können also mit 10 kWh starten und später Batteriemodule ergänzen.</p>
<h3>Notstrom und E-Auto mitdenken</h3>
<p>Bei Netzausfall versorgt der Speicher die wichtigen Verbraucher weiter, manuell umgeschaltet oder automatisch
über eine Gatewaybox (siehe {a('/notstrom/', 'Notstrom mit Photovoltaik')}). Das E-Auto lädt am besten mittags
direkt aus den Modulen: Mit PV-Überschuss kosten 100 Kilometer rund 1 bis 3 Euro*
({a('/wallbox-foerderung-kosten/', 'Wallbox: Kosten und Förderung')}).</p>
<p><small>*Richtwerte. Die passende Kapazität legen wir nach Ihrem Lastprofil fest; der Preis je kWh hängt von
Hersteller, Kapazität und Installationsaufwand ab.</small></p>
"""),
        ("Was eine 15-kWp-Anlage mit Speicher kostet", "preis", f"""
<p>Für 15 kWp nennen wir bewusst keinen Pauschalpreis. Bei dieser Größe entscheiden Dachflächen, Speichergröße
und Zählerplatz stärker über den Endpreis als bei 10 kWp. Fest stehen die Bausteine, aus denen sich der Preis
ergibt:</p>
{A.table(
    ["Baustein", "Richtwert vor Förderung*"],
    [
        ["10 kWp mit Speicher (EBZ-Richtpreis)", "15.000 bis 22.000 €"],
        ["10 kWp ohne Speicher", "10.000 bis 15.000 €, also 1.000 bis 1.500 € je kWp"],
        ["Speicherkapazität", "800 bis 1.200 € je kWh inklusive Installation"],
        ["Zählerschrank-Erneuerung, falls nötig", "oft über 1.000 €"],
        ["Rechnerische Obergrenze: 15 kWp mit 7,5 bis 15 kWh", "22.500 bis 33.000 €"],
    ],
    hl_cols=(1,),
)}
<p>Die letzte Zeile ist eine Hochrechnung, kein Angebotspreis: Sie nimmt den 10-kWp-Richtpreis mal 1,5, als ob
jedes zusätzliche kWp genauso viel kostete wie die ersten zehn. Das tut es nicht. Gerüst, Anfahrt,
Elektroanschluss und Netzanmeldung fallen nur einmal an, deshalb sinkt der Preis je kWp mit der Größe. Wie stark,
hängt vor allem davon ab, ob die Module auf eine oder mehrere Dachflächen kommen und ob der Zählerplatz erneuert
werden muss. Ihren verbindlichen Preis erhalten Sie nach der Besichtigung im Festpreisangebot. Die allgemeine
Preisübersicht steht im Ratgeber {a('/kosten-einer-solaranlage/', 'Kosten einer Solaranlage')}.</p>
<p><small>*Richtwerte inklusive Montage und 20 Prozent Umsatzsteuer, vor Förderung, Stand Dezember 2026. Die
Obergrenze ist eine lineare Hochrechnung des freigegebenen 10-kWp-Richtpreises.</small></p>
<h3>Finanzierung: Rate statt Einmalzahlung</h3>
<p>Mit der {a('finanzierung', 'EBZ-Finanzierung')} zahlen Sie ab 147 Euro im Monat inklusive Speicher*, ohne
Anzahlung. Die Anlage gehört Ihnen ab dem ersten Tag, die volle Förderung bleibt bei Ihnen, die Prüfung läuft
digital in Minuten und ohne Grundbucheintrag. Die Kärntner Landespauschale können Sie per kostenloser
Sondertilgung einsetzen. Für 15 kWp liegt die Rate höher als im Einstiegsbeispiel; sie steht mit Laufzeit und
Gesamtkosten in Ihrem Angebot.</p>
<p><small>*Beispielkondition. Im repräsentativen Beispiel unseres Finanzierungspartners (10 kWp mit 10-kWh-Speicher,
Stand September 2026) sind es ab 164 Euro über 300 Monate. Die Rate hängt von Anlagenpreis, Laufzeit und
Bonität ab.</small></p>
{A.cta("Fixangebot für Ihre 15-kWp-Anlage",
       "Wir prüfen Dach, Zählerplatz und Verbrauch vor Ort und legen Ihnen ein Festpreisangebot mit Projektbericht, "
       "3D-Belegplan und Statikreport vor, auf Wunsch mit Finanzierungsrate.",
       primary=("kontakt", "Fixangebot anfragen"), secondary=("finanzierung", "Finanzierung ansehen"))}
"""),
        ("Eigenverbrauch und Ersparnis: ein Rechenbeispiel", "ersparnis", f"""
<p>Bei 15 kWp fließt ein großer Teil des Sommerstroms ins Netz. Der Gewinn entsteht aber vor allem mit jeder
Kilowattstunde, die Sie nicht mehr kaufen. Eingespeister Strom bringt
den OeMAG-Marktpreis, der monatlich schwankt: im Juli 2026 waren es 6,146 Cent je kWh, im Oktober 2026
14,874 Cent (siehe {a('/oemag-einspeisetarif/', 'OeMAG-Einspeisetarif')}).</p>
{A.table(
    ["Position", "Rechenwert*"],
    [
        ["Jahresertrag 15 kWp", "16.000 kWh"],
        ["Verbrauch: Haushalt 4.000, Wärmepumpe 3.500, E-Auto 2.000 kWh", "9.500 kWh"],
        ["Davon aus PV und 15-kWh-Speicher gedeckt", "6.000 kWh (rund 63 % des Verbrauchs)"],
        ["Ins Netz eingespeist", "10.000 kWh"],
        ["Gesparter Netzbezug zu 30 Cent je kWh", "1.800 €"],
        ["Einspeiseerlös zu 6,146 bis 14,874 Cent", "rund 615 bis 1.487 €"],
        ["Nutzen pro Jahr", "rund 2.415 bis 3.287 €"],
    ],
    hl_cols=(1,),
)}
<p>Mehr holt ein {a('ems', 'Energiemanagementsystem')} heraus: Es startet Wärmepumpe und Wallbox, wenn die Sonne
scheint, eine Wärmepumpe mit SG-Ready-Schnittstelle heizt den Pufferspeicher mittags auf Vorrat (siehe
{a('/photovoltaik-fuer-waermepumpe/', 'Photovoltaik für die Wärmepumpe')}).</p>
<p>Zur Einordnung zwei Projekte ähnlicher Größe: Das Stadthaus in Graz (18 kWp, 18 kWh, Wallbox) spart rund
5.000 Euro im Jahr und hat sich nach etwa 4 Jahren amortisiert*, das Einfamilienhaus in Niederösterreich (18 kWp,
16 kWh) spart rund 4.400 Euro und amortisiert sich nach etwa 5,2 Jahren*. In EBZ-Projekten mit hohem Eigenverbrauch
liegt die Amortisation typischerweise bei 4 bis 6 Jahren, die Stromkosten sinken um bis zu 85 Prozent.</p>
<p><small>*Beispielrechnung mit Annahmen, Stand Dezember 2026: Ertrag in der Mitte der Spanne, Eigenverbrauch
geschätzt, Netzstrom 30 Cent je kWh brutto, Einspeisung zum OeMAG-Marktpreis Juli bzw. Oktober 2026, ohne
Preissteigerung und Betriebskosten. Referenzwerte laut Projektdaten der jeweiligen Anlage.</small></p>
"""),
        ("Förderung für 15 kWp mit Speicher (Stand Dezember 2026)", "foerderung", f"""
<p>Die frühere Kategoriegrenze des Bundes bei 10 kWp spielt derzeit keine Rolle: Der EAG-Investitionszuschuss ist
für 2026 abgeschlossen, der letzte Call lief vom 8. bis 22. Oktober 2026. Wer 15 statt 10 kWp baut, verliert
dadurch heute keine Förderung. Was aktuell zählt:</p>
{A.table(
    ["Förderung", "Betrag", "Stand und Bedingung"],
    [
        ["Land Kärnten: PV ab 5 kWp mit neuem Speicher ab 5 kWh", "3.000 € pauschal",
         "2. Call bis 31. Dezember 2026, Antrag nach Fertigstellung, höchstens 50 % der Baukosten; ob 2027 ein neuer Call kommt, ist offen"],
        ["Land Steiermark", "derzeit keine PV-Landesförderung", "manche Gemeinden zahlen einen eigenen Zuschuss"],
        ["Bund: Systemförderung 2027", "Höhe offen", "laut BMWET geplant für Speicher mit intelligenter Steuerung, nicht beschlossen"],
        ["Klimafonds: Energiemanagement für Haushalte", "50 %, bis 600 €", "Registrierung vor der Rechnung, bis 15. April 2027"],
        ["Bund: Kesseltausch mit Wärmepumpe", "5.000 € Pauschale", "Ersatz einer fossilen Heizung, Registrierung bis 31. Dezember 2026 oder Budgetende"],
        ["Land Kärnten: Wärmepumpe", "3.000 € Pauschale", "Budget klären wir vor dem Angebot"],
    ],
    hl_cols=(1,),
)}
{A.box("Projekte mit intelligentem Speicher, die ab 1. November 2026 in Betrieb gehen bzw. abgerechnet werden, sollen "
       "laut BMWET 2027 im neuen System beantragbar sein, mit Antrag nach Installation und Rechnung. Beschlossen ist das "
       "nicht. Wer jetzt baut, plant deshalb sinnvoll mit Speicher und Energiemanagement.", label="Ausblick:")}
<p>Den Kesseltausch gibt es nur, wenn die Wärmepumpe eine fossile Heizung ersetzt und kein Fernwärmeanschluss
möglich ist. Details in den Ratgebern {a('foerderung_kaernten', 'Photovoltaik-Förderung Kärnten')},
{a('foerderung_steiermark', 'Photovoltaik-Förderung Steiermark')} und
{a('/waermepumpenfoerderung-in-oesterreich/', 'Wärmepumpenförderung in Österreich')}.</p>
"""),
        ("Netzanschluss: Was bei 15 kWp gilt", "netzanschluss", f"""
<p>15 kWp ist auch beim Netzanschluss eine günstige Größe. Maßgeblich ist dabei nicht die Modulleistung, sondern die
<b>netzwirksame Leistung</b>: das, was am Anschlusspunkt höchstens ins Netz fließen kann. Sie hängt vom
Wechselrichter und von der vereinbarten Einspeisegrenze ab. Seit dem Elektrizitätswirtschaftsgesetz (ElWG) gelten
dafür klare Schwellen:</p>
{A.table(
    ["Regel im ElWG", "Bedeutung für 15 kWp"],
    [
        ["Vereinfachter Netzanschluss bis 20 kW (§ 96)", "Anzeige beim Netzbetreiber genügt, er muss binnen 4 Wochen reagieren"],
        ["PV bis 15 kW über einen bestehenden Bezugsanschluss (§ 96 Abs. 5)",
         "kein zusätzliches Netzanschlussentgelt, Einspeiserecht bis zur vereinbarten Bezugsleistung, höchstens 15 kW"],
        ["Spitzenkappung (§ 101)", "Begrenzung möglich, aber nie unter 70 % der Modulleistung, bei 15 kWp also mindestens 10,5 kW"],
        ["Steuerbarkeit ab 3,68 kW (§ 76)", "seit 1. Juni 2026 Pflicht für neue Anlagen, die Kosten trägt der Betreiber"],
        ["Versorgungsinfrastrukturbeitrag ab 2027 (§ 75a)", "betrifft erst Einspeiser über 20 kW netzwirksamer Leistung"],
    ],
    hl_cols=(1,),
)}
<p>Die Spitzenkappung kostet in der Praxis kaum Ertrag: Laut Wirtschaftsministerium würde selbst bei einer
Südanlage, die alles einspeist, weniger als 1 von 100 kWh abgeregelt; eine Ost-West-Anlage überschreitet die
70-Prozent-Marke nur in einer einzigen Stunde im Jahr. Wärmepumpe, Wallbox und Speicher hinter dem Zähler nutzen
ohnehin die volle Leistung. Mit PV-Anlage, Speicher oder Wärmepumpe können Sie der Viertelstundenmessung am Smart
Meter nicht widersprechen. Alle Regeln erklärt der Ratgeber {a('/elwg-beschluss-oesterreich/', 'ElWG 2026')}.</p>
<p>Steuerlich gilt für Privatpersonen: Einnahmen aus bis zu 12.500 kWh Einspeisung pro Jahr sind
einkommensteuerfrei, sofern die Anlage höchstens 35 kWp hat. Das Rechenbeispiel oben mit 10.000 kWh liegt darunter.
Details im Ratgeber {a('/einspeisetarif-fuer-photovoltaik/', 'Einspeisetarif für Photovoltaik')}.</p>
"""),
        ("Lieferumfang und Ablauf", "lieferumfang-ablauf", f"""
<p>Sie bekommen die Anlage schlüsselfertig, jede Position steht einzeln im Festpreisangebot:</p>
{A.table(
    ["Leistung", "Was dazugehört"],
    [
        ["Planung", "Termin vor Ort, Verbrauchsanalyse mit Wärmepumpe und E-Auto, Projektbericht mit 3D-Belegplan und Statikreport"],
        ["Module", "rund 35 Glas-Glas-Module, aufgeteilt auf die passenden Dachflächen"],
        ["Wechselrichter und Speicher", "Hybrid-System, zum Beispiel " + a('sigenergy', 'Sigenergy') + ", Speicher 10 bis 15 kWh, modular erweiterbar"],
        ["Unterkonstruktion", "passend zu Ziegel, Blechfalz, Trapezblech oder Flachdach, inklusive Gerüst"],
        ["Elektrik", "Anschluss, Prüfung des Zählerplatzes, Einrichtung zur Steuerbarkeit, Notstrom auf Wunsch"],
        ["Netz und Förderung", "Anzeige beim Netzbetreiber, Fertigstellungsmeldung, Landes- und EMS-Förderung"],
        ["Übergabe", "Inbetriebnahme, App-Monitoring, Einweisung und Dokumentation"],
    ],
)}
{A.steps([
    ("Erstgespräch und Besichtigung", "Stromrechnung, Pläne für Wärmepumpe und E-Auto, dann Dach, Statik und Zählerplatz vor Ort."),
    ("Festpreisangebot", "Mit Projektbericht, 3D-Belegplan und Statikreport, Speichergröße und Förderübersicht für Ihren Standort."),
    ("Netzbetreiber", "Wir zeigen die Anlage beim Netzbetreiber an und klären die vereinbarte Einspeiseleistung."),
    ("Montage", "Zertifizierte Fachkräfte montieren in der Regel in 2 bis 4 Tagen, je nach Zahl der Dachflächen. "
     "Zum Vergleich: Die 25-kWp-Anlage in Krumpendorf war nach 4 Tagen in Betrieb."),
    ("Inbetriebnahme", "Zählertausch durch den Netzbetreiber, Einrichtung der App, Antrag auf die Landesförderung."),
])}
{A.cta("15 kWp für Wärmepumpe und E-Auto planen",
       "Ein fester Ansprechpartner von der Planung bis zur Übergabe, Montage durch zertifizierte Fachkräfte in Kärnten "
       "und der Steiermark, Förderabwicklung inklusive.",
       primary=("kontakt", "Fixangebot anfragen"), secondary=("photovoltaik", "Zur Photovoltaik-Leistungsseite"))}
"""),
        ("Fazit: 15 kWp, wenn Heizung und Auto am Strom hängen", "fazit", f"""
<p>15 kWp mit 10 bis 15 kWh Speicher sind die Größe für das elektrifizierte Einfamilienhaus: rund
75 Quadratmeter Dach, 15.000 bis 17.000 kWh Ertrag* und Reserve für Wärmepumpe und E-Auto auch außerhalb des
Sommers. Je kWp kostet die Anlage weniger als eine mit 10 kWp, und bis 15 kW netzwirksamer Leistung bleibt der
Netzanschluss im einfachsten Verfahren.</p>
"""),
    ],

    "partner": {
        "h2": "15 kWp mit Speicher vom Fachbetrieb aus Villach",
        "toc": "Ihr Partner: EBZ Energie",
        "text": ("EBZ Energie plant Photovoltaik, Speicher, Wärmepumpe und Wallbox als ein System, mit über 300 "
                 "dokumentierten Projekten in 6 Bundesländern und Montage durch zertifizierte Fachkräfte in Kärnten und "
                 "der Steiermark. Sie haben einen festen Ansprechpartner von der Planung bis zur Übergabe."),
        "grid": [
            ("Auslegung nach Verbrauch", "Wärmepumpe und E-Auto gerechnet, bevor die Modulzahl feststeht."),
            ("Projektbericht", "3D-Belegplan und Statikreport vor der Entscheidung."),
            ("Netz und Förderung", "Anzeige beim Netzbetreiber, Landes- und EMS-Förderung aus einer Hand."),
            ("Garantie", "Bis zu 30 Jahre Leistungsgarantie, mindestens 10 Jahre Produktgarantie."),
        ],
    },

    "faq": [
        ("Was kostet eine PV-Anlage mit 15 kWp und Speicher?",
         "Einen Pauschalpreis nennen wir nicht, weil Dachflächen, Speichergröße und Zählerplatz bei dieser Größe stark "
         "mitspielen. Freigegeben ist der Richtpreis für 10 kWp mit Speicher: 15.000 bis 22.000 Euro vor Förderung. "
         "Linear hochgerechnet ergibt das für 15 kWp eine Obergrenze von 22.500 bis 33.000 Euro*, tatsächlich sinkt der "
         "Preis je kWp mit der Größe."),
        ("Wie viel Strom erzeugt eine 15-kWp-Anlage pro Jahr?",
         "In Kärnten und der Steiermark bei guter Ausrichtung rund 15.000 bis 17.000 kWh, gerechnet mit 1.000 bis "
         "1.150 kWh je kWp. Ost-West-Dächer liefern etwas weniger, dafür gleichmäßiger über den Tag."),
        ("Wie viel Dachfläche braucht eine 15-kWp-Anlage?",
         "Rund 75 Quadratmeter für etwa 35 Module mit 430 Watt, ohne Randabstände, Dachfenster und Kamine. Reicht eine "
         "Dachseite nicht, verteilen wir die Module auf zwei oder drei Flächen."),
        ("Welcher Speicher passt zu einer 15-kWp-Anlage?",
         "Üblich sind 10 bis 15 kWh. Die Faustregel lautet 1 bis 1,5 kWh je 1.000 kWh Jahresverbrauch; bei 9.500 kWh mit "
         "Wärmepumpe und E-Auto sind das rund 10 bis 14 kWh. Wer viel abends verbraucht oder Notstrom mit langer Reserve "
         "möchte, wählt 20 kWh."),
        ("Reichen 15 kWp für Wärmepumpe und E-Auto?",
         "Für ein Einfamilienhaus mit rund 9.000 bis 11.000 kWh Gesamtverbrauch ja. Im Winter deckt keine Anlage die "
         "Wärmepumpe vollständig, im Frühjahr und Herbst liefern 15 kWp aber deutlich mehr als 10 kWp."),
        ("Welche Förderung gibt es für 15 kWp mit Speicher?",
         "In Kärnten 3.000 Euro Landespauschale für PV ab 5 kWp mit neuem Speicher ab 5 kWh, unabhängig von der Größe "
         "(2. Call bis 31. Dezember 2026). Der Bundeszuschuss ist für 2026 abgeschlossen, ab 2027 ist laut BMWET eine "
         "Systemförderung geplant. Für das Energiemanagement gibt es bis zu 600 Euro vom Klimafonds."),
        ("Brauche ich für 15 kWp einen neuen Netzanschluss?",
         "Meist nicht. Photovoltaikanlagen bis 15 kW netzwirksamer Leistung werden über den bestehenden Bezugsanschluss "
         "ohne zusätzliches Netzanschlussentgelt angeschlossen, eingespeist werden darf bis zur vereinbarten "
         "Bezugsleistung. Die Anzeige beim Netzbetreiber übernehmen wir."),
        ("Kann ich die 15-kWp-Anlage finanzieren?",
         "Ja. Die EBZ-Finanzierung startet ab 147 Euro im Monat inklusive Speicher*, ohne Anzahlung und ohne "
         "Grundbucheintrag. Die Anlage gehört Ihnen ab dem ersten Tag; für 15 kWp liegt die Rate höher und steht mit "
         "Laufzeit und Gesamtkosten im Angebot."),
    ],

    "author_note": ("Mario Zintl führt die EBZ Energie GmbH in Villach. EBZ Energie plant Anlagen mit Wärmepumpe und "
                    "E-Auto als Gesamtsystem; Größen und Referenzwerte stammen aus über 300 dokumentierten Projekten. "
                    "Preise sind Richtwerte bzw. Hochrechnungen, Stand Dezember 2026. Keine Rechts- oder "
                    "Steuerberatung, maßgeblich sind die Bedingungen der Förderstellen und Ihres Netzbetreibers."),
    "sources": [
        ("ElWG § 96 Vereinfachter Netzanschluss", "https://www.jusline.at/gesetz/elwg/paragraf/96"),
        ("ElWG § 101 Spitzenkappung", "https://www.jusline.at/gesetz/elwg/paragraf/101"),
        ("BMWET: ElWG-Factsheet Spitzenkappung",
         "https://www.bmwet.gv.at/dam/jcr:260fda60-c745-4861-bdcb-1c1223a4af58/ElWG-Factsheets_Spitzenkappung_final%20final.pdf"),
        ("EAG-Abwicklungsstelle: Investitionszuschuss Photovoltaik und Speicher",
         "https://www.eag-abwicklungsstelle.at/wissen/investitionszuschuss-photovoltaik-und-speicher/"),
        ("OeMAG: Marktpreis", "https://www.oem-ag.at/de/marktpreis/"),
        ("Klimafonds: Energiemanagement für Haushalte 2026",
         "https://www.klimafonds.gv.at/foerderung/energiemanagement-haushalte-2026/"),
        ("Sanierungsoffensive: Kesseltausch Neuauflage Ein-/Zweifamilienhaus oder Reihenhaus",
         "https://www.sanierungsoffensive.gv.at/kesseltausch/neuauflage-ein-/zweifamilienhaus-oder-reihenhaus"),
    ],
    "related": [
        ("/pv-anlage-20-kwp-mit-speicher/", "PV-Anlage 20 kWp mit Speicher"),
        ("/photovoltaik-komplettanlage-10-kwp-mit-speicher-und-montage/", "Komplettanlage 10 kWp mit Speicher"),
        ("/pv-anlage-kwp-groessen/", "PV-Anlage: 5, 10, 15 oder 20 kWp?"),
        ("/photovoltaik-fuer-waermepumpe/", "Photovoltaik für die Wärmepumpe"),
    ],
    "cta": {
        "h3": "Fixangebot für 15 kWp",
        "text": "Projektbericht mit 3D-Belegplan und Statikreport, passende Speichergröße und Förderübersicht. Kostenlos.",
        "primary": ("kontakt", "Fixangebot anfragen"),
    },
    "final_h2": "Ihre 15-kWp-Anlage aus einer Hand",
    "final_text": ("Kostenlose Erstberatung, ehrliche Zahlen und ein fester Ansprechpartner aus Villach, der Planung, "
                   "Montage und Förderabwicklung übernimmt."),
}
