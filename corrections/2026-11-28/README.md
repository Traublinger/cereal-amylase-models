# Korrekturbegleitmaterial zur deutschen Buchfassung

Autor: Stefan Traublinger. Buchfassung 1.1, Berichtigungsstand 28. November 2026.
Vorgeschlagene Zenodo-Versionsbezeichnung dieses Dateistands: **1.1-r20261128**.
Die Bezeichnung beschreibt den vorbereiteten Stand; sie behauptet keine bereits
veröffentlichte Zenodo-Version. Dieses Material ergänzt die wissenschaftliche
Rechenbasis und dokumentiert die Berichtigung der deutschen Lesefassung.

## Inhalt und Prüfumfang

Der öffentliche Prüfbericht erläutert Text-, Formel-, Quellen- und Satzkorrekturen.
`CHANGELOG.md` fasst sie zusammen. `nachweise/REFERENZPRUEFSUMMEN.json` enthält
Referenzabdrücke für alle 92 Word-Formeln, die Textblöcke des Hauptteils und der
Anhänge, alle 1.027 Zellen der 52 Tabellen, die 85 Bibliografietexte und die 92
unveränderten MathML-Bäume. Die Referenzen stammen aus der dokumentierten
Buchvorlage; berücksichtigt sind ausschließlich die präzisierte GUM-Angabe [14]
und die semantisch gleichen nativen Balken in Gleichung 3 und 42.

`nachweise/Referenzformeln_TeX.json` ist die getrennte Pandoc-Auslesung der
ursprünglichen Buchformeln. Sie dient dem vollständigen Abgleich mit den
TeX-Annotationen im EPUB. `Quellenabgleich_85_Positionen.csv` trennt vorhandene
Lesetiefe und neuen Quellenabruf. Es wird keine neue Volltextlektüre sämtlicher
85 Originalpublikationen behauptet.

Unter `qa/` liegen die dokumentierten neuen Läufe: acht wissenschaftliche
Prüfgruppen, 168 Formel-/Tabellenbedingungen und 650 Bedingungen der internen
Dateiprüfung. Die zusätzliche öffentliche Auslieferungsprüfung erzeugt ein
eigenes Protokoll mit ihrer tatsächlichen Bedingungszahl. Diese Prüfungen
gehören demselben KI-gestützten Projekt an. Sie ersetzen keine unabhängige
menschliche Doppelablesung, externe Fachbegutachtung oder neue Versuche.

Der öffentliche Bericht und die Word-Lesefassung wurden gerendert und gesichtet.
Die PDF-Lesefassung umfasst 104 Seiten. Für das umfließende EPUB gilt diese
feste Seitenzahl nicht. Abbildung 8 wurde aus den sechs unveränderten gerundeten
Kennzahlen der Tabelle 23 mit vollständig sichtbaren Beschriftungen neu gezeichnet.

## Öffentliche Auslieferungsprüfung wiederholen

Das Begleitmaterial-ZIP in ein eigenes Unterverzeichnis entpacken. Die drei
Buchformate und die Prüfbericht-PDF liegen als getrennte Dateien im übergeordneten
Upload-Verzeichnis. Mit Python 3.11 oder neuer und installiertem `lxml`:

```bash
python3 Getreideamylasen_Begleitmaterial_Berichtigung_2026-11-28/programme/verify_zenodo.py --book-dir .
```

Diesen Aufruf aus dem Verzeichnis der vier PDF-/Word-/EPUB-Dateien ausführen.
Der Prüfer prüft deren exakte Bytes, das Integritätsmanifest des Begleitmaterials,
alle referenzierten Word-Formeln und Textblöcke, sämtliche Tabellenzellen,
Literaturkennungen, EPUB-Elemente und lokalen Verweise. Die 52 logischen Tabellen
werden aus 100 schmalen EPUB-Darstellungsfeldern vollständig rekonstruiert.
Das erzeugte Protokoll steht in `qa/AUSLIEFERUNGSPRUEFUNG_ZENODO.json`.

`MANIFEST_SHA256.csv` beschreibt alle festen Begleitdateien. Das Manifest selbst
und das neu erzeugbare Auslieferungsprotokoll sind ausgenommen, damit sich die
Prüfung ohne einen selbstbezüglichen Prüfsummenkreis wiederholen lässt.
Der Prüfer ist kein vollständiger offizieller EPUBCheck und kein Kindle-Emulator.

## Grafik wiederherstellen

Mit zusätzlich installiertem Matplotlib:

```bash
python3 programme/figure8.py
```

Dies zeichnet ausschließlich die eigene Abbildung 8 aus den sechs in Tabelle 23
berichteten gerundeten Zahlen neu. Es rekonstruiert keine ursprüngliche
Produktkurve. Eine neue Softwareversion kann andere Grafikbytes erzeugen;
das ursprüngliche Manifest beschreibt weiterhin den ausgelieferten Stand.

## Wissenschaftliche Läufe wiederholen

Benötigt wird das gesonderte Originalarchiv
`Getreideamylasen_Rechenpaket_Fassung36_Arbeitsstand.zip` mit seiner bestehenden
wissenschaftlichen Python-Umgebung. Seine exakte Größe und SHA-256 stehen in
`nachweise/QUELLDATEIEN_SHA256.json`. Dieses historische Arbeitsarchiv ist hier
nicht nochmals enthalten. Es ist nicht mit einem eventuell bereits öffentlich
archivierten ausgewählten Rechenrelease gleichzusetzen.

```bash
python3 programme/recompute_research.py --archive /absoluter/Pfad/Getreideamylasen_Rechenpaket_Fassung36_Arbeitsstand.zip
```

Das Programm verifiziert Größe und SHA-256, arbeitet in einer temporären Kopie
und führt die beiden bezeichneten Prüfer von Manuskriptfassung 36 aus. Für
die vollständige wissenschaftliche Nachnutzung sind außerdem das bestehende
öffentliche Rechenmaterial und seine Herkunfts-/Lizenzzuordnung weiterzuführen.
Die historischen 1.572 Hackenberg-Szenariofits werden mit dieser Berichtigung
nicht sämtlich frisch optimiert. Neue Labor- oder Backversuche werden nicht
berichtet. Das Archiv wird nicht als veröffentlichungsfertiger Gesamtbestand
angeboten.

## Veröffentlichung und Zitation

Die vorhandene Zenodo-Dateiliste konnte bei der Vorbereitung nicht live gelesen
werden. Die Referenzprüfsummen bezeichnen die tatsächlich geprüften eigenen
Dateien, nicht einen behaupteten aktuellen Zenodo-Dateibestand. Dieses Paket
hat weder einen Entwurf noch eine Veröffentlichung angelegt.

Bei einem Versionsupdate verbleiben bereits benötigte wissenschaftliche Dateien
in ihrer Rolle; dieses Korrekturbegleitmaterial ersetzt sie nicht. Zenodo vergibt
die neue Versions-DOI. `CITATION.cff` enthält deshalb noch keine neue DOI und
kein vorweggenommenes Veröffentlichungsdatum. Nach der Veröffentlichung den
tatsächlichen Eintrag bzw. die von Zenodo angebotene Zitation verwenden.

Die neuen eigenen Beiträge stehen im im Buch genannten Umfang unter CC BY 4.0.
Die komponentenbezogene Abgrenzung steht in `LIZENZEN_UND_QUELLEN.md` und
`INHALTSRECHTE.csv`. Frühere Manuskriptkopien, die fehlerhafte Konvertierungsdatei,
fremde Original-PDFs und vollständige digitalisierte Produktreihen werden mit
diesem Begleitmaterial nicht erneut verteilt.
