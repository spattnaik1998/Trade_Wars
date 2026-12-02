# Who Can Walk Away? Export Dependence, Coercion and the Search for Other Buyers in Canada and Australia

**Sarthak Pattnaik, Chhayank Jain and Eugene Pinsky** · Department of Computer Science, Metropolitan College, Boston University

Code, data and LaTeX source for a paper that tests the claims of Soumaya Keynes and Chad P. Bown's
*How to Win a Trade War* (Simon & Schuster, 2026) on Canada and Australia, 2012–2026:

- which Canadian and Australian exports and imports are exposed to a single partner;
- how much trade finds other buyers when a market closes (2,224 lost markets, measured in tonnes);
- who paid for US tariffs in 2018–19 and 2025–26;
- China's restrictions on Australia (2020), China's measures on Canadian canola (2019, 2025) and US tariffs
  on Canada (2018, 2025).

The paper is in [`paper/main.pdf`](paper/main.pdf).

## Repository layout

```
notebooks/                 analysis, run in order
  01_data_acquisition.ipynb             API downloads: Census, BLS/FRED, BEA, UN Comtrade, StatCan, ABS, WDI (Google Colab)
  01a_bulk_local.ipynb                  slices BACI and CEPII Gravity into data/interim/ (run locally; needs the raw zips)
  02_panels_first_results.ipynb         effective tariffs, pass-through, 2025 shocks, backfilling
  02b_iteration2_fixes.ipynb            event study, import price indexes, trend-netted redirection (cells appended to 02)
  03_vulnerability_redirection_ml.ipynb exposure index, chokepoints, lost-market episodes, LightGBM + SHAP
  04_supply_adjusted_causal_robustness.ipynb  FAOSTAT supply adjustment, PPML difference-in-differences,
                                        randomisation inference, robustness
  05_revision_robustness.ipynb          checks added in the first revision: nine classifiers, exchange-rate,
                                        price and demand controls with fixed effects, Oster bounds, success
                                        thresholds and windows, pre-trend tests, triple difference,
                                        index validation, pass-through robustness
Raw/                       small raw inputs (Rauch classification, uncertainty indexes, USGS mineral data)
data/interim/baci/         BACI HS92 v202601 extracts, 2012-2024: flows involving Canada or Australia,
                           importer-level and product-level aggregates (built by notebook 01a)
data/interim/gravity/      CEPII Gravity v202211 extracts
nb01_outputs_part1/        API pulls from notebook 01 (large files excluded, see below)
nb02_outputs/, nb02_iter2_outputs/, nb03_outputs/, nb04_outputs/, nb05_outputs/
                           every table, figure and processed dataset produced by the notebooks
paper/                     LaTeX source (MDPI template), references.bib, compiled PDF
  main_revision_tracked.pdf      first revision, changes coloured by reviewer
  main_revision_clean.pdf        first revision, clean
  main_v1_submitted.tex          the manuscript as first submitted
  response_to_reviewers/         one response PDF per reviewer
  tables/_regenerate_tables.py   writes every table in the paper from the notebook outputs
  tables/_revision_tables.py     writes the tables added in revision from nb05_outputs/
  figures/_collect_figures.py    copies the paper's figures from the notebook outputs
docs/PROJECT_PLAN.md       original research design
```

## Reproducing the results

```bash
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cd notebooks
jupyter nbconvert --to notebook --execute --inplace 03_vulnerability_redirection_ml.ipynb
jupyter nbconvert --to notebook --execute --inplace 04_supply_adjusted_causal_robustness.ipynb
jupyter nbconvert --to notebook --execute --inplace 05_revision_robustness.ipynb
cd ../paper
python tables/_regenerate_tables.py        # rewrites paper/tables/*.tex from the outputs
python tables/_revision_tables.py          # rewrites the revision tables from nb05_outputs/
python figures/_collect_figures.py         # refreshes paper/figures/
latexmk -pdf main.tex                      # or upload paper/ to Overleaf
```

Notebooks 03 and 04 and the paper run from the data in this repository alone (about 2 minutes each).
Notebook 05 also runs from the repository, in 15 to 45 minutes, except its pass-through section, which needs
the Census HS10 panel built by notebook 02 (excluded for size, see below) and is skipped without it.
Notebooks find the repository automatically when run from `notebooks/`; set `TRADE_WARS_DIR` to point
them elsewhere. Random seeds are fixed, so results match the paper.

Notebooks 01, 01a and 02 rebuild the inputs from scratch. They need the large files listed below and, for
notebook 01, free API keys: copy `.env.example` to `.env` and fill it in. **Never commit `.env`**
(`.gitignore` blocks it).

## Data not in the repository

These files exceed GitHub's size limits or may not be redistributed. Download them into the paths shown
to run notebooks 01a and 02.

| File | Size | Source | Needed by |
|---|---|---|---|
| `Raw/BACI_HS92_V202601.zip` | 2.4 GB | [CEPII BACI](https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37), HS92, version 202601 | 01a |
| `Raw/Gravity_csv_V202211.zip` | 207 MB | [CEPII Gravity](https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=8), version 202211 | 01a |
| `Raw/Production_Crops_Livestock_E_All_Data_(Normalized).zip` | 34 MB | [FAOSTAT bulk download](https://bulks-faostat.fao.org/production/Production_Crops_Livestock_E_All_Data_(Normalized).zip) | 04 (optional: the extract it needs is cached in `nb04_outputs/data/`) |
| `nb01_outputs_part1/data/raw_api/census/census_imports_hs10.parquet` | 76 MB | US Census International Trade API (notebook 01) | 02 |
| `nb01_outputs_part1/data/raw_api/comtrade/*.parquet` | 228 MB | UN Comtrade API (notebook 01, free key) | 02, 02b |
| `nb02_outputs/data/processed/census_hs10_yoy_panel.parquet` | 129 MB | built by notebook 02 | 02 |

## Data sources and terms

| Source | Terms |
|---|---|
| CEPII BACI and Gravity | Etalab Open Licence 2.0: reuse permitted with attribution to CEPII |
| US Census Bureau, BLS, BEA | US government works, public domain |
| FRED (BLS, Federal Reserve and IMF series) | Cite FRED and the original source |
| Statistics Canada | Statistics Canada Open Licence |
| Australian Bureau of Statistics | CC BY 4.0 |
| World Bank WDI and WITS concordance | CC BY 4.0 |
| FAOSTAT | CC BY 4.0 |
| UN Comtrade | UN Comtrade terms of use; raw extracts are not redistributed here |
| Rauch (1999) classification | Available from J. Rauch's website; cite Rauch (1999) |
| Trade and economic policy uncertainty indexes | Caldara et al. (2020); Baker, Bloom and Davis, policyuncertainty.com |
| USGS Mineral Commodity Summaries 2026 | US government work, public domain |

US import records are frozen at July 2026; API series were retrieved in September 2026. Official statistics
are revised, so a fresh download will not reproduce every figure exactly.

## Citation

See [`CITATION.cff`](CITATION.cff). Code is released under the MIT licence ([`LICENSE`](LICENSE)); data
remain under their sources' terms.
