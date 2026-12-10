# HPMC and OSA formulation decisions

Stefan Traublinger. Research report, version 1.0, document dated 10 December 2026.

The report asks which additional information would resolve a specified bread formulation choice. Determining a nondominated set need not identify a single preferred recipe: a volume–hardness trade-off can retain two formulations. This is a separate secondary analysis of five selected source families. It contains no new baking experiments and has not undergone external peer review.

| File | Purpose |
|---|---|
| `Informationsgrenzen_HPMC_OSA_DE_1.0.pdf` | Eight-page German reference report, with English abstract and source footnotes |
| `Information_limits_HPMC_OSA_EN_1.0.pdf` | Complete eight-page English translation, with source footnotes |
| `Strukturhilfen_Begleitmaterial_1.0.zip` | Editable DE/EN texts, selected inputs, analysis programs, results, provenance and release checks |
| `Zenodo_Metadaten_DE_EN_1.0.md` | Deposit preparation and intended three-file Zenodo list |

Extract the supplementary ZIP into its own directory, then run with Python 3.12 and no third-party packages:

```sh
python run_reproduction.py
python verification/verify_package_integrity.py
```

All 13 selected programs reproduce 53 result files byte for byte; the corrected inventory checker passes 11 regression cases. Scientific sections 1–6, source notes, the 18 inputs, corrected reproduction driver and 53 result files are unchanged from the checked 0.9.1 draft. Ten of the 13 scientific programs now explicitly specify UTF-8 text handling and LF JSON output; their calculation logic is unchanged. Version 1.0 changes release identifiers, status wording and supporting documentation. The optional additional numerical audit requires SciPy and is separate from the standard-library reproduction entry point. Internal checks do not constitute peer review or experimental validation.

Zenodo archive identifier: DOI 10.5281/zenodo.24876508. The Zenodo record states the actual publication status and date. Preparing version 1.0 and storing it in this branch does not itself publish the Zenodo record or create a GitHub release. The report claims no new general Pareto method or validated wheat–pearl millet formulation. AI assistance including translation and editorial comparison is disclosed. See the supplement's README and rights/provenance statement for scope and licensing.

Die Zenodo-Dateiliste umfasst die beiden Haupt-PDFs und das gemeinsame Begleit-ZIP. Die deutsche Fassung bleibt der Bezugstext. Die frühere Monografie und der Bericht über Rezepturpakete behalten ihre eigenen Veröffentlichungskennungen. Frühere Entwurfsdateien bleiben in der Git-Historie nachvollziehbar. Die tatsächliche Veröffentlichung ist ein eigener Freigabeschritt.

The additional critical check reproduces all 53 result files under two simulated Windows-style text-I/O defaults. This is not a full Windows operating-system test. A separate endpoint enumeration confirms the declared possible and always-nondominated sets for all 39 main configurations using 64,799 assignments. The PDFs are unchanged. See verification/CRITICAL_CHECK_1.0.md and the executable checks inside the supplement. This corrected prepublication state retains version 1.0.
