# HPMC and OSA formulation decisions

Stefan Traublinger. Publication draft 0.9.1, 10 December 2026.

The report asks which additional information would resolve a specified bread formulation choice. Determining a nondominated set need not identify a single preferred recipe: a volume–hardness trade-off can retain two formulations. This is a separate secondary analysis of five selected source families. It contains no new baking experiments and has not undergone external peer review.

| File | Purpose |
|---|---|
| `Informationsgrenzen_HPMC_OSA_DE_0.9.1.pdf` | Eight-page German reference report, with English abstract and source footnotes |
| `Information_limits_HPMC_OSA_EN_0.9.1.pdf` | Complete eight-page English translation, with source footnotes |
| `Strukturhilfen_Begleitmaterial_0.9.1.zip` | Editable DE/EN texts, selected inputs, analysis programs, results, provenance and final-check report |
| `Zenodo_Metadaten_DE_EN_0.9.1.md` | German/English deposit preparation and intended three-file Zenodo list |

Extract the supplementary ZIP into its own directory, then run with Python 3.12 and no third-party packages:

```sh
python run_reproduction.py
python verification/verify_package_integrity.py
```

All 13 selected programs reproduce 53 result files byte for byte; the corrected inventory checker passes 11 regression cases. Original inputs, 39 main configurations and scientific results are unchanged from 0.9. Both texts add an explicit xanthan comparison demonstrating the dependence on the selected candidate set. Different water and mixing conditions prevent an isolated chemical-superiority claim. The optional additional numerical audit requires SciPy; it is separate from the standard-library reproduction entry point. Internal checks do not constitute peer review or experimental validation.

DOI 10.5281/zenodo.24876508 is reserved for the existing Zenodo draft, not yet registered as a publication. Draft editor: https://zenodo.org/uploads/24876508 . No journal acceptance, new general Pareto method or validated wheat–pearl millet formulation is claimed. AI assistance including translation and editorial comparison is disclosed. See the supplement's README and rights/provenance statement for scope and licensing.

Für die spätere Zenodo-Dateiliste sind genau die beiden Haupt-PDFs und das gemeinsame Begleit-ZIP vorgesehen. Die deutsche Fassung bleibt der Bezugstext. Der Bericht ist ein unveröffentlichter Entwurf; die Vorarbeiten behalten ihre eigenen Veröffentlichungskennungen. Frühere Entwurfsdateien bleiben in der Git-Historie nachvollziehbar.
