"""Ratgeber: Energiegemeinschaft Villach und Klagenfurt.

Migriert von ebz-photovoltaik.at/energiegemeinschaft-villach-klagenfurt/ (Stand August 2026),
Inhalt freigegeben, auf die Ratgeber-Vorlage umgestellt. Veraltete Adresse der Quelle durch
die einzig gültige NAP (Triglavstraße 15) ersetzt.
30.11.2026: EBZ-Energiegemeinschaft (EEG) mit echten Konditionen (EBZ_EG in common.py) ergänzt,
Rechenbeispiel von 10 ct*/14 ct* auf EBZ-Konditionen umgerechnet. Nahbereich wird nicht behauptet,
sondern bei der Anmeldung vom Netzbetreiber geprüft.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

import article as A
from common import a, EBZ_EG, eg_anmelden

ARTICLE = {
    "slug": "energiegemeinschaft-villach-klagenfurt",
    "path": "/energiegemeinschaft-villach-klagenfurt/",
    "title": "Energiegemeinschaft Villach & Klagenfurt: Strom teilen | EBZ",
    "description": "Energiegemeinschaft in Villach und Klagenfurt: lokal bis 57 % weniger Netzentgelt, Beitritt ohne Lieferantenwechsel, auch ohne eigene PV. EBZ berät vor Ort.",
    "eyebrow": "Energiegemeinschaft · Villach und Klagenfurt",
    "crumb_label": "Energiegemeinschaft Villach und Klagenfurt",
    "h1": "Energiegemeinschaft in Villach und Klagenfurt: bis zu 57 Prozent weniger Netzentgelt, Ihr Strom bleibt in der Stadt",
    "lead": ("EBZ Energie sitzt in der Villacher Triglavstraße und betreibt mit dem Partner energyfamily die "
             "EBZ-Energiegemeinschaft, eine Erneuerbare-Energie-Gemeinschaft. So machen Sie mit, als Erzeuger oder "
             "als Abnehmer."),
    "chips": [
        "<b>Villach, Klagenfurt</b> und Umland",
        "Lokal: <b>minus 57 %</b> Netzentgelt",
        "Beitritt <b>ohne Lieferantenwechsel</b>",
        "Beratung <b>vor Ort</b>",
    ],
    "date_published": "2026-08-10",
    "date_modified": "2026-11-30",
    "hero_img": "gen_hero",
    "hero_alt": "Photovoltaikanlage auf einem Wohnhausdach in Villach mit Blick über die Stadt",

    "tldr": [
        "In Villach und Klagenfurt ist die Dichte an PV-Anlagen und Abnehmern hoch. Das ist ideal für lokale "
        "Erneuerbare-Energie-Gemeinschaften (EEG) am selben Trafo mit dem vollen Netzentgelt-Abschlag von 57 Prozent.",
        "Sie brauchen keine eigene Anlage: Mieter, Wohnungseigentümer und Betriebe können als Abnehmer beitreten und "
        "günstigen Solarstrom aus der Nachbarschaft beziehen, in der EBZ-Energiegemeinschaft im Beispiel rund 135 "
        "bis 170 Euro im Jahr* (regional bzw. lokal, nach Servicegebühr).",
        "Erzeuger mit 10 kWp bekommen einen fixen EG-Preis: Bei niedrigem OeMAG-Tarif wie im Juli 2026 (6,146 ct) "
        "bringt das im Beispiel rund 100 Euro mehr* im Jahr, bei hohem Tarif wie im Oktober 2026 (14,874 ct) "
        "zahlt die OeMAG mehr.",
        f"EBZ Energie aus Villach betreibt die EBZ-Energiegemeinschaft: {EBZ_EG['bezug_str']} Cent netto je kWh für "
        f"Bezug und Einspeisung, {EBZ_EG['service_str']} Cent Servicegebühr, Anmeldung online über energyfamily. Ob "
        "Ihr Zählpunkt im Nahbereich liegt, prüft der Netzbetreiber (Kärnten Netz, im Stadtgebiet Klagenfurt die "
        "Energie Klagenfurt GmbH) bei der Anmeldung. Start ab dem Folgemonat.",
    ],
    "kpis": [
        ("~4 bis 5 ct", "Netzentgelt-Ersparnis je EG-kWh, lokal*"),
        ("1,5 ct", "Elektrizitätsabgabe ab 2027 je kWh, entfällt in der EEG (2026: 0,1 ct)"),
        (f"{EBZ_EG['einsp_str']} ct", "EBZ-Vergütung je eingespeister kWh netto, OeMAG 2026: 6,146 bis 14,874 ct"),
        ("0 €", "Wechselkosten, Lieferant bleibt"),
    ],

    "sections": [
        ("Warum Villach und Klagenfurt für Energiegemeinschaften prädestiniert sind", "warum", f"""
<p>Beide Städte haben, was eine Energiegemeinschaft braucht: viele Dächer mit PV, viele Haushalte ohne PV und eine
Netzstruktur, in der ganze Siedlungen an einem Trafo hängen. Im Villacher Stadtgebiet und in den Umlandgemeinden
Wernberg, Finkenstein oder Velden sind in den letzten Jahren hunderte Anlagen entstanden, viele davon von uns gebaut
(siehe {a('pv_villach', 'Photovoltaik in Villach')}, {a('pv_klagenfurt', 'Photovoltaik in Klagenfurt')} und
unsere {a('referenzen', 'Referenzprojekte')}). Sie alle speisen mittags Überschuss ein, der im selben Moment
von den Nachbarn aus dem Netz bezogen wird. Die Energiegemeinschaft macht aus dieser zufälligen Gleichzeitigkeit ein
Geschäft zwischen Nachbarn.</p>
<p>Schon im Juni 2024 hat EBZ-Gründer Mario Zintl in einem Interview mit Villach im Fokus angekündigt, eine
Energiegemeinschaft mit einem attraktiven Cent-Preis für Einspeiser und Abnehmer anzubieten. Heute betreibt EBZ die
EBZ-Energiegemeinschaft, eine Erneuerbare-Energie-Gemeinschaft mit Registrierung und Abrechnung über unseren Partner
energyfamily: {EBZ_EG['bezug_str']} Cent netto für Bezug und Einspeisung, {EBZ_EG['service_str']} Cent
Servicegebühr auf die gehandelte Menge.</p>
{A.net([
    ("☀", "PV-Erzeuger", "speist den Überschuss tagsüber ins Ortsnetz ein"),
    ("◎", "Smart Meter", "misst Viertelstundenwerte, der Netzbetreiber ordnet zu"),
    ("⌂", "Abnehmer in der Nähe", "Haushalte, Betriebe, Gemeinde beziehen mit reduziertem Netzentgelt"),
    ("€", "Rest wie gewohnt", "nicht zugeordnete Mengen laufen über OeMAG und Lieferant"),
], "Abrechnung über die Plattform",
   "Der EG-Strom wird zum vereinbarten Preis abgerechnet (bei EBZ über energyfamily). Physisch fließt der Strom "
   "wie bisher durchs Netz, neu ist nur die Zuordnung per Smart Meter.")}
"""),
        ("Was Sie in Villach und Klagenfurt konkret sparen", "ersparnis", f"""
<p>Der Hebel liegt in der Netzebene. Wer in einer Erneuerbare-Energie-Gemeinschaft mit den anderen Teilnehmern am
selben Trafo hängt, zahlt für den EG-Strom 57 Prozent weniger Netznutzungs- und Netzverlustentgelt und keine
Elektrizitätsabgabe (2026 für Haushalte befristet 0,1 Cent, ab 2027 wieder 1,5 Cent je kWh; den
Erneuerbaren-Förderbeitrag setzt die Bundesregierung 2027 für alle aus). In dicht bebauten Stadtteilen
wie Villach-Lind, Völkendorf, Landskron oder in Klagenfurt-Waidmannsdorf, Viktring und St. Peter ist diese
Konstellation häufig. In den Umlandgemeinden geht es meist auf die regionale Ebene (selbes Umspannwerk, minus
28 Prozent), was immer noch deutlich besser ist als der Normaltarif. Die Details je Position stehen im Artikel
{a('/energiegemeinschaft-netzkosten/', 'Energiegemeinschaft und Netzkosten')}.</p>
<p>Seit 1. Oktober 2026 gilt das Elektrizitätswirtschaftsgesetz (ElWG) mit fünf Modellen, darunter neben der EEG
auch die {a('/buergerenergiegemeinschaft/', 'Bürgerenergiegemeinschaft (BEG)')} und der
{a('/peer-to-peer-strom/', 'Peer-to-Peer-Vertrag')}. Bis Ende 2026 bekommen aber nur
Mitglieder lokaler und regionaler EEGs den reduzierten Netztarif; BEG und Peer-to-Peer im Nahbereich sollen ihn
nach heutigem Stand ab 1. Jänner 2027 erhalten, die Höhe legt dann die E-Control fest. Wie die Modelle sich
unterscheiden, erklärt der {a('/energiegemeinschaft/#elwg', 'Leitartikel zur Energiegemeinschaft')}.</p>
<p>So sieht die Rechnung mit den Konditionen der EBZ-Energiegemeinschaft aus. Ob Ihr Anschluss lokal oder regional
zur Gemeinschaft gehört, prüft der Netzbetreiber bei der Anmeldung, deshalb stehen beide Werte in der Tabelle.</p>
{A.table(
    ["Rolle", "Annahmen*", "Vorteil im Jahr*"],
    [
        ["Abnehmer ohne PV", f"3.500 kWh Verbrauch, 40 % aus der Gemeinschaft (1.400 kWh), {EBZ_EG['bezug_str']} ct "
         f"Bezugspreis plus {EBZ_EG['service_str']} ct Servicegebühr statt 17 ct* Lieferant, plus Netz- und "
         "Abgabenersparnis (Elektrizitätsabgabe Stand 2027)", "rund 170 € lokal, rund 135 € regional"],
        ["Erzeuger mit 10 kWp", f"rund 7.000 kWh Überschuss, 60 % davon in der Gemeinschaft (4.200 kWh): "
         f"{EBZ_EG['einsp_str']} ct Vergütung, abzüglich {EBZ_EG['service_str']} ct Servicegebühr auf die gehandelte "
         "Menge, statt OeMAG-Marktpreis (Juli 2026: 6,146 ct, Oktober 2026: 14,874 ct)",
         "rund 100 € mehr beim Juli-Wert, rund 270 € weniger beim Oktober-Wert"],
    ],
    hl_cols=(2,),
)}
<p>Auf der Einspeiseseite ist der fixe Preis vor allem planbar, derzeit liegt er unter dem Herbst-Marktpreis der
OeMAG. Der sichere Vorteil liegt beim eigenen Bezug, abends und im Winter sind auch PV-Besitzer Abnehmer. Ihre
Werte hängen von Zuordnungsquote und Lieferantenpreis ab, rechnen Sie es im
{a('eg_rechner', 'EG-Rechner')} mit Ihren Daten durch.</p>
<p><small>*Beispielwerte: Lieferanten-Energiepreis 17 Cent netto, Netzentgelt-Richtwert 8,7 Cent je kWh
(Netznutzung und Netzverlust, Netzebene 7) mit 57 Prozent (lokal) bzw. 28 Prozent (regional) Abschlag,
Elektrizitätsabgabe 1,5 Cent (Stand 2027). Die Servicegebühr ist konservativ für Bezug und Einspeisung angesetzt.
EBZ-Preise: Konditionen der EBZ-Energiegemeinschaft, Stand {EBZ_EG['stand']}, netto exkl. Steuern und
Abgaben.</small></p>
"""),
        ("Mitmachen ohne eigene PV-Anlage", "ohne-pv", f"""
<p>Das wird oft übersehen: Eine Energiegemeinschaft braucht Abnehmer, sonst bleibt der Überschuss im Netz. Wenn Sie in
Villach oder Klagenfurt zur Miete wohnen, eine Eigentumswohnung ohne Dachzugang haben oder einen Betrieb mit
Tagesverbrauch führen, sind Sie für jede Gemeinschaft ein wertvolles Mitglied. Sie bekommen günstigeren Strom aus
der Nachbarschaft, der Erzeuger bekommt einen planbaren Preis, und beide sparen Netzentgelt. Den Ablauf für
Abnehmer beschreibt unser Artikel {a('/energiegemeinschaft-beitreten/', 'Energiegemeinschaft beitreten')}, was
EBZ dabei übernimmt, die Seite {a('eg_privat', 'Energiegemeinschaft mit EBZ für Privathaushalte')}.</p>
{A.box("Sie brauchen nur einen eigenen Zählpunkt und einen Smart Meter mit Viertelstundenwerten. Ihr "
       "Lieferantenvertrag, egal ob Kelag oder ein anderer Anbieter, bleibt unverändert.", label="Voraussetzung:")}
"""),
        ("Der Ablauf mit EBZ vor Ort", "ablauf", f"""
<p>Der EBZ-Energiegemeinschaft treten Sie online bei, in vier Schritten:</p>
{A.steps([
    ("Link anklicken",
     "Über den Anmeldelink unten kommen Sie direkt zur Registrierung der EBZ-Energiegemeinschaft."),
    ("Auf der Plattform registrieren",
     "Sie legen Ihr Konto bei energyfamily an, der Plattform für Registrierung und Abrechnung."),
    ("Daten ergänzen und Teilnahme bestätigen",
     "Zählpunktnummer und Kontaktdaten eintragen, Teilnahme bestätigen."),
    ("Freigabe abwarten",
     "Nach der Freigabe des Smart Meters durch Ihren Netzbetreiber (Kärnten Netz, im Stadtgebiet Klagenfurt die "
     "Energie Klagenfurt GmbH) sind Sie dabei. Die Abrechnung sehen Sie in der energyfamily-App."),
])}
{A.box("Ob Ihr Zählpunkt im Nahbereich der EBZ-Energiegemeinschaft liegt, prüft der Netzbetreiber bei der Anmeldung. "
       "Liegt er außerhalb, beraten wir Sie zu Peer-to-Peer, gemeinschaftlicher Erzeugungsanlage oder einer EEG in "
       "Ihrer Nähe.", label="Nahbereich:")}
<p>Lieber zuerst ein Gespräch? Rufen Sie an, schreiben Sie uns oder kommen Sie in die Triglavstraße 15. Wir besprechen
Ihre Rolle (Erzeuger, Abnehmer oder beides) und zeigen Ihnen die Klicks im Kundenportal Ihres Netzbetreibers, wo Sie
die Viertelstundenwerte für die Gemeinschaft freigeben.</p>
<div class="art-cta"><h3>Der EBZ-Energiegemeinschaft beitreten</h3>
<p>{EBZ_EG['bezug_str']} Cent netto für Bezug und Einspeisung, {EBZ_EG['service_str']} Cent Servicegebühr auf die
gehandelte Menge (Stand {EBZ_EG['stand']}, exkl. Steuern und Abgaben). Ihr Stromliefervertrag bleibt.</p>
<div class="art-btns">{eg_anmelden("Jetzt der EBZ-Energiegemeinschaft beitreten", cls="btn btn--primary")}{a('eg_privat', 'Konditionen und Ablauf', cls='btn btn--light')}</div></div>
"""),
        ("Für Betriebe, Hausverwaltungen und Gemeinden rund um Villach", "gewerbe", f"""
<p>Gewerbebetriebe mit großen Dächern in den Gewerbegebieten von Villach-Süd, St. Magdalen, Klagenfurt-Ost oder
entlang der Südautobahn sind die idealen Erzeuger für eine Energiegemeinschaft: hoher Ertrag, tagsüber selbst
Verbrauch, am Wochenende Überschuss für die Nachbarschaft. Hausverwaltungen können Mehrparteienhäuser als
{a('/gemeinschaftliche-erzeugungsanlage/', 'gemeinschaftliche Erzeugungsanlage')} organisieren und zusätzlich an einer EEG teilnehmen. Gemeinden im Bezirk
Villach-Land und Klagenfurt-Land nutzen Gemeinschaften, um Schulen, Kläranlagen und Bauhöfe mit Bürgerstrom zu
versorgen. Für diese Fälle haben wir eine eigene Seite:
{a('eg_gewerbe', 'Energiegemeinschaft für Gewerbe und Gemeinden')}.</p>
"""),
        ("Fazit: Energiegemeinschaft Villach und Klagenfurt", "fazit", f"""
<p>In Zentralkärnten stimmen alle Voraussetzungen: Sonne, Dichte, Netzstruktur und ein Fachbetrieb vor Ort, der
Anlage und Gemeinschaft aus einer Hand liefert. Ob Sie einspeisen oder beziehen wollen, der Einstieg dauert wenige
Wochen und kostet nichts außer zehn Minuten für die Zählpunktfreigabe. Den Überblick für das ganze Bundesland gibt
der Artikel {a('/energiegemeinschaft-kaernten/', 'Energiegemeinschaft Kärnten')}.</p>
{A.cta("Wir sind in der Triglavstraße 15, 9500 Villach",
       "Rufen Sie an oder kommen Sie vorbei. Wir zeigen Ihnen an Ihrem Zählpunkt, welche Gemeinschaft für Sie passt.",
       primary=("kontakt", "Jetzt Kontakt aufnehmen"), secondary=("eg_privat", "Zur Energiegemeinschaft mit EBZ"))}
"""),
    ],

    "partner": {
        "h2": "Ihr Partner vor Ort in Villach: EBZ Energie",
        "toc": "Ihr Partner: EBZ Energie",
        "text": ("EBZ Energie aus Villach plant und installiert Photovoltaik, Speicher, Wärmepumpen und Wallboxen in "
                 "Kärnten und der Steiermark, mit zertifizierten Fachkräften. Dazu kommt "
                 "die EBZ-Energiegemeinschaft, eine Erneuerbare-Energie-Gemeinschaft, abgerechnet über die Plattform "
                 "unseres Partners energyfamily. Liegt Ihr Zählpunkt außerhalb ihres Nahbereichs, beraten wir Sie zu "
                 "Peer-to-Peer, gemeinschaftlicher Erzeugungsanlage oder einer EEG in Ihrer Nähe. Direkt betreut: Villach, "
                 "Klagenfurt, Velden, Wernberg, Finkenstein, Arnoldstein, Feldkirchen, Moosburg, Maria Saal, "
                 "Grafenstein und das gesamte Umland."),
        "grid": [
            ("Alles aus einer Hand", "PV, Speicher, Wärmepumpe, Wallbox und EG-Anbindung vom selben Team."),
            ("Vor Ort in Villach", "Gespräch im Büro oder bei Ihnen zu Hause, Montage in ganz Kärnten."),
            ("Abrechnung inklusive", "Zählpunktfreigabe, Aufnahme und monatliche Abrechnung über energyfamily."),
            ("Kostenlose Erstberatung", "Wir prüfen Netzebene, Eignung und Ihr Einsparpotenzial."),
        ],
    },

    "faq": [
        ("Gibt es in Villach bereits eine Energiegemeinschaft von EBZ?",
         "Ja. EBZ Energie aus Villach betreibt die EBZ-Energiegemeinschaft, eine Erneuerbare-Energie-Gemeinschaft mit "
         "Registrierung und Abrechnung über energyfamily. Ob Ihr Zählpunkt im Nahbereich liegt, prüft der "
         "Netzbetreiber bei der Anmeldung; liegt er außerhalb, beraten wir Sie zu Peer-to-Peer, gemeinschaftlicher "
         "Erzeugungsanlage oder einer EEG in Ihrer Nähe."),
        ("Kann ich als Mieter in Klagenfurt mitmachen?",
         "Ja. Sie brauchen nur einen eigenen Zählpunkt mit Smart Meter. Als Abnehmer beziehen Sie den Anteil Ihres "
         "Stroms, der zeitgleich in der Gemeinschaft erzeugt wird, zum EG-Preis und sparen Netzentgelt und Abgaben, "
         "in einer Gemeinschaft mit den Konditionen der EBZ-Energiegemeinschaft im Beispiel rund 135 bis 170 Euro "
         "im Jahr nach Servicegebühr (1.400 kWh zugeordnet, regional bzw. lokal, Abgaben Stand 2027). Ob Ihr "
         "Zählpunkt im Nahbereich der EBZ-Energiegemeinschaft liegt, prüft der Netzbetreiber bei der Anmeldung."),
        ("Welche Stadtteile von Villach liegen im selben Nahbereich?",
         "Das lässt sich nicht pauschal sagen, weil der Nahbereich am Trafo und am Umspannwerk hängt, nicht an der "
         "Stadtteilgrenze. Die Kärnten Netz ordnet jeden Zählpunkt bei der Anmeldung zu. Wir übernehmen diese Abfrage "
         "für Sie."),
        ("Was kostet die Teilnahme bei EBZ?",
         f"In der EBZ-Energiegemeinschaft kostet Strom aus der Gemeinschaft {EBZ_EG['bezug_str']} Cent netto je kWh "
         f"(für Haushalte {EBZ_EG['bezug_brutto_str']} Cent brutto), eingespeister Strom wird mit "
         f"{EBZ_EG['einsp_str']} Cent netto vergütet. Dazu kommt eine Servicegebühr von {EBZ_EG['service_str']} Cent "
         "netto je kWh, ausschließlich auf die über die Gemeinschaft bezogene bzw. gehandelte Energiemenge. Stand "
         f"{EBZ_EG['stand']}, exkl. Steuern und Abgaben."),
        ("Muss ich meinen Stromlieferanten in Kärnten wechseln?",
         "Nein. Ihr bestehender Vertrag, egal ob Kelag oder ein anderer Anbieter, bleibt unverändert. Die Gemeinschaft "
         "deckt nur den zeitgleich erzeugten Anteil."),
        ("Wie lange dauert es bis zum Start?",
         "Nach der Zählpunktfreigabe und der Anmeldung im EDA-Portal wird Ihr Strom ab dem nächsten Monatsersten "
         "zugeordnet. Vom Erstgespräch bis zur ersten zugeordneten Kilowattstunde vergehen in der Regel vier bis acht "
         "Wochen."),
        ("Kann ich Strom mit Verwandten außerhalb von Villach teilen?",
         "Ja, eine Bürgerenergiegemeinschaft darf sich über ganz Österreich erstrecken, zum Beispiel bis zur Familie "
         "in Wien. Der Netzentgelt-Abschlag von 57 oder 28 Prozent gilt dann nicht, weil er an den Nahbereich "
         "gebunden ist. In der Übergangsphase seit Oktober 2026 lassen sich neue Zuordnungen laut Koordinationsstelle "
         "nur mit Zählpunkten beim selben Netzbetreiber umsetzen, netzübergreifend (etwa Kärnten und Wien) "
         "voraussichtlich ab April 2027. EBZ bietet beide Varianten an."),
        ("Was ändert das ElWG für Energiegemeinschaften in Villach und Klagenfurt?",
         "Seit 1. Oktober 2026 gibt es fünf Modelle: GEA, EEG, BEG, Peer-to-Peer-Vertrag und Eigenversorgungsanlage, "
         "ein Zählpunkt darf an bis zu fünf teilnehmen. Den Netzentgelt-Rabatt bekommen bis Ende 2026 nur Mitglieder "
         "lokaler und regionaler EEGs, BEG und Peer-to-Peer im Nahbereich nach heutigem Stand ab 1. Jänner 2027. "
         "Für Villach und Klagenfurt bleibt die lokale EEG am selben Trafo deshalb die wirtschaftlichste Lösung."),
    ],

    "author_note": ("Mario Zintl führt die EBZ Energie GmbH in Villach. Sein Team plant und errichtet Photovoltaik-, "
                    "Speicher- und Wärmepumpensysteme in Kärnten und der Steiermark und begleitet Kunden beim Einstieg "
                    "in Energiegemeinschaften. Inhalte werden regelmäßig anhand der Vorgaben von E-Control, OeMAG und "
                    "energiegemeinschaften.gv.at aktualisiert. Keine Rechts- oder Steuerberatung."),
    "sources": [
        ("Villach im Fokus: Interview mit Mario Zintl (2024)",
         "https://www.villachimfokus.at/photovoltaik-immer-mehr-werden-zum-selbstversorger/"),
        ("E-Control: Energiegemeinschaften", "https://www.e-control.at/energiegemeinschaften"),
        ("energiegemeinschaften.gv.at: FAQs", "https://energiegemeinschaften.gv.at/faqs/"),
        ("Koordinationsstelle: FAQs zum ElWG", "https://energiegemeinschaften.gv.at/faqs-zum-elwg/"),
        ("Koordinationsstelle: Bürgerenergiegemeinschaft", "https://energiegemeinschaften.gv.at/buergerenergiegemeinschaft/"),
        ("Parlament: Nationalrat beschließt Senkung der Elektrizitätsabgabe",
         "https://www.parlament.gv.at/aktuelles/news/Nationalrat-beschliesst-Senkung-der-Elektrizitaetsabgabe"),
        ("BMF: Aussetzung von Ökostrompauschale und Förderbeitrag 2027",
         "https://www.bmf.gv.at/presse/pressemeldungen/2026/november-2026/oekostrompauschale.html"),
    ],
    "related": [
        ("/energiegemeinschaft-kaernten/", "Energiegemeinschaft Kärnten: Überblick"),
        ("/energiegemeinschaft-beitreten/", "Energiegemeinschaft beitreten"),
        ("pv_villach", "Photovoltaik in Villach"),
        ("eg_gewerbe", "Energiegemeinschaft für Gewerbe und Gemeinden"),
    ],
    "cta": {
        "h3": "Platz an Ihrem Trafo sichern",
        "text": "Zählpunktnummer schicken, Nahbereich prüfen lassen, ab dem Folgemonat mitmachen.",
        "primary": ("kontakt", "Kostenlose Beratung"),
    },
    "final_h2": "Ihr Strom bleibt in Villach und Klagenfurt",
    "final_text": ("Kostenlose Erstberatung in der Triglavstraße 15 oder bei Ihnen zu Hause. Wir zeigen Ihnen an "
                   "Ihrem Zählpunkt, welche Gemeinschaft passt."),
}
