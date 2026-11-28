# Deutsche Buchfassung: Berichtigung vom 28. November 2026

Autor: Stefan Traublinger. Buchfassung1.1, Berichtigungsstand1.1-r20261128.
Vorbereitete Repository-Verpackung1.1.0.

Die neue Ablage enthält die berichtigte deutsche Lesefassung als PDF, DOCX
und EPUB, den öffentlichen Prüfbericht und die entpackten Programme und
Nachweise des Korrekturbegleitmaterials. Der eingefrorene wissenschaftliche
Bestand unter `research/` bleibt unverändert einschließlich Herkunfts- und
Lizenzverzeichnissen. Die bisherigen Publikationsverweise bleiben erhalten.

## Nachweise

Die Berichtigung stellt veränderte Fachbegriffe, Autorennamen und Formelzeichen
der abweichenden Kindle-Worddatei wieder her. Die GUM-Angabe[14] ist präzisiert,
zwei Mittelwertbalken sind als native OMML-Balken gesetzt und die beschnittene
Achsenbeschriftung von Abbildung8 ist aus denselben sechs Tabellenwerten neu
gezeichnet. Es werden keine neuen Experimente berichtet.

`python verify_book.py` prüft die vier Buch-/Berichtsdateien und das
Korrekturbegleitmaterial. Die 681 Bedingungen umfassen Referenzprüfsummen,
alle92 Formeln und1.027 Tabellenzellen, die Bibliografie und lokale EPUB-Ziele.
Die vollständige wissenschaftliche Reproduktion bleibt über
`python run_reproduction.py` erreichbar; ihre Eingaben und Geltungsgrenzen
sind in der bestehenden Dokumentation bezeichnet.

## GitHub und Zenodo

Ein Datei- bzw. Commit-Upload ist von einer GitHub-Release-Veröffentlichung
zu unterscheiden. Bei einem in Zenodo aktivierten Repository wird die
Archivierung durch einen veröffentlichten Release ausgelöst. Für die
vorliegende Vorbereitung wurde kein Release angelegt.

Die bisher dokumentierte DOI10.5281/zenodo.24378474 bezeichnet den
Monografie-Datensatz. Sie wird nicht als neue Software-DOI oder als bereits
vergebene DOI der berichtigten Buchdateien ausgegeben. Die gegenwärtige
Zenodo-Dateiliste und die Aktivierung eines neuen GitHub-Repositorys konnten
hier noch nicht bestätigt werden. Der vom Autor gemeldete Zenodo-Anschluss
wird durch diese Vorbereitung nicht verändert.

Offizielle Hinweise:

- https://help.zenodo.org/docs/github/archive-software/github-upload/
- https://help.zenodo.org/docs/github/describe-software/citation-file/

Die Komponentenlizenzen bleiben bestehen. Für das neue Korrekturbegleitmaterial
gilt dessen eigene Datei `LIZENZEN_UND_QUELLEN.md`; daraus folgt keine pauschale
Neulizenzierung des bisherigen Forschungsbestands.

## Bereits bestehende Ablage- und Startfehler des Nachtrags

Vier nachträglich unter `research/maltose_model_bounds_note_2026_11_23/`
abgelegte Dateien waren im ursprünglichen Manifest der Forschungsausgabe1.0
nicht enthalten. Die Integritätsprüfung wies sie deshalb als zusätzliche
Dateien zurück. Sie stehen nun unter
`followups/maltose_model_bounds_note_2026_11_23/`; ihr Datenpfad ist angepasst.
Die im Skript unvollständige und im README abweichende Quellprüfsumme sind
anhand des unveränderten Baseline-Manifests und des übereinstimmenden
Originalforschungsarchivs berichtigt. Alle14 Werte stimmen zusätzlich mit
der nominalen Baseline-Tabelle überein. Die Modell- und Optimierungsfunktionen
bleiben unverändert. Die Startkontrolle prüft das Laden beider Eingabereihen
und zwei nominale Exponentialanpassungen; sie ersetzt keinen vollständigen
neuen Lauf aller Crossover-Szenarien.
