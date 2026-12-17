"""Ratgeber: PV-Anlage mit 20 kWp und Speicher (Kaufseite, großer Verbrauch, Betrieb, Mehrparteienhaus).

Neuer Artikel (kein WordPress-Vorgänger), erstellt 2026-12-15 nach dem Vorbild der
10-kWp-Komplettanlage, eigene Texte und eigene Schwerpunkte gegenüber /pv-anlage-15-kwp-mit-speicher/:
Netzanschluss über 15 und 20 kW, Eigenverbrauchsquote vs. Autarkie, Verkauf und Teilen des Überschusses,
Gewerbe und Landwirtschaft, Ausblick 30 kWp.
Ziel-Keywords (Google Ads, Österreich): "pv anlage 20 kwp mit speicher" 50/Monat (März 110),
"20 kwp pv anlage kosten" 10, "pv anlage 30 kwp" 30 (nur Ausblick).

Faktenbasis (alles aus dem Repo, Stand Dezember 2026):
  - Module, Dachfläche, Ertrag je kWp: pv_anlage_kwp_groessen.py (20 kWp: rund 47 Module, 100 m², 20.000 bis
    23.000 kWh)
  - Preise: nur der freigegebene Richtpreis 10 kWp mit Speicher 15.000 bis 22.000 EUR; für 20 kWp KEIN Festwert
    (Docstring-Regel in pv_anlage_kwp_groessen.py), nur lineare Hochrechnung als rechnerische Obergrenze mit *.
  - Netzanschluss: ElWG §§ 75a, 76, 96, 101 laut elwg_beschluss_oesterreich.py; § 96 Abs. 5 und 6 am 17.12.2026
    auf jusline.at selbst nachgelesen (netzwirksame Leistung, 15 kW am bestehenden Bezugsanschluss, darüber
    Netzanschlussentgelt nur für die Leistung über 15 kW, um 85 % reduziert, Einspeiserecht bis 70 % der
    vereinbarten Bezugsleistung). Abregelverlust bei 75 % Einspeisegrenze: Ableitung aus dem BMWET-Factsheet
    (unter 1 von 100 kWh schon bei 70 %).
  - Überschuss: OeMAG Juli/Oktober 2026, EBZ_EG (9,90 ct Vergütung, 1,40 ct Servicegebühr), Energiegemeinschaften
    nach ElWG laut _fakten_2026-10.md (Rabatt bis Ende 2026 nur lokale/regionale EEG, Übergangsphase, BEG ohne
    Rabatt außerhalb des Nahbereichs), Steuerfreiheit 12.500 kWh bis 35 kWp (einspeisetarif_fuer_photovoltaik.py)
  - Betriebe: Vorsteuer abziehbar, Eigenverbrauch 70 % und mehr (pv_gewerbe.py), Kärnten betriebliche Schiene bis
    200 EUR/kWp (photovoltaik_foerderung_kaernten.py, Stand 2026), EMS Betriebe 30 % bis 20.000 EUR (Faktenliste)
  - Referenzen laut build/pages/referenz_projekte.py: Krumpendorf 25 kWp/25 kWh (4 Tage), Gewerbe OÖ 40 kWp/40 kWh
    (40.000 kWh, 13.500 EUR/Jahr), Landwirtschaft Burgenland 13 kWp/27 kWh, Graz 18 kWp, Niederösterreich 18 kWp.
Rechenbeispiel: eigene Annahmen (13.000 kWh Verbrauch, 8.500 kWh Eigenverbrauch, 30 ct Netzstrom), mit *.
Hero: Referenzbild Krumpendorf, Alt-Text nennt die Projektdaten (25 kWp, 25 kWh).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

import article as A
from common import a, EBZ_EG

ARTICLE = {
    "slug": "pv-anlage-20-kwp-mit-speicher",
    "path": "/pv-anlage-20-kwp-mit-speicher/",
    "cluster": "Photovoltaik",
    "title": "PV-Anlage 20 kWp mit Speicher: Kosten, Netz, Ertrag | EBZ",
    "description": ("PV-Anlage mit 20 kWp und Speicher: 20.000 bis 23.000 kWh im Jahr auf rund 100 m² Dach. "
                    "Kosten, Netzanschluss bis 15 und 20 kW, Überschuss verkaufen oder teilen."),
    "eyebrow": "Photovoltaik · 20 kWp mit Speicher",
    "crumb_label": "PV-Anlage 20 kWp",
    "h1": "PV-Anlage mit 20 kWp und Speicher: Kosten, Netzanschluss und was mit dem Überschuss passiert",
    "lead": ("Eine 20-kWp-Anlage liefert in Kärnten und der Steiermark rund 20.000 bis 23.000 Kilowattstunden im "
             "Jahr, deutlich mehr, als ein Einfamilienhaus selbst nutzt. Sie lohnt sich bei großem Verbrauch, in "
             "Landwirtschaft und Betrieb oder im Mehrparteienhaus, wenn Netzanschluss und Überschuss von Anfang an "
             "mitgeplant werden."),
    "chips": [
        "Ertrag: <b>20.000 bis 23.000 kWh</b> pro Jahr*",
        "Dach: <b>rund 100 m²</b> für etwa 47 Module",
        "Netz: <b>bis 15 kW</b> ohne zusätzliches Anschlussentgelt",
        "Speicher: <b>15 bis 25 kWh</b> typisch*",
    ],
    "date_published": "2026-12-15",
    "date_modified": "2026-12-15",
    "hero_img": "ref_krumpendorf",
    "hero_alt": ("Photovoltaikanlage mit 25 kWp und 25-kWh-Speicher auf dem Dach eines Mehrparteienhauses in "
                 "Krumpendorf am Wörthersee"),

    "tldr": [
        "20 kWp bestehen aus rund 47 Modulen auf etwa 100 Quadratmetern und erzeugen bei guter Lage 20.000 bis "
        "23.000 kWh im Jahr*. Sinnvoll ab rund 12.000 kWh Verbrauch: Wärmepumpe plus zwei E-Autos, Einliegerwohnung, "
        "Hof, Betrieb oder Mehrparteienhaus.",
        "Preis: Für 20 kWp gibt es keinen Pauschalpreis. Hochgerechnet aus dem 10-kWp-Richtpreis (15.000 bis "
        "22.000 Euro mit Speicher) liegt die Obergrenze bei 30.000 bis 44.000 Euro*, der Preis je kWp sinkt aber mit "
        "der Größe.",
        "Netz: Bis 15 kW netzwirksamer Leistung reicht der bestehende Hausanschluss ohne zusätzliches "
        "Netzanschlussentgelt, bis 20 kW genügt eine Anzeige. Über 20 kW fällt ab 2027 ein Beitrag von höchstens "
        "0,05 Cent je eingespeister kWh an.",
        "Die Eigenverbrauchsquote sinkt bei 20 kWp auf rund 40 Prozent*, das ist normal. Den Überschuss verkaufen Sie "
        f"zum OeMAG-Marktpreis, an die EBZ-Energiegemeinschaft ({EBZ_EG['einsp_str']} Cent netto) oder teilen ihn im Haus.",
        "Förderung Stand Dezember 2026: Kärnten 3.000 Euro pauschal für Private (2. Call bis 31. Dezember 2026), "
        "für Betriebe eine eigene Schiene; Steiermark derzeit keine PV-Landesförderung, Bund ab 2027 laut BMWET geplant.",
    ],
    "kpis": [
        ("20.000 bis 23.000 kWh", "Jahresertrag bei guter Lage*"),
        ("rund 100 m²", "Dachfläche für etwa 47 Module"),
        ("15 kW", "Grenze für den Anschluss ohne Zusatzentgelt"),
        ("12.500 kWh", "steuerfreie Einspeisung für Private"),
    ],

    "sections": [
        ("Für wen sich eine 20-kWp-Anlage lohnt", "fuer-wen", f"""
<p><b>Eine PV-Anlage mit 20 kWp und Speicher lohnt sich, wenn rund 12.000 kWh oder mehr Strom im Jahr verbraucht
werden oder der Überschuss gezielt weitergegeben wird.</b> Sie erzeugt in Kärnten und der Steiermark bei guter
Lage 20.000 bis 23.000 kWh*, braucht rund 100 Quadratmeter Dach und wird meist mit 15 bis 25 kWh Speicher
kombiniert. Für ein Einfamilienhaus mit einem E-Auto reicht in der Regel die
{a('/pv-anlage-15-kwp-mit-speicher/', 'PV-Anlage mit 15 kWp und Speicher')}.</p>
{A.table(
    ["Situation", "Warum 20 kWp passen", "Worauf es ankommt"],
    [
        ["Haus mit Wärmepumpe und zwei E-Autos", "Verbrauch rund 12.000 bis 14.000 kWh*", "Speicher und Energiemanagement für Abend und Winter"],
        ["Haus mit Einliegerwohnung", "zwei Haushalte unter einem Dach", "gleicher Zähler oder Aufteilung über eine Gemeinschaftsanlage"],
        ["Landwirtschaft", "Kühlung, Lüftung, Pumpen laufen tagsüber", "Notstrom, große Dachflächen, betriebliche Förderung"],
        ["Kleiner Betrieb", "Verbrauch fällt zur Sonnenzeit an", "hoher Eigenverbrauch auch ohne großen Speicher"],
        ["Mehrparteienhaus", "mehrere Wohnungen nutzen eine Anlage", "Aufteilung des Stroms im Haus"],
    ],
)}
<p>Ein Beispiel aus unseren Projekten ist das
{a('/referenzen/projekt-mehrparteienhaus-krumpendorf/', 'Mehrparteienhaus in Krumpendorf')}: 25 kWp in Ost-West-Lage
mit 25 kWh Speicher und Notstrom, montiert und in Betrieb genommen in vier Tagen. Wie Sie die passende Größe
grundsätzlich bestimmen, steht im Ratgeber {a('/pv-anlage-kwp-groessen/', 'PV-Anlage mit 5, 10, 15 oder 20 kWp')}.</p>
<p><small>*Richtwerte: Ertrag mit 1.000 bis 1.150 kWh je kWp bei guter Ausrichtung; Verbrauch mit rund 5.000 kWh
Haushalt, 3.000 bis 5.000 kWh Wärmepumpe und je rund 2.000 kWh pro E-Auto bei 12.000 km.</small></p>
"""),
        ("Dach, Module und Ertrag bei 20 kWp", "dach-ertrag", f"""
<p>Rund 47 Module mit 430 Watt ergeben 20 kWp und belegen etwa 100 Quadratmeter, ohne Randabstände und
Dachaufbauten. Auf Wohnhäusern sind das meist zwei oder drei Dachflächen, auf Höfen und Betrieben oft ein Stall-
oder Hallendach. Mehrere Ausrichtungen flachen die Mittagsspitze ab und bringen mehr Strom in die Morgen- und
Abendstunden.</p>
<p>Zwei Projekte zeigen, was auf mehreren Flächen möglich ist: Das
{a('/referenzen/projekt-bitumendach-in-niederoesterreich/', 'Einfamilienhaus in Niederösterreich')} hat 18 kWp auf
Süd, Ost und West und erzeugt rund 18.000 kWh im Jahr, das
{a('/referenzen/projekt-stadthaus-in-graz/', 'Stadthaus in Graz')} 18 kWp auf drei Flachdächern mit rund
20.000 kWh. Auf Trapezblech werden die Module auf die Sicken geklemmt, auf Flachdächern ballastiert. Ob Sparren
oder Hallenkonstruktion 100 Quadratmeter Module tragen, klärt der Projektbericht mit 3D-Belegplan und Statikreport
vor dem Angebot.</p>
"""),
        ("Was kostet eine 20-kWp-Anlage mit Speicher?", "kosten", f"""
<p>Einen Pauschalpreis für 20 kWp nennen wir nicht. Bei dieser Größe hängt der Endpreis an Faktoren, die bei
10 kWp kaum ins Gewicht fallen: Zahl der Dachflächen, Leitungswege zwischen Dach, Technikraum und Zählerplatz,
Zustand des Zählerschranks und die Einspeiseleistung, die der Netzbetreiber zusagt. Die Rechnung lässt sich aber
eingrenzen:</p>
{A.table(
    ["Rechenschritt", "Wert*"],
    [
        ["Freigegebener Richtpreis 10 kWp mit 5 bis 10 kWh Speicher", "15.000 bis 22.000 €"],
        ["Mal 2, als ob jedes kWp gleich viel kostete", "30.000 bis 44.000 €"],
        ["Darin enthalten: Speicher 10 bis 20 kWh", "Richtwert 800 bis 1.200 € je kWh"],
        ["Tatsächlicher Preis je kWp", "niedriger, weil Gerüst, Anfahrt, Elektroanschluss und Anmeldung nur einmal anfallen"],
    ],
    hl_cols=(1,),
)}
<p>Die 30.000 bis 44.000 Euro sind damit eine Obergrenze, kein Angebotspreis. Wie weit Ihr Festpreis darunter
liegt, entscheidet sich bei der Besichtigung. Für Betriebe gilt zusätzlich: Die Anlage ist Betriebsvermögen, die
Vorsteuer ist abziehbar, die Preise rechnen sich also netto. Alle Kostenbausteine erklärt der Ratgeber
{a('/kosten-einer-solaranlage/', 'Kosten einer Solaranlage')}.</p>
<p>Finanzieren lässt sich auch die große Anlage: Die {a('finanzierung', 'EBZ-Finanzierung')} startet ab 147 Euro im
Monat inklusive Speicher*, ohne Anzahlung und ohne Grundbucheintrag, die Anlage gehört ab dem ersten Tag Ihnen.
Bei 20 kWp liegt die Rate entsprechend höher; Laufzeit und Gesamtkosten stehen im Angebot.</p>
<p><small>*Richtwerte inklusive Montage und 20 Prozent Umsatzsteuer, vor Förderung, Stand Dezember 2026. Obergrenze
als lineare Hochrechnung des 10-kWp-Richtpreises. Finanzierung: Beispielkondition, im repräsentativen Beispiel des
Finanzierungspartners (10 kWp mit 10 kWh) ab 164 Euro über 300 Monate.</small></p>
{A.cta("Festpreis für 20 kWp statt Hochrechnung",
       "Wir prüfen Dachflächen, Statik, Leitungswege und Zählerplatz vor Ort und klären die Einspeiseleistung mit dem "
       "Netzbetreiber. Sie erhalten ein Fixangebot mit Projektbericht, 3D-Belegplan und Statikreport.",
       primary=("kontakt", "Fixangebot anfragen"), secondary=("finanzierung", "Finanzierung ansehen"))}
"""),
        ("Eigenverbrauchsquote und Autarkie: ein Rechenbeispiel", "eigenverbrauch", f"""
<p>Bei großen Anlagen werden zwei Kennzahlen oft verwechselt. Die <b>Eigenverbrauchsquote</b> sagt, welcher Anteil
des erzeugten Stroms im Haus bleibt. Der <b>Autarkiegrad</b> sagt, welcher Anteil des Verbrauchs aus der eigenen
Anlage kommt. Je größer die Anlage, desto höher die Autarkie und desto niedriger die Eigenverbrauchsquote. Eine
Quote von 40 Prozent ist bei 20 kWp kein schlechter Wert, sondern die Folge davon, dass im Sommer mehr Strom
entsteht, als irgendein Haushalt braucht.</p>
{A.table(
    ["Position", "Rechenwert*"],
    [
        ["Jahresertrag 20 kWp", "21.000 kWh"],
        ["Verbrauch: Haushalt 5.000, Wärmepumpe 4.000, zwei E-Autos 4.000 kWh", "13.000 kWh"],
        ["Aus PV und 20-kWh-Speicher selbst genutzt", "8.500 kWh"],
        ["Eigenverbrauchsquote / Autarkiegrad", "rund 40 % / rund 65 %"],
        ["Eingespeist", "12.500 kWh"],
        ["Gesparter Netzbezug zu 30 Cent je kWh", "2.550 €"],
        ["Einspeiseerlös zum OeMAG-Marktpreis (6,146 bis 14,874 Cent)", "rund 768 bis 1.859 €"],
        ["Nutzen pro Jahr", "rund 3.318 bis 4.409 €"],
    ],
    hl_cols=(1,),
)}
<p>Die gesparten Kilowattstunden bringen also mehr als die eingespeisten, obwohl weniger davon anfallen. Darum
lohnt es sich, den Eigenverbrauch zu steuern: Ein {a('ems', 'Energiemanagementsystem')} startet Wärmepumpe und
Wallboxen bevorzugt mittags, der Speicher übernimmt den Abend. In Betrieben mit Tagesverbrauch sind
Eigenverbrauchsquoten von 70 Prozent und mehr auch ohne großen Speicher erreichbar*. Zum Vergleich aus der Praxis:
Die 40-kWp-Anlage eines {a('/referenzen/projekt-gewerbe-oberoesterreich/', 'Gewerbebetriebs in Oberösterreich')}
mit 40 kWh Speicher erzeugt rund 40.000 kWh und spart rund 13.500 Euro im Jahr*.</p>
<p><small>*Beispielrechnung mit Annahmen, Stand Dezember 2026: Ertrag in der Mitte der Spanne, Eigenverbrauch
geschätzt, Netzstrom 30 Cent je kWh brutto, OeMAG-Marktpreis Juli bzw. Oktober 2026, ohne Preissteigerung und
Betriebskosten. Betriebswerte und Referenz laut Projektdaten.</small></p>
"""),
        ("Netzanschluss bei 20 kWp: die Schwellen 15 und 20 kW", "netzanschluss", f"""
<p>Bei 20 kWp entscheidet der Netzanschluss mit über die Kosten. Das Elektrizitätswirtschaftsgesetz (ElWG) knüpft
alle Regeln an die <b>netzwirksame Leistung</b>, also an das, was am Anschlusspunkt höchstens ins Netz fließen
kann. Sie wird durch den Wechselrichter und die vereinbarte Einspeisegrenze bestimmt, nicht durch die Zahl der
Module. Eine 20-kWp-Anlage kann deshalb mit 15 kW oder mit 20 kW am Netz hängen.</p>
{A.table(
    ["Netzwirksame Leistung", "Was gilt laut ElWG"],
    [
        ["bis 15 kW, über den bestehenden Bezugsanschluss",
         "kein zusätzliches Netzanschlussentgelt, Einspeiserecht bis zur vereinbarten Bezugsleistung, höchstens 15 kW (§ 96 Abs. 5)"],
        ["über 15 kW",
         "Netzanschlussentgelt nur für die Leistung über 15 kW, um 85 % reduziert; Einspeiserecht bis 70 % der vereinbarten Bezugsleistung (§ 96 Abs. 6)"],
        ["bis 20 kW", "vereinfachter Anschluss per Anzeige, der Netzbetreiber muss binnen 4 Wochen reagieren (§ 96)"],
        ["über 20 kW", "kein vereinfachtes Verfahren; ab 1. Jänner 2027 Versorgungsinfrastrukturbeitrag von höchstens 0,05 Cent je eingespeister kWh (§ 75a)"],
        ["jede neue Anlage", "Spitzenkappung möglich, nie unter 70 % der Modulleistung, bei 20 kWp also mindestens 14 kW (§ 101)"],
        ["ab 3,68 kW", "Einrichtung zur Steuerbarkeit seit 1. Juni 2026 Pflicht (§ 76)"],
    ],
    hl_cols=(1,),
)}
<p>Daraus ergibt sich eine Planungsfrage: Begrenzen Sie die Einspeisung einer 20-kWp-Anlage auf 15 kW, bleiben Sie
in der einfachsten Kategorie am bestehenden Anschluss. 15 kW sind 75 Prozent von 20 kWp. Laut
Wirtschaftsministerium wird schon bei einer Grenze von 70 Prozent selbst bei einer Südanlage, die alles einspeist,
weniger als 1 von 100 kWh abgeregelt; bei 75 Prozent ist es entsprechend nicht mehr. Wärmepumpe, Wallbox und
Speicher hinter dem Zähler nutzen weiterhin die volle Modulleistung. Ob das Einspeiserecht Ihres Anschlusses
reicht, hängt von der vereinbarten Bezugsleistung ab; das klären wir in der Anzeige an den Netzbetreiber.</p>
<p>Zum Beitrag ab 2027: Selbst eine 40-kWp-Anlage, die 40.000 kWh vollständig einspeist, käme beim Höchstsatz auf
20 Euro im Jahr*. Die genaue Höhe legt das Wirtschaftsministerium per Verordnung fest. Hintergründe im Ratgeber
{a('/elwg-beschluss-oesterreich/', 'ElWG 2026')}.</p>
<p><small>*Rechenbeispiel mit dem gesetzlichen Höchstwert (40.000 kWh mal 0,05 Cent). Maßgeblich sind Verordnung
und Netzrechnung.</small></p>
"""),
        ("Den Überschuss verkaufen oder teilen", "ueberschuss", f"""
<p>Im Rechenbeispiel gehen 12.500 kWh pro Jahr ins Netz. Dafür gibt es mehrere Wege, die sich auch kombinieren
lassen: Ein Zählpunkt kann an bis zu fünf Bürgerenergie-Modellen teilnehmen.</p>
{A.table(
    ["Weg", "Was Sie bekommen", "Hinweis"],
    [
        ["OeMAG-Marktpreis", "Juli 2026: 6,146 Cent, Oktober 2026: 14,874 Cent je kWh", "Wert schwankt monatlich"],
        [EBZ_EG['name'] + " (EEG)", f"{EBZ_EG['einsp_str']} Cent netto je eingespeister kWh",
         f"Servicegebühr {EBZ_EG['service_str']} Cent netto je über die Gemeinschaft bezogener bzw. gehandelter kWh"],
        ["Gemeinschaftliche Erzeugungsanlage", "Strom direkt an die Wohnungen im Haus", "gleiche Hauptleitung, Vertrag unter den Teilnehmern"],
        ["Peer-to-Peer-Vertrag", "Verkauf oder Schenkung an einen bestimmten Zählpunkt", "in der Übergangsphase nur beim selben Netzbetreiber"],
        ["Bürgerenergiegemeinschaft (BEG)", "Teilen über größere Distanzen, auch österreichweit", "ohne Netzentgelt-Rabatt außerhalb des Nahbereichs"],
    ],
)}
<h3>Netzentgelt-Rabatt nur im Nahbereich</h3>
<p>Der reduzierte Netzarbeitspreis macht Gemeinschaftsstrom für die Abnehmer günstiger. Bis Ende 2026 bekommen ihn
nur Mitglieder lokaler oder regionaler Erneuerbare-Energie-Gemeinschaften: bisher minus 57 Prozent im Lokalbereich
(Trafo) und minus 28 Prozent im Regionalbereich (Umspannwerk). Die Höhe ab 2027 legt die E-Control per Verordnung neu
fest. Österreichweit, etwa an Verwandte in Wien, können Sie über eine Bürgerenergiegemeinschaft teilen, dann aber
ohne Rabatt. In der Übergangsphase seit Oktober 2026 funktionieren neue Zuordnungen laut Koordinationsstelle
vorübergehend nur mit Zählpunkten beim selben Netzbetreiber, netzübergreifend voraussichtlich ab April 2027.</p>
<p>Im Mehrparteienhaus oder bei einer Einliegerwohnung mit eigenem Zähler ist die
{a('/gemeinschaftliche-erzeugungsanlage/', 'gemeinschaftliche Erzeugungsanlage')} der naheliegende Weg. Die
Konditionen der EBZ-Gemeinschaft stehen auf der Seite {a('eg_privat', 'Energiegemeinschaft für Private')}.</p>
<p>Steuerlich gilt für Privatpersonen: Einnahmen aus bis zu 12.500 kWh Einspeisung pro Jahr sind
einkommensteuerfrei, wenn die Anlage höchstens 35 kWp hat; wer mehr einspeist, versteuert nur die Menge darüber.
Mit 20 kWp kommen Sie in diese Größenordnung. Details im Ratgeber
{a('/einspeisetarif-fuer-photovoltaik/', 'Einspeisetarif für Photovoltaik')}.</p>
"""),
        ("Förderung für 20 kWp (Stand Dezember 2026)", "foerderung", f"""
<p>Bei 20 kWp kommt es darauf an, wer baut: Private und Betriebe haben unterschiedliche Töpfe.</p>
{A.table(
    ["Förderung", "Private", "Betriebe und Landwirtschaft"],
    [
        ["Land Kärnten", "3.000 € pauschal für PV ab 5 kWp mit neuem Speicher ab 5 kWh, 2. Call bis 31. Dezember 2026",
         "eigene Schiene für Eigenverbrauchsanlagen 2026: bis 200 € je kWp, höchstens 45 % der Kosten"],
        ["Land Steiermark", "derzeit keine PV-Landesförderung", "derzeit keine PV-Ausschreibung im Ökofonds"],
        ["Klimafonds: Energiemanagement", "50 %, bis 600 €, Registrierung bis 15. April 2027", "30 %, bis 20.000 €"],
        ["Bund", "EAG-Zuschuss 2026 abgeschlossen; Systemförderung 2027 laut BMWET geplant, Höhe offen", "wie Private"],
    ],
)}
<p>Die Kärntner Pauschale für Private ist größenunabhängig: Eine 20-kWp-Anlage bekommt dieselben 3.000 Euro wie
eine mit 5 kWp, höchstens aber 50 Prozent der Baukosten. Beantragt wird nach Fertigstellung; ob 2027 ein neuer
Landes-Call folgt, ist offen. Ob die betriebliche Schiene für Ihr Projekt offen ist und ob bei einer
Gemeinschaftsanlage im Mehrparteienhaus die private Pauschale greift, hängt vom Antragsteller ab; beides prüfen wir
vor dem Angebot. Laut BMWET sollen Anlagen mit intelligentem Speicher, die ab 1. November 2026 in Betrieb gehen,
2027 im neuen System beantragbar sein (nicht beschlossen). Überblick:
{a('foerderung_kaernten', 'Photovoltaik-Förderung Kärnten')} und
{a('foerderung_steiermark', 'Photovoltaik-Förderung Steiermark')}.</p>
"""),
        ("Gewerbe, Landwirtschaft und der Schritt zu 30 kWp", "gewerbe-30-kwp", f"""
<p>Für Betriebe ist 20 kWp oft der Einstieg. Entscheidend ist dort das Lastprofil: Wer tagsüber kühlt, lüftet,
pumpt oder produziert, nutzt den Strom direkt. Ein Beispiel ist ein
{a('/referenzen/projekt-landwirtschaft-im-burgenland/', 'landwirtschaftlicher Betrieb im Burgenland')} mit 13 kWp,
27 kWh Speicher und automatischem Notstrom, rund 15.000 kWh im Jahr. Planung, Netzebene und Förderung für Betriebe
erklärt die Seite {a('pv_gewerbe', 'Photovoltaik für Gewerbe')}.</p>
<h3>Ausblick: PV-Anlage mit 30 kWp</h3>
<p>Eine 30-kWp-Anlage braucht rund 150 Quadratmeter und erzeugt grob 30.000 bis 34.500 kWh im Jahr*. Mit
dem Schritt über 20 kW netzwirksamer Leistung ändern sich zwei Dinge: Das vereinfachte Anschlussverfahren gilt nicht
mehr, und ab 2027 fällt der Versorgungsinfrastrukturbeitrag an (höchstens 0,05 Cent je eingespeister kWh). Die
Steuerfreiheit für 12.500 kWh Einspeisung gilt für Private weiter bis 35 kWp. Sinnvoll ist das bei Höfen,
Betrieben und größeren Wohnhäusern mit hohem Tagesverbrauch.</p>
<p><small>*Richtwert mit 1.000 bis 1.150 kWh je kWp und rund 5 m² je kWp.</small></p>
"""),
        ("Lieferumfang, Ablauf und Fazit", "ablauf", f"""
<p>Schlüsselfertig heißt: Projektbericht mit 3D-Belegplan und Statikreport, rund 47 Glas-Glas-Module, Hybrid-Wechselrichter und Speicher (zum Beispiel {a('sigenergy', 'Sigenergy')}), Unterkonstruktion
für Ziegel, Blech, Trapezblech oder Flachdach, Elektroinstallation mit Steuerbarkeit, Notstrom auf Wunsch,
Netzanzeige und Förderanträge.</p>
{A.steps([
    ("Verbrauch und Ziel klären", "Wer nutzt den Strom: Haushalt, Einliegerwohnung, Betrieb, Nachbarn? Daraus folgen Speichergröße und Überschuss-Strategie."),
    ("Besichtigung", "Dachflächen, Statik, Leitungswege, Zählerplatz und vereinbarte Bezugsleistung."),
    ("Fixangebot", "Projektbericht mit 3D-Belegplan und Statikreport, Einspeiseleistung 15 oder 20 kW, Förderübersicht."),
    ("Netzbetreiber", "Anzeige der Anlage, Klärung von Einspeiserecht und eventuellen Anschlusskosten."),
    ("Montage", "Zertifizierte Fachkräfte montieren je nach Zahl der Dachflächen in bis zu 4 Tagen; die 25-kWp-Anlage in Krumpendorf war nach 4 Tagen in Betrieb."),
    ("Inbetriebnahme und Teilen", "Zählertausch, App, Förderantrag; auf Wunsch Anmeldung bei der Energiegemeinschaft."),
])}
{A.cta("20 kWp planen, Netz und Überschuss inklusive",
       "Ein fester Ansprechpartner von der Planung bis zur Übergabe, Montage durch zertifizierte Fachkräfte in "
       "Kärnten und der Steiermark.",
       primary=("kontakt", "Fixangebot anfragen"), secondary=("photovoltaik", "Zur Photovoltaik-Leistungsseite"))}
<h3>Fazit</h3>
<p>20 kWp mit Speicher sind die richtige Größe, wenn viel Strom im Haus oder Betrieb gebraucht wird oder der
Überschuss einen festen Abnehmer hat. Die Eigenverbrauchsquote sinkt, die Autarkie steigt. Wer die Einspeisung auf
15 kW begrenzt, bleibt am bestehenden Anschluss ohne zusätzliches Netzanschlussentgelt, und über
Energiegemeinschaft oder Gemeinschaftsanlage wird aus dem Sommerüberschuss ein Wert, der über dem Marktpreis des
Hochsommers liegen kann.</p>
"""),
    ],

    "partner": {
        "h2": "Große Anlagen vom Fachbetrieb aus Villach",
        "toc": "Ihr Partner: EBZ Energie",
        "text": ("EBZ Energie plant Photovoltaik für Häuser mit hohem Verbrauch, Mehrparteienhäuser, Höfe und Betriebe, "
                 "mit über 300 dokumentierten Projekten in 6 Bundesländern und Montage durch zertifizierte Fachkräfte "
                 "in Kärnten und der Steiermark. Wir stimmen Einspeiseleistung, Speicher und Energiegemeinschaft "
                 "aufeinander ab."),
        "grid": [
            ("Netzanschluss geklärt", "Einspeiseleistung 15 oder 20 kW, Anzeige beim Netzbetreiber inklusive."),
            ("Statik geprüft", "Projektbericht mit 3D-Belegplan und Statikreport vor dem Auftrag."),
            ("Überschuss mit Plan", "OeMAG, EBZ-Energiegemeinschaft oder Gemeinschaftsanlage im Haus."),
            ("Garantie", "Bis zu 30 Jahre Leistungsgarantie, mindestens 10 Jahre Produktgarantie."),
        ],
    },

    "faq": [
        ("Was kostet eine PV-Anlage mit 20 kWp und Speicher?",
         "Einen Pauschalpreis gibt es nicht, weil Dachflächen, Leitungswege, Zählerplatz und Netzanschluss bei dieser "
         "Größe stark mitspielen. Hochgerechnet aus dem 10-kWp-Richtpreis (15.000 bis 22.000 Euro mit Speicher vor "
         "Förderung) liegt die Obergrenze bei 30.000 bis 44.000 Euro*; tatsächlich sinkt der Preis je kWp mit der Größe. "
         "Den Festpreis erhalten Sie nach der Besichtigung."),
        ("Wie viel Strom erzeugt eine 20-kWp-Anlage?",
         "In Kärnten und der Steiermark bei guter Ausrichtung rund 20.000 bis 23.000 kWh im Jahr, gerechnet mit 1.000 "
         "bis 1.150 kWh je kWp. Verteilt auf mehrere Dachflächen ist der Ertrag etwas niedriger, dafür gleichmäßiger."),
        ("Welcher Speicher passt zu 20 kWp?",
         "Typisch sind 15 bis 25 kWh, abhängig vom Verbrauch am Abend und in der Nacht. Im Rechenbeispiel mit 13.000 kWh "
         "Verbrauch und 20 kWh Speicher kommen rund 65 Prozent des Stroms aus der eigenen Anlage*."),
        ("Brauche ich für 20 kWp einen stärkeren Netzanschluss?",
         "Nicht unbedingt. Bis 15 kW netzwirksamer Leistung wird die Anlage über den bestehenden Bezugsanschluss ohne "
         "zusätzliches Netzanschlussentgelt angeschlossen. Darüber fällt laut § 96 Abs. 6 ElWG ein um 85 Prozent "
         "reduziertes Entgelt nur für die Leistung über 15 kW an. Bis 20 kW genügt eine Anzeige beim Netzbetreiber."),
        ("Muss ich für eine 20-kWp-Anlage Netzgebühren für die Einspeisung zahlen?",
         "Der Versorgungsinfrastrukturbeitrag ab 1. Jänner 2027 betrifft nur Einspeiser über 20 kW netzwirksamer "
         "Leistung und beträgt höchstens 0,05 Cent je eingespeister kWh. Eine 20-kWp-Anlage mit 15 oder 20 kW am Netz "
         "ist davon befreit."),
        ("Ist der eingespeiste Strom steuerpflichtig?",
         "Für Privatpersonen sind Einnahmen aus bis zu 12.500 kWh Einspeisung pro Jahr einkommensteuerfrei, wenn die "
         "Anlage höchstens 35 kWp hat. Wer mehr einspeist, versteuert nur die Menge darüber. Betriebe rechnen anders, "
         "bitte mit der Steuerberatung abstimmen."),
        ("Kann ich den Überschuss mit Nachbarn oder Familie teilen?",
         "Ja, über eine Energiegemeinschaft, einen Peer-to-Peer-Vertrag oder im Haus über eine gemeinschaftliche "
         "Erzeugungsanlage. Den Netzentgelt-Rabatt gibt es nur im Nahbereich; österreichweit geht es über eine "
         "Bürgerenergiegemeinschaft ohne Rabatt, netzübergreifend voraussichtlich ab April 2027."),
        ("Welche Förderung gibt es für 20 kWp?",
         "Private in Kärnten erhalten 3.000 Euro pauschal für PV ab 5 kWp mit Speicher ab 5 kWh (2. Call bis "
         "31. Dezember 2026), Betriebe hatten 2026 eine eigene Schiene mit bis zu 200 Euro je kWp. In der Steiermark gibt "
         "es derzeit keine PV-Landesförderung, der Bund plant laut BMWET ab 2027 eine Systemförderung."),
    ],

    "author_note": ("Mario Zintl führt die EBZ Energie GmbH in Villach. EBZ Energie plant große Anlagen für Wohnhäuser, "
                    "Höfe und Betriebe, vom Netzanschluss bis zur Energiegemeinschaft; Referenzwerte stammen aus über "
                    "300 dokumentierten Projekten. Preise sind Richtwerte bzw. Hochrechnungen, Stand Dezember 2026. Keine "
                    "Rechts- oder Steuerberatung, maßgeblich sind ElWG, Förderstellen und Ihr Netzbetreiber."),
    "sources": [
        ("ElWG § 96 Vereinfachter Netzanschluss", "https://www.jusline.at/gesetz/elwg/paragraf/96"),
        ("ElWG § 75a Versorgungsinfrastrukturbeitrag", "https://www.jusline.at/gesetz/elwg/paragraf/75a"),
        ("ElWG § 101 Spitzenkappung", "https://www.jusline.at/gesetz/elwg/paragraf/101"),
        ("BMWET: ElWG-Factsheet Spitzenkappung",
         "https://www.bmwet.gv.at/dam/jcr:260fda60-c745-4861-bdcb-1c1223a4af58/ElWG-Factsheets_Spitzenkappung_final%20final.pdf"),
        ("OeMAG: Marktpreis", "https://www.oem-ag.at/de/marktpreis/"),
        ("Koordinationsstelle Energiegemeinschaften: FAQs zum ElWG", "https://energiegemeinschaften.gv.at/faqs-zum-elwg/"),
        ("Koordinationsstelle: Gemeinschaftliche Erzeugungsanlagen",
         "https://energiegemeinschaften.gv.at/gemeinschaftliche-erzeugungsanlagen/"),
        ("Klimafonds: Energiemanagement für Betriebe 2026",
         "https://www.klimafonds.gv.at/foerderung/energiemanagement-betriebe-2026/"),
    ],
    "related": [
        ("/pv-anlage-15-kwp-mit-speicher/", "PV-Anlage 15 kWp mit Speicher"),
        ("/photovoltaik-komplettanlage-10-kwp-mit-speicher-und-montage/", "Komplettanlage 10 kWp mit Speicher"),
        ("/pv-anlage-kwp-groessen/", "PV-Anlage: 5, 10, 15 oder 20 kWp?"),
        ("pv_gewerbe", "Photovoltaik für Gewerbe"),
    ],
    "cta": {
        "h3": "Fixangebot für 20 kWp",
        "text": "Statik, Netzanschluss und Überschuss geklärt, mit Projektbericht, 3D-Belegplan und Statikreport.",
        "primary": ("kontakt", "Fixangebot anfragen"),
    },
    "final_h2": "Planen wir Ihre große Anlage",
    "final_text": ("Kostenlose Erstberatung, ehrliche Zahlen und ein fester Ansprechpartner aus Villach, der Planung, "
                   "Netzanschluss, Montage und Förderabwicklung übernimmt."),
}
