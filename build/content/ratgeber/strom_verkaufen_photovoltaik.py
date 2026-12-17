"""Ratgeber: Strom verkaufen mit Photovoltaik (OeMAG, Versorger, Energiegemeinschaft, Peer-to-Peer).

Neuer Artikel (kein WordPress-Vorgaenger), erstellt 2026-12-10.
Ziel-Keywords (Oesterreich, Monat): strom verkaufen photovoltaik 50 (Dez bis Feb 70 bis 90),
pv ueberschuss verkaufen 10. Handlungsaufruf: Beitritt zur EBZ-Energiegemeinschaft (eg_promo, eg_anmelden) plus Beratung.

Faktenbasis: OeMAG-Marktpreis November 2026 = 14,874 ct (oem-ag.at/de/marktpreis, am 17.12.2026 selbst abgerufen,
Wind 14,828 ct; gleicher Wert wie Oktober, Obergrenze Q4); September 10,168 ct, Juli 6,146 ct, Q3 10,923 ct,
Q4 15,282 ct aus build/seo/_fakten_2026-10.md. Versorger-Spanne 4 bis 11 ct (Stand November 2025) aus
einspeisetarif_fuer_photovoltaik.py, keine einzelnen Versorgertarife (im Repo nicht belegt).
EG-Einspeisepreise anderer Gemeinschaften (7 bis 10 ct) aus energiegemeinschaft_vergleich.py.
EBZ_EG aus common.py. ElWG, Nahebereiche, Uebergangsphase, Mehrfachteilnahme, P2P aus der Faktenliste
(Abschnitt ab 20.11.2026) und peer_to_peer_strom.py. Steuern aus peer_to_peer_strom.py (BMF).
Rechenbeispiel 10 kWp: eigene Annahmen (6.000 kWh Ueberschuss, 2.000 kWh Zuordnung), mit * gekennzeichnet.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

import article as A
from common import a, EBZ_EG, eg_anmelden

E = EBZ_EG["einsp_str"]
SV = EBZ_EG["service_str"]
NETTO = f"{EBZ_EG['einsp'] - EBZ_EG['service']:.2f}".replace(".", ",")  # 8,50

ARTICLE = {
    "slug": "strom-verkaufen-photovoltaik",
    "path": "/strom-verkaufen-photovoltaik/",
    "cluster": "Energiegemeinschaft",
    "title": "Strom verkaufen mit Photovoltaik: 4 Wege im Vergleich | EBZ",
    "description": ("Strom verkaufen mit Photovoltaik: OeMAG 14,874 ct (November 2026), Versorger 4 bis 11 ct, "
                    "Energiegemeinschaft 9,90 ct netto. Vergleich mit 10-kWp-Beispiel."),
    "eyebrow": "Einspeisung · Strom verkaufen",
    "crumb_label": "Strom verkaufen",
    "h1": "Strom verkaufen mit Photovoltaik: 4 Wege für Ihren PV-Überschuss und was sie 2026 bringen",
    "lead": ("Für Solarstrom, den Sie nicht selbst verbrauchen, gibt es in Österreich vier Abnehmer: die OeMAG, "
             "Energieversorger, Energiegemeinschaften und seit Oktober 2026 den Peer-to-Peer-Vertrag. Dieser "
             "Ratgeber vergleicht Preise, Bindung und Risiko und rechnet für eine 10-kWp-Anlage vor, welcher Weg "
             "wie viel bringt."),
    "chips": [
        "OeMAG November 2026: <b>14,874 ct/kWh</b>",
        "Juli 2026: <b>6,146 ct/kWh</b>",
        f"EBZ-Energiegemeinschaft: <b>{E} ct</b> netto",
        "Steuerfrei: <b>bis 12.500 kWh</b> pro Jahr",
    ],
    "date_published": "2026-12-10",
    "date_modified": "2026-12-10",
    "hero_img": "pv_efh",
    "hero_alt": "Einfamilienhaus mit Photovoltaikanlage auf dem Ziegeldach, deren Überschuss verkauft wird",
    "eg_promo": True,

    "tldr": [
        "Die OeMAG kauft Ihren Überschuss zum monatlichen Marktpreis: November 2026 14,874 Cent je kWh (wie im "
        "Oktober), September 10,168 Cent, Juli 6,146 Cent. Keine Bindung, aber starke Schwankung.",
        "Energieversorger zahlen je nach Modell rund 4 bis 11 Cent (Stand November 2025), meist nur mit "
        "gekoppeltem Strombezugsvertrag und Mindestlaufzeit.",
        f"In der EBZ-Energiegemeinschaft bekommen Sie {E} Cent netto je kWh, die ein Mitglied in derselben "
        f"Viertelstunde verbraucht, abzüglich {SV} Cent Servicegebühr. Der Rest geht weiter an die OeMAG. Den "
        "Netzentgelt-Rabatt gibt es nur im Nahbereich, nicht beim österreichweiten Teilen.",
        "Seit Oktober 2026 dürfen Sie Strom per Peer-to-Peer-Vertrag direkt an einen Nachbarn verkaufen, vorerst nur "
        "beim selben Netzbetreiber. Mit der Mehrfachteilnahme lassen sich bis zu 5 Modelle je Zählpunkt kombinieren.",
        "Einnahmen aus bis zu 12.500 kWh Einspeisung im Jahr sind für Privatpersonen einkommensteuerfrei (Anlage bis "
        "35 kWp). Mehr als jeder Tarif bringt aber der Eigenverbrauch: rund 32 Cent je kWh.",
    ],
    "kpis": [
        ("14,874 ct", "OeMAG-Marktpreis November 2026"),
        ("4 bis 11 ct", "Versorgertarife (Stand November 2025)"),
        (f"{E} ct", "Vergütung EBZ-Energiegemeinschaft, netto"),
        ("bis 5", "Bürgerenergie-Modelle je Zählpunkt kombinierbar"),
    ],

    "sections": [
        ("Strom verkaufen mit Photovoltaik: die vier Wege im Überblick", "ueberblick", f"""
<p><b>Strom verkaufen mit Photovoltaik heißt: Sie geben den Solarstrom, den Sie nicht selbst verbrauchen,
gegen Vergütung an einen Abnehmer ab.</b> Bei Privatanlagen ist das fast immer die Überschusseinspeisung:
Erst versorgt die Anlage Ihr Haus und den Speicher, nur der Rest wird verkauft. Die Volleinspeisung, bei der
der gesamte Strom verkauft wird, rechnet sich bei Vergütungen unter dem Bezugspreis für neue Privatanlagen
kaum noch.</p>
{A.table(
    ["Weg", "Preis je kWh", "Bindung", "Was Sie wissen müssen"],
    [
        ["OeMAG-Marktpreis", "monatlich: 6,146 ct (Juli 2026) bis 14,874 ct (Oktober und November 2026)",
         "keine", "Abnahme bis 500 kWp gesetzlich gesichert, Preis schwankt"],
        ["Energieversorger", "rund 4 bis 11 ct (Stand November 2025), fix oder variabel",
         "meist 12 Monate, oft an den Strombezug gekoppelt", "Gesamtpaket aus Einspeise- und Bezugstarif zählt"],
        ["Energiegemeinschaft", f"in der Gemeinschaft fix, z. B. EBZ-Energiegemeinschaft {E} ct netto abzüglich {SV} ct Servicegebühr",
         "laut Konditionen der Gemeinschaft", "nur die zeitgleich verbrauchte Menge, Rest an OeMAG oder Versorger"],
        ["Peer-to-Peer-Vertrag", "frei vereinbar, auch 0 ct", "Mustervertrag unbefristet, 2 Wochen Kündigungsfrist für Haushalte",
         "seit Oktober 2026, vorerst nur beim selben Netzbetreiber"],
    ],
    hl_cols=(1,),
)}
<p>Für größere Anlagen gibt es zusätzlich die Direktvermarktung über einen Energiehändler an der Börse. Für
Anlagen über 500 kWp ist das der Standardweg, für private Dachanlagen spielt sie praktisch keine Rolle.
Wichtig für die Einordnung: Jede selbst genutzte Kilowattstunde ersetzt Netzstrom für rund 32 Cent. Das
ist mehr, als jeder der vier Wege für eine verkaufte Kilowattstunde zahlt. Ein
{a('/stromspeicher-preis/', 'Stromspeicher')} ist deshalb oft der erste Schritt, der Verkauf die Lösung für
den Rest.</p>
"""),
        ("OeMAG: Strom verkaufen zum Marktpreis", "oemag", f"""
<p><b>Die OeMAG (Abwicklungsstelle für Ökostrom) ist gesetzlich verpflichtet, Strom aus Photovoltaikanlagen
bis 500 kWp zum Marktpreis abzunehmen.</b> Der Marktpreis wird seit 2024 monatlich im Nachhinein aus den
Börsenpreisen berechnet. Er darf den Quartalsmarktpreis der E-Control nicht überschreiten und nicht unter
60 Prozent davon fallen.</p>
{A.table(
    ["Monat", "OeMAG-Marktpreis Photovoltaik je kWh", "Einordnung"],
    [
        ["Juli 2026", "6,146 ct", "an der Untergrenze des Korridors"],
        ["September 2026", "10,168 ct", "nahe der Obergrenze des dritten Quartals (10,923 ct)"],
        ["Oktober 2026", "14,874 ct", "an der Obergrenze des vierten Quartals"],
        ["November 2026", "14,874 ct", "aktueller Wert, ebenfalls an der Obergrenze"],
    ],
    hl_cols=(1,),
)}
<p>Die Obergrenze im vierten Quartal ergibt sich aus dem Quartalsmarktpreis von 15,282 Cent minus 0,408 Cent
Ausgleichsenergie. Von Juli bis November 2026 schwankte der Wert damit um rund 8,7 Cent. Für Ihre Einnahmen
zählt vor allem der Sommer, denn eine PV-Anlage erzeugt den meisten Überschuss im Sommerhalbjahr, wenn die
Börsenpreise mittags oft niedrig sind.</p>
<p>Der Vorteil der OeMAG: kein gekoppelter Stromliefervertrag, keine Grundgebühr, freie Wahl des
Stromlieferanten. Sie ist das Auffangnetz, das auch dann bleibt, wenn Sie zusätzlich einer
Energiegemeinschaft beitreten. Wie der Tarif genau berechnet wird, steht im Ratgeber
{a('/oemag-einspeisetarif/', 'OeMAG-Einspeisetarif')}, die laufenden Werte unter {a('marktpreis', 'Marktpreis 2026')}.</p>
<p><small>Stand Dezember 2026. Quelle: oem-ag.at/de/marktpreis (November 2026, abgerufen am 17. Dezember 2026)
und e-control.at (Quartalsmarktpreise). Der Wert wird jeden Monat neu veröffentlicht.</small></p>
"""),
        ("Energieversorger mit eigenem Einspeisetarif", "versorger", f"""
<p>Viele Energieversorger kaufen PV-Überschuss mit eigenen Tarifen an, als Fixpreis für meist 12 Monate oder
variabel gekoppelt an den OeMAG-Marktpreis, teils mit Bonus, teils mit Abschlag. Die Spanne lag zuletzt bei
rund 4 bis 11 Cent je kWh (Stand November 2025). Ein Fixpreis schützt vor Monaten wie Juli 2026, bringt aber
nichts, wenn der Marktpreis wie im Herbst 2026 auf fast 15 Cent steigt.</p>
<p>Die Falle steckt meist im Kleingedruckten: Gute Einspeisetarife setzen oft voraus, dass Sie auch Ihren
Reststrom beim selben Anbieter beziehen. Dann zählt das Gesamtpaket aus Einspeise- und Bezugstarif. Prüfen
Sie vor dem Abschluss:</p>
<ul>
  <li>Fixpreis oder variabel, und bei variabel: Bonus oder Abschlag auf den Marktpreis?</li>
  <li>Mindestlaufzeit und Kündigungsfrist</li>
  <li>Kopplung an den Strombezug und dessen Preis</li>
  <li>Grundgebühr oder Verwaltungspauschale</li>
</ul>
{A.box("Bei 10 kWp mit Speicher bleiben oft nur 5.000 bis 6.500 kWh Einspeisung im Jahr. Ein Cent Unterschied "
       "je kWh macht dann 50 bis 65 Euro im Jahr aus, eine Grundgebühr von 5 Euro im Monat kostet 60 Euro.",
       label="Rechenhilfe:")}
<p>Für den Vergleich eignet sich der Tarifkalkulator der E-Control, der Bezug und Einspeisung gemeinsam
rechnet. Die Modelle im Detail vergleicht der Ratgeber
{a('/einspeisetarif-fuer-photovoltaik/', 'Einspeisetarif für Photovoltaik')}.</p>
"""),
        ("Energiegemeinschaft: PV-Strom an Nachbarn verkaufen", "energiegemeinschaft", f"""
<p><b>In einer Energiegemeinschaft verkaufen Sie Ihren Überschuss zu einem fix vereinbarten Preis an andere
Mitglieder.</b> Zugeordnet wird nur die Menge, die ein Mitglied in derselben Viertelstunde verbraucht. Was die
Gemeinschaft nicht abnimmt, vergütet wie bisher Ihr Abnahmevertrag bei der OeMAG oder dem Versorger. Sie
müssen diesen Vertrag also nicht kündigen.</p>
<h3>Die EBZ-Energiegemeinschaft</h3>
<p>EBZ Energie betreibt eine eigene Erneuerbare-Energie-Gemeinschaft (EEG). Für eingespeisten Strom, der in der
Gemeinschaft verbraucht wird, bekommen Sie {E} Cent netto je kWh. Die Servicegebühr von {SV} Cent fällt
ausschließlich auf die über die Gemeinschaft bezogene bzw. gehandelte Menge an, abzüglich Gebühr bleiben also
{NETTO} Cent je verkaufter kWh. Wer selbst Strom aus der Gemeinschaft bezieht, zahlt {EBZ_EG['bezug_str']} Cent
netto. Ihr Stromliefervertrag bleibt bestehen, Registrierung und Abrechnung laufen über energyfamily (Stand der
Konditionen: {EBZ_EG['stand']}, netto exkl. Steuern und Abgaben).</p>
<h3>Netzentgelt-Rabatt: nur im Nahbereich</h3>
<p>Weil die EBZ-Energiegemeinschaft eine EEG ist, muss Ihr Zählpunkt im Nahbereich der Gemeinschaft liegen. Das
prüft der Netzbetreiber bei der Anmeldung. Im Nahbereich sinkt für den bezogenen Gemeinschaftsstrom der
Netzarbeitspreis: bis Ende 2026 um 57 Prozent im Lokalbereich (gleicher Trafo, meist rund 1 km), um 28 Prozent im
Regionalbereich (gleiches Umspannwerk, rund 30 km) und um bis zu 64 Prozent auf den Netzebenen 4 und 5. Den
Vorteil hat der Abnehmer beim Bezug, nicht der Erzeuger beim Verkaufspreis. Die Höhe ab 2027 legt die
E-Control per Verordnung fest.</p>
<h3>Österreichweit teilen: möglich, aber ohne Rabatt</h3>
<p>Strom mit Verwandten in einem anderen Bundesland zu teilen, etwa mit der Tante in Wien, geht über eine
{a('/buergerenergiegemeinschaft/', 'Bürgerenergiegemeinschaft')} (BEG). Dort gibt es keinen
Netzentgelt-Rabatt, der vereinbarte Preis gilt trotzdem. In der Übergangsphase seit Oktober 2026 lassen sich neue
Zuordnungen laut Koordinationsstelle vorübergehend nur mit Zählpunkten beim selben Netzbetreiber umsetzen,
netzübergreifend voraussichtlich ab April 2027. Andere Gemeinschaften zahlen Erzeugern rund 7 bis 10 Cent je
kWh, die Übersicht steht im {a('/energiegemeinschaft-vergleich/', 'Energiegemeinschaft-Vergleich')}.</p>
{A.cta("Überschuss in die EBZ-Energiegemeinschaft verkaufen",
       f"{E} Cent netto je kWh, Ihr Stromliefervertrag und Ihr OeMAG-Vertrag bleiben. Konditionen, "
       "Rechenbeispiel und Online-Anmeldung finden Sie auf unserer Seite zur Energiegemeinschaft.",
       primary=("eg_privat", "Konditionen und Anmeldung"), secondary=("kontakt", "Beratung anfragen"))}
"""),
        ("Peer-to-Peer: Strom direkt an eine Person verkaufen", "peer-to-peer", f"""
<p><b>Seit Oktober 2026 dürfen Sie Ihren PV-Strom mit einem Peer-to-Peer-Vertrag (P2P) direkt an eine andere
Person oder einen Betrieb verkaufen oder verschenken.</b> Grundlage ist das Elektrizitätswirtschaftsgesetz
(ElWG, § 6 Abs. 1 Z 124). Es braucht keinen Verein und keine Rechtsform, zwei Zählpunkte reichen, Gewinnabsicht
ist erlaubt. Den Preis legen Sie selbst fest, auch null Cent.</p>
<ul>
  <li><b>Voraussetzungen:</b> Smart Meter bei allen Beteiligten, Anmeldung über das EDA-Portal bzw. Zustimmung
  im Webportal des Netzbetreibers. Geteilt wird viertelstündlich.</li>
  <li><b>Übergangsphase:</b> Vorerst nur zwischen Zählpunkten beim selben Netzbetreiber, netzübergreifend
  voraussichtlich ab April 2027.</li>
  <li><b>Netzentgelt:</b> Bis Ende 2026 kein Rabatt für P2P, der Abnehmer zahlt Netzentgelte und Abgaben weiter
  voll. Reduzierte Netzentgelte im Nahbereich sind nach heutigem Stand ab 1. Jänner 2027 vorgesehen, die Höhe
  legt die E-Control fest.</li>
  <li><b>Aufwand:</b> Sie stellen dem Abnehmer eine Rechnung auf Basis der Messdaten. Bei mehreren Abnehmern
  wird das schnell aufwendig.</li>
</ul>
<p>P2P passt, wenn Sie Strom gezielt einer bestimmten Person zukommen lassen wollen. Ein garantiert höherer
Erlös als bei der OeMAG ist es nicht. Alle Details im Ratgeber {a('/peer-to-peer-strom/', 'Peer-to-Peer-Strom')}.</p>
"""),
        ("Rechenbeispiel: Was eine 10-kWp-Anlage mit dem Überschuss verdient", "rechenbeispiel", f"""
<p>Eine 10-kWp-Anlage erzeugt in Österreich rund 10.000 kWh im Jahr. Mit Speicher bleiben im Beispiel
6.000 kWh Überschuss zum Verkaufen.* Davon werden 2.000 kWh in einer Gemeinschaft bzw. per P2P zeitgleich
verbraucht, der Rest geht an die OeMAG.* Weil der Marktpreis jeden Monat anders ist, rechnen wir mit zwei
Extremen: dem Juli-Wert für das ganze Jahr und dem Oktober- bzw. November-Wert für das ganze Jahr.</p>
{A.table(
    ["Weg für 6.000 kWh Überschuss*", "mit OeMAG-Wert Juli 2026 (6,146 ct)", "mit OeMAG-Wert Okt./Nov. 2026 (14,874 ct)"],
    [
        ["Alles an die OeMAG", "rund 369 €", "rund 892 €"],
        [f"2.000 kWh EBZ-Energiegemeinschaft ({NETTO} ct nach Servicegebühr), Rest OeMAG", "rund 416 €", "rund 765 €"],
        ["2.000 kWh Peer-to-Peer zu 12 ct (Beispielpreis), Rest OeMAG", "rund 486 €", "rund 835 €"],
        ["Alles an einen Versorger zu 4 bis 11 ct (Fixpreis)", "240 bis 660 €", "240 bis 660 €"],
        ["Zum Vergleich: dieselbe Menge selbst verbraucht (32 ct)", "rund 1.920 €", "rund 1.920 €"],
    ],
    hl_cols=(1, 2),
)}
<p>Das Ergebnis ist ehrlich gemischt: Bei niedrigem Marktpreis bringen Energiegemeinschaft und P2P mehr als die
OeMAG, bei hohem Marktpreis weniger. Der Vorteil der Gemeinschaft liegt im planbaren Preis und für Mitglieder,
die selbst beziehen, im günstigeren Gemeinschaftsstrom und im Netzentgelt-Rabatt im Nahbereich. Die letzte Zeile
zeigt den größten Hebel: Selbst verbrauchter Strom ist zwei- bis fünfmal so viel wert wie verkaufter. Mit einem
{a('batteriespeicher', 'Batteriespeicher')}, einer Wallbox oder einer Wärmepumpe schrumpft der Überschuss und
der Ertrag steigt.</p>
<p><small>*Rechenbeispiel mit Annahmen, Stand Dezember 2026: 10.000 kWh Ertrag, 6.000 kWh Überschuss, 2.000 kWh
zeitgleich in Gemeinschaft oder P2P verbraucht, OeMAG-Wert jeweils für das ganze Jahr angesetzt (in der Praxis
mischen sich die Monate), EBZ-Konditionen netto, Servicegebühr auf die verkaufte Menge, P2P-Preis 12 Cent als
Beispiel, Bezugspreis 32 Cent brutto. Steuern nicht berücksichtigt.</small></p>
"""),
        ("Kombinieren statt entscheiden: Mehrfachteilnahme", "kombinieren", f"""
<p><b>Sie müssen sich nicht für einen Weg entscheiden.</b> Seit dem ElWG darf jeder Zählpunkt an bis zu fünf
Bürgerenergie-Modellen gleichzeitig teilnehmen, etwa an einer lokalen EEG und einer österreichweiten BEG oder
einem P2P-Vertrag. Über einen Teilnahmefaktor legen Sie fest, welcher Anteil wohin geht. In Summe sind höchstens
100 Prozent möglich, der Faktor lässt sich einmal täglich ändern.</p>
{A.net([
    ("☀", "Eigenverbrauch zuerst", "Haus, Speicher, Wallbox und Wärmepumpe nutzen den Solarstrom direkt"),
    ("⌂", "EBZ-Energiegemeinschaft", f"Nachbarn im Nahbereich zahlen {E} ct, Rabatt beim Netzentgelt für Abnehmer"),
    ("◎", "BEG oder Peer-to-Peer", "Familie oder Betrieb, auch außerhalb des Nahbereichs, ohne Netzentgelt-Rabatt"),
    ("€", "OeMAG als Auffangnetz", "nimmt jeden Rest zum Monatsmarktpreis ab, ohne Bindung"),
], "Ihr Überschuss in Stufen",
   "Was eine Stufe nicht aufnimmt, geht automatisch in die nächste. Der Abnahmevertrag für den Rest bleibt.")}
<p>In der Praxis bewährt sich diese Reihenfolge: zuerst den Eigenverbrauch maximieren, dann der lokalen
Gemeinschaft beitreten, Familie oder Betrieb bei Bedarf per BEG oder P2P ergänzen und den Rest der OeMAG
überlassen. Ein Energiemanagementsystem hilft, den Eigenverbrauch zu steuern, mehr dazu unter
{a('ems', 'Energiemanagementsystem')}.</p>
"""),
        ("Was zuerst zu tun ist: Reihenfolge und Steuern", "ablauf", f"""
{A.steps([
    ("Netzzutritt und Zählpunkt",
     "Vor der Inbetriebnahme stellt der Fachbetrieb den Netzzutrittsantrag. Nach der Prüfung erhalten Sie die "
     "Zählpunktnummer, die Sie für jeden Abnahmevertrag brauchen."),
    ("Abnahmevertrag für den Überschuss abschließen",
     "Klären Sie vor der Inbetriebnahme, wer den Überschuss abnimmt: OeMAG zum Marktpreis oder ein Versorger. "
     "Dieser Vertrag bleibt das Auffangnetz für alles, was keine Gemeinschaft abnimmt."),
    ("Smart Meter mit Viertelstundenwerten",
     "Energiegemeinschaft und P2P funktionieren nur mit einem Smart Meter, der Viertelstundenwerte liefert und "
     "für die Gemeinschaft freigegeben ist."),
    ("Der Energiegemeinschaft beitreten",
     "Für die EBZ-Energiegemeinschaft: Registrierungslink öffnen, bei energyfamily registrieren, Daten mit der "
     "33-stelligen Zählpunktnummer ergänzen, Teilnahme bestätigen. Nach der Freigabe durch den Netzbetreiber "
     "sind Sie dabei."),
    ("Weitere Modelle ergänzen",
     "Bei Bedarf eine BEG oder einen P2P-Vertrag dazunehmen und den Teilnahmefaktor festlegen."),
])}
<h3>Steuern beim Stromverkauf</h3>
<p>Einkünfte aus der Einspeisung von bis zu 12.500 kWh im Jahr sind für Privatpersonen einkommensteuerfrei,
wenn die Anlage höchstens 35 kWp Engpassleistung und 25 kW Anschlussleistung hat (§ 3 Abs. 1 Z 39 EStG laut
Finanzministerium). Wer mehr einspeist, versteuert nur die Menge darüber. Umsatzsteuerlich gilt der Betreiber
bei Überschusseinspeisung als Unternehmer, bis 55.000 Euro Jahresumsatz greift die Kleinunternehmerregelung.
Wie Einnahmen aus einem P2P-Vertrag behandelt werden, ist offiziell noch nicht beschrieben; anders als bei EEG
und BEG ist der P2P-Vertrag laut Koordinationsstelle nicht von der Gewerbeordnung ausgenommen.</p>
{A.box("Dieser Abschnitt ersetzt keine Steuerberatung. Bei Anlagen über 35 kWp, bei regelmäßigem Verkauf "
       "an mehrere Abnehmer oder bei gewerblicher Nutzung klären Sie die Details mit Ihrer Steuerberatung.",
       label="Hinweis:")}
{A.cta("Anlage, Speicher und Stromverkauf aus einer Hand",
       "Wir planen Ihre PV-Anlage auf hohen Eigenverbrauch, erledigen den Netzzutritt und zeigen Ihnen, welcher "
       "Abnehmer für Ihren Überschuss passt, inklusive EBZ-Energiegemeinschaft.",
       primary=("kontakt", "Kostenlose Beratung"), secondary=("eg_privat", "Zur EBZ-Energiegemeinschaft"))}
"""),
        ("Fazit: Erst selbst nutzen, dann klug verkaufen", "fazit", f"""
<p>Wer Strom mit Photovoltaik verkaufen will, hat 2026 vier Wege: die OeMAG zum Marktpreis (November 2026:
14,874 Cent, Juli: 6,146 Cent), Versorger mit 4 bis 11 Cent und Bindung, Energiegemeinschaften mit fixem Preis
und seit Oktober 2026 den Peer-to-Peer-Vertrag. Keiner davon zahlt garantiert mehr als die anderen, aber sie
lassen sich kombinieren. Die OeMAG bleibt das Auffangnetz, die Gemeinschaft bringt einen planbaren Preis und im
Nahbereich günstigeren Strom für die Abnehmer. Wenn Ihr Zählpunkt im Nahbereich liegt, können Sie der
EBZ-Energiegemeinschaft direkt beitreten.</p>
<p>{eg_anmelden("Der EBZ-Energiegemeinschaft beitreten", cls="btn btn--primary")}</p>
"""),
    ],

    "partner": {
        "h2": "Ihr Partner für Photovoltaik und Stromverkauf: EBZ Energie",
        "toc": "Ihr Partner: EBZ Energie",
        "text": ("EBZ Energie aus Villach plant und montiert Photovoltaikanlagen mit Speicher in Kärnten und der "
                 "Steiermark, mit zertifizierten Fachkräften und über 300 dokumentierten Projekten. Mit der "
                 "EBZ-Energiegemeinschaft bieten wir Ihnen einen festen Abnehmer für Ihren Überschuss und beraten "
                 "zu Peer-to-Peer, gemeinschaftlicher Erzeugungsanlage und OeMAG."),
        "grid": [
            ("Eigene Energiegemeinschaft", f"{E} ct netto je verkaufter kWh, Anmeldung online über energyfamily."),
            ("Eigenverbrauch zuerst", "Speicher, Wallbox und Wärmepumpe so geplant, dass wenig Überschuss bleibt."),
            ("Netzzutritt inklusive", "Zählpunkt, Fertigstellungsmeldung und Förderantrag aus einer Hand."),
            ("Ehrlich gerechnet", "Vergleich mit Ihrer tatsächlichen Einspeisemenge und dem aktuellen Marktpreis."),
        ],
    },

    "faq": [
        ("Wie kann ich Strom aus meiner Photovoltaikanlage verkaufen?",
         "Über vier Wege: an die OeMAG zum monatlichen Marktpreis, an einen Energieversorger mit eigenem "
         "Einspeisetarif, in einer Energiegemeinschaft an andere Mitglieder oder seit Oktober 2026 per "
         "Peer-to-Peer-Vertrag direkt an eine Person. Die Wege lassen sich kombinieren, die OeMAG nimmt den Rest ab."),
        ("Wie viel bekomme ich für eingespeisten PV-Strom?",
         "Bei der OeMAG für November 2026 14,874 Cent je kWh, im September 2026 10,168 Cent, im Juli 2026 6,146 "
         "Cent. Versorger zahlen rund 4 bis 11 Cent (Stand November 2025), Energiegemeinschaften rund 7 bis 10 "
         f"Cent, die EBZ-Energiegemeinschaft {E} Cent netto abzüglich {SV} Cent Servicegebühr."),
        ("Muss ich den OeMAG-Vertrag kündigen, wenn ich einer Energiegemeinschaft beitrete?",
         "Nein. Die Gemeinschaft übernimmt nur die Menge, die ein Mitglied in derselben Viertelstunde verbraucht. "
         "Den restlichen Überschuss vergütet weiterhin Ihr OeMAG- oder Versorgervertrag. Auch Ihr "
         "Stromliefervertrag bleibt bestehen."),
        ("Bekomme ich beim österreichweiten Teilen einen Netzentgelt-Rabatt?",
         "Nein. Den Rabatt gibt es nur im Nahbereich, bis Ende 2026 für Mitglieder lokaler oder regionaler "
         "Erneuerbare-Energie-Gemeinschaften (57 Prozent lokal, 28 Prozent regional). Österreichweites Teilen in "
         "einer Bürgerenergiegemeinschaft ist möglich, aber ohne Rabatt, netzübergreifend voraussichtlich ab April 2027."),
        ("Lohnt sich die Energiegemeinschaft mehr als die OeMAG?",
         f"Das hängt vom Monat ab. Mit {NETTO} Cent nach Servicegebühr liegt die EBZ-Energiegemeinschaft über dem "
         "Juli-Wert der OeMAG (6,146 Cent) und unter dem Wert von Oktober und November 2026 (14,874 Cent). Ihr "
         "Vorteil sind der fixe Preis und günstiger Gemeinschaftsstrom für Mitglieder, die selbst beziehen."),
        ("Darf ich Strom an meinen Nachbarn verkaufen?",
         "Ja, seit Oktober 2026 mit einem Peer-to-Peer-Vertrag oder über eine Energiegemeinschaft. Beim "
         "Peer-to-Peer-Vertrag legen Sie den Preis selbst fest, beide brauchen einen Smart Meter, und vorerst müssen "
         "beide Zählpunkte beim selben Netzbetreiber sein."),
        ("Muss ich Einnahmen aus dem Stromverkauf versteuern?",
         "Einkünfte aus bis zu 12.500 kWh Einspeisung pro Jahr sind für Privatpersonen einkommensteuerfrei, wenn "
         "die Anlage höchstens 35 kWp und 25 kW Anschlussleistung hat. Für P2P-Verkäufe gibt es noch keine "
         "offizielle Beschreibung, klären Sie diese mit Ihrer Steuerberatung."),
        ("Was muss ich vor der Inbetriebnahme erledigen?",
         "Netzzutrittsantrag stellen, Zählpunktnummer abwarten und einen Abnahmevertrag für den Überschuss "
         "abschließen, etwa bei der OeMAG. Für Energiegemeinschaft und Peer-to-Peer brauchen Sie zusätzlich einen "
         "Smart Meter mit Viertelstundenwerten. Netzzutritt und Anmeldung übernimmt bei EBZ Energie der Fachbetrieb."),
    ],

    "author_note": ("Mario Zintl führt die EBZ Energie GmbH in Villach, die Photovoltaik mit Speicher plant und die "
                    "EBZ-Energiegemeinschaft betreibt. Die Marktpreise in diesem Ratgeber werden monatlich geprüft, "
                    "Stand Dezember 2026. Keine Rechts- oder Steuerberatung, maßgeblich sind ElWG, die "
                    "Veröffentlichungen von OeMAG und E-Control und Ihre Steuerberatung."),
    "sources": [
        ("OeMAG: Marktpreis", "https://www.oem-ag.at/de/marktpreis/"),
        ("E-Control: Marktpreis nach Ökostromgesetz",
         "https://www.e-control.at/marktteilnehmer/oeko-energie/marktpreis"),
        ("Koordinationsstelle für Energiegemeinschaften: FAQs zum ElWG",
         "https://energiegemeinschaften.gv.at/faqs-zum-elwg/"),
        ("Koordinationsstelle für Energiegemeinschaften: Peer-to-Peer-Verträge",
         "https://energiegemeinschaften.gv.at/peer-to-peer-vertraege/"),
        ("Koordinationsstelle für Energiegemeinschaften: Mehrfachteilnahme",
         "https://energiegemeinschaften.gv.at/mehrfachteilnahme/"),
        ("BMF: Photovoltaik bei Privatpersonen, Überschusseinspeisung",
         "https://www.bmf.gv.at/themen/klimapolitik/steuerliche-aspekte-bei-photovoltaikanlagen-von-privatpersonen/ueberschusseinspeisung.html"),
    ],
    "related": [
        ("eg_privat", "EBZ-Energiegemeinschaft: Konditionen und Anmeldung"),
        ("/oemag-einspeisetarif/", "OeMAG-Einspeisetarif 2026"),
        ("/peer-to-peer-strom/", "Peer-to-Peer-Strom an Nachbarn"),
        ("/stromspeicher-preis/", "Stromspeicher Preis 2026"),
    ],
    "cta": {
        "h3": "Wohin mit Ihrem Überschuss?",
        "text": "Wir zeigen Ihnen, welcher Abnehmer zu Ihrer Anlage passt, inklusive EBZ-Energiegemeinschaft.",
        "primary": ("kontakt", "Kostenlose Beratung"),
    },
    "final_h2": "Mehr aus Ihrem Sonnenstrom machen",
    "final_text": ("Kostenlose Erstberatung, ehrliche Zahlen und ein Team aus Villach, das Planung, "
                   "Montage, Netzzutritt und Energiegemeinschaft aus einer Hand übernimmt."),
}
