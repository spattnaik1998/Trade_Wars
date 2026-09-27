# Trade Wars Project: Data and Framework Plan

*Drafted 26 Sep 2026. Status: data collection and framework proposed; code not started.*

## 1. The paper in one paragraph

**Working title:** *Between the Pirate and the Warship: How Canada and Australia Absorb Trade Shocks from the United States and China, 2015–2026*

Keynes and Bown (Ch. 3) argue that most countries have profited from both the US and China and very few want to choose. Canada and Australia are the cleanest test of that claim, because their dependence runs in opposite directions:

- **Canada** sends about 3/4 of its goods exports to the US. It was hit by US tariffs (2018 steel and aluminium; 2025–26 across goods) and by China (canola in 2019, and again in 2025 after Canada followed the US on EV tariffs).
- **Australia** depends on Chinese demand. China coerced it in 2020–24 (barley, wine, coal, cotton, timber, lobster, beef). The US hit it only lightly (a 10% baseline tariff, plus steel and aluminium).
- **The US** is the main tariff shock-sender and the market whose tariffs we can measure most precisely.

The paper uses these shocks to measure **vulnerability**, **resilience (who finds new buyers)** and **who pays**. It ties each result back to a claim in the book.

## 2. Research questions → book chapters → methods

| # | Question | Book link | Method (econometrics + ML) |
|---|---|---|---|
| **RQ1** Foundation | Which Canadian and Australian exports and imports are most exposed to a single partner? | Ch 8: the four vulnerability questions; Olson's "no essential goods, only essential uses" | Product-level vulnerability index at HS6: partner share, product weight in exports, the partner's alternative suppliers (import HHI), differentiated vs homogeneous (Rauch), size of the market outside the partner. **Unsupervised ML**: PCA + k-means / Gaussian mixture to build a typology of exposure. |
| **RQ2** Core contribution | When a big partner blocks a product, which exports find new markets, and why? | Ch 2 (sanctions/coercion), Ch 5 ("damage can be underwhelming"), Ch 8, Ch 12 (backfilling/rerouting) | (a) Event study / difference-in-differences at HS6 × destination. (b) **ML counterfactual**: gradient boosting (LightGBM) with gravity features, trained on pre-shock flows to predict "no-shock" trade; the gap is the shock effect. (c) **Supervised ML + SHAP**: predict each product's *redirection ratio* (gains in other markets ÷ loss in the blocked market) from pre-shock features. |
| **RQ3** Second empirical section | Who paid for US tariffs on Canadian and Australian goods, and where did the goods go? | Ch 11 (pass-through, the Cavallo evidence, trade deflection), Ch 12 | Effective tariff = calculated duties ÷ customs value (Census HS10, monthly). Pass-through regressions of pre-tariff unit values on tariff changes (Amiti–Redding–Weinstein style), comparing 2018 with 2025–26. Deflection tests: did Chinese goods shut out of the US flow into Canada and Australia? |
| **RQ4** Context section | Do bilateral imbalances with the US reflect specialisation or macro imbalance? | Ch 6 | Descriptive: bilateral vs aggregate balances. The US runs a goods *surplus* with Australia yet still tariffed it. Exchange rates, saving and investment. |

**Recommendation:** make RQ2 the core, with RQ1 as its foundation and RQ3 as the second empirical section. Keep RQ4 short. That gives one coherent paper with a clear ML contribution: counterfactual prediction plus interpretable resilience drivers.

## 3. Shock windows (event file to be hand-coded)

| Shock | Sender → target | Window | Products |
|---|---|---|---|
| US Section 232 metals | US → CAN (AUS exempt) | Jun 2018 – May 2019 | Steel, aluminium |
| China coercion | CHN → AUS | May 2020 – Dec 2024 (staggered removal) | Barley, wine, coal, cotton, timber, lobster, beef |
| Canola I | CHN → CAN | Mar 2019 – 2020 | Canola seed |
| Canola II / EV retaliation | CHN → CAN | Mar 2025 onward | Canola oil and meal, peas, pork, seafood; canola seed (anti-dumping, Aug 2025) |
| Trump 2.0 tariffs | US → CAN, AUS | Feb 2025 – present | Broad goods (non-USMCA), metals at 50%, autos, lumber; 10% baseline on AUS |
| Canadian retaliation | CAN → US | Mar 2025 – present (partly rolled back Aug 2025, new round Sep 2026) | Retaliation lists |

Exact dates will be checked against primary notices when the event file is built. The US–Canada situation is still moving: the IEEPA tariffs were reportedly struck down in Feb 2026, and new Section 338 tariffs and Canadian retaliation followed in Aug–Sep 2026. **Data will be frozen at a cutoff date** (proposed: the latest month available on 1 Oct 2026).

## 4. Data inventory

### 4a. What we already have: API keys in `.env`

| Key | Source | What we'll pull | Used for |
|---|---|---|---|
| `CENSUS_API_KEY` | US Census International Trade API | US imports and exports by **HS10 × country, monthly 2013–present**, including **calculated duties** and customs value | RQ3 effective tariffs and pass-through; US side of RQ1/2; mirror data for CAN and AUS |
| `BLS_API_KEY` | BLS Import/Export Price Indexes (MXP) | Import prices by **origin (Canada, industrialised countries, China)** and by product | RQ3 who pays |
| `BEA API_KEY` ⚠️ | BEA International Transactions (ITA), services (ITS), MNE | Bilateral goods and services balances with CAN, AUS, CHN; direct investment | RQ4; services context |
| `FRED_API_KEY` | FRED | FX rates (CAD, AUD, CNY vs USD); **commodity prices** (coal, iron ore, barley, wheat, aluminium); CPI | Controls, so commodity-price swings aren't mistaken for coercion effects (vital for coal and barley) |

⚠️ **Fix needed in `.env`:** the BEA line is written `BEA API_KEY` (with a space), so code can't read it. Rename it to `BEA_API_KEY`. Also drop the spaces around `=`, for example `BEA_API_KEY=...`. Keep `.env` out of any shared folder or git repo.

**The gap:** all four keys are **US sources**. We have no Canadian, Australian, Chinese or third-country trade data yet, and those are needed for every RQ that asks where the goods went.

### 4b. Additional data: fetched by script, no key needed

| Source | What | Used for |
|---|---|---|
| **Statistics Canada WDS API** | Monthly trade by principal partner (table 12-10-0011), product-level tables | Canadian side, 2025–26 months not yet in BACI |
| **ABS Data API** (plus DFAT pivot tables as backup) | Monthly merchandise exports and imports by country × SITC | Australian side |
| **World Bank WDI API** | GDP, trade/GDP, current account, population | Gravity covariates, RQ4 |
| **OECD TiVA** (optional) | Value-added origin of exports | RQ3 extension (Ch 11: "where the cup and handle were made") |

### 4c. Additional data: you download manually (links below)

| # | Source | What | Why | Link |
|---|---|---|---|---|
| 1 | **CEPII BACI**, version 202601, **HS17** zip | Reconciled bilateral trade, **HS6 × all countries, 2017–2024** (annual). Open download, a few GB | Backbone for RQ1 and RQ2: shows where Australian barley and wine went after China shut the door | https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37 |
| 2 | **CEPII Gravity** | Distance, contiguity, language, trade agreements | Features for the gravity / ML counterfactual | https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=8 |
| 3 | **UN Comtrade**: *register for a free key* | Monthly HS6 for 2025–26 (after BACI ends). Free tier: 500 calls/day, 100k rows per call | Extends RQ2 and RQ3 into the Trump 2.0 period and Canola II | Register: https://comtradedeveloper.un.org, then add `COMTRADE_API_KEY=` to `.env` |
| 4 | **Rauch classification** | Homogeneous / reference-priced / differentiated goods | Substitutability feature (Olson) for RQ1 and RQ2 | https://econweb.ucsd.edu/~jrauch/rauch_classification.html |
| 5 | **Trade Policy Uncertainty index** (Caldara, Iacoviello et al.) | Monthly US trade policy uncertainty (TPU) | Ch 4: "uncertainty is economic poison" control / mechanism | https://www.matteoiacoviello.com/tpu.htm |
| 6 | **Economic Policy Uncertainty** for Canada and Australia | Monthly EPU indices | Same, for CAN and AUS | https://www.policyuncertainty.com/canada_monthly.html · https://www.policyuncertainty.com/australia_monthly.html |
| 7 | **PIIE Trump trade war timeline** | Dated tariff actions | Building the event file | https://www.piie.com/blogs/realtime-economics/2025/trumps-trade-war-timeline-20-date-guide |
| 8 | *(optional)* **WITS / TRAINS** (free registration) | MFN applied tariffs by HS6 for CHN, CAN, AUS | Baseline tariff controls | https://wits.worldbank.org |
| 9 | *(optional)* **USGS Mineral Commodity Summaries** | Critical minerals production and reserves | Possible extension: Australia and Canada as rare-earth alternatives (Ch 8, Ch 12) | https://www.usgs.gov/centers/national-minerals-information-center/mineral-commodity-summaries |

Put each download in `data/raw/<source>/` as laid out below, with the file names unchanged.

## 5. Project structure

```
Trade_Wars/
├── .env                      # API keys (fix BEA name; add COMTRADE_API_KEY)
├── PROJECT_PLAN.md           # this file
├── requirements.txt
├── config.yaml               # countries, HS version, date cutoff, shock windows
├── data/
│   ├── raw/                  # untouched downloads and API pulls
│   │   ├── baci/  gravity/  comtrade/  census/  bls/  bea/  fred/
│   │   ├── statcan/  abs/  wdi/  rauch/  uncertainty/
│   │   └── events/events.csv # hand-coded shock file
│   ├── interim/              # cleaned, concorded (HS/SITC), deflated
│   └── processed/            # model-ready panels (parquet)
├── src/
│   ├── fetch/                # one script per API
│   ├── build/                # panels, vulnerability index, event panel
│   ├── models/               # event study, PPML gravity, LightGBM counterfactual, SHAP, clustering, pass-through
│   └── viz/
├── notebooks/                # exploration only; results come from src/
├── outputs/figures/  outputs/tables/
└── paper/
```

**Stack:** Python 3.11; pandas + pyarrow; `pyfixest` (PPML with high-dimensional fixed effects); statsmodels; scikit-learn; LightGBM; SHAP; matplotlib.

**Build order:**
1. Fetch scripts and raw data audit.
2. Concordances and the HS6 panel.
3. Event file.
4. RQ1 index and clusters.
5. RQ2 event study, then ML counterfactual, then SHAP.
6. RQ3 effective tariffs and pass-through.
7. RQ4 descriptives.
8. Figures and tables for the paper.

## 6. Open decisions before coding

1. **Scope:** go with the recommendation (RQ2 core, RQ1 + RQ3 supporting, RQ4 context), or trim?
2. **Where the code runs:** the cloud workspace can't reach any of these data sites, and the shell on your computer isn't starting right now. Options:
   - (a) you run the fetch scripts on your computer, then attach or sync the raw files;
   - (b) we get the computer link working, and I run everything on your machine.
3. **Data cutoff date** for the Trump 2.0 window: proposed 1 Oct 2026.
