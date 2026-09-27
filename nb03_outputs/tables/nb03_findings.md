# Notebook 03 findings (BACI 2012–2024, HS92)

## RQ1a
- CAN: exports in the top-20% most vulnerable products 122.4 → 138.9 US$bn (28.6% → 24.3% of exports, 2017-19 → 2022-24); of which top buyer = US 137.9 bn, China 0.1 bn.
- AUS: exports in the top-20% most vulnerable products 27.8 → 42.6 US$bn (10.0% → 10.6% of exports, 2017-19 → 2022-24); of which top buyer = US 8.9 bn, China 13.5 bn.
- Cluster 'Diversified · differentiated': 4.5% of Canada's and 10.3% of Australia's exports (2022-24).
- Cluster 'Major-supplier staples · mixed': 61.5% of Canada's and 88.1% of Australia's exports (2022-24).
- Cluster 'US-anchored · differentiated': 34.1% of Canada's and 1.6% of Australia's exports (2022-24).

## RQ1b
- CAN: chokepoint imports 5.5% of imports (2012) → 7.0% (2019) → 3.9% (2024); 245 products, US$20.0 bn in 2024.
- AUS: chokepoint imports 6.3% of imports (2012) → 10.3% (2019) → 5.9% (2024); 301 products, US$17.1 bn in 2024.
- AUS 2024 critical-mineral-related imports: US$742m across 112 products; China supplies 30% by value; 6 are chokepoints.
- CAN 2024 critical-mineral-related imports: US$3,824m across 112 products; China supplies 17% by value; 7 are chokepoints.

## RQ2
- Rauch 'n' (differentiated): 1335 episodes; median volume redirection -0.08; 20% redirect ≥ half; median price change elsewhere +6%.
- Rauch 'r' (reference-priced): 676 episodes; median volume redirection -0.06; 25% redirect ≥ half; median price change elsewhere +5%.
- Rauch 'w' (exchange-traded): 213 episodes; median volume redirection -0.00; 30% redirect ≥ half; median price change elsewhere +4%.
- AUS: 1070 lost-market episodes 2014-2023; median volume redirection -0.13; 26% re-sold at least half of the lost tonnes elsewhere.
- CAN: 1154 lost-market episodes 2014-2023; median volume redirection -0.03; 20% re-sold at least half of the lost tonnes elsewhere.

## ML
- Grouped-CV (unseen HS4 families), n=2,224: LightGBM R² -0.11 vs Ridge 0.00; rank correlation 0.06 vs 0.03; success classifier AUC 0.65.
- Top driver 'Demand growth outside the buyer': mean |SHAP| 0.092; higher values RAISE predicted redirection (Spearman ρ with SHAP = +0.77).
- Top driver 'HS section': mean |SHAP| 0.090; higher values LOWER predicted redirection (Spearman ρ with SHAP = -0.07).
- Top driver 'Buyer's share of our exports': mean |SHAP| 0.081; higher values RAISE predicted redirection (Spearman ρ with SHAP = +0.39).
- Top driver 'Room in markets outside the buyer': mean |SHAP| 0.073; higher values RAISE predicted redirection (Spearman ρ with SHAP = +0.61).
- OLS (1 s.d. change, year & section FE, HS4-clustered): significant at 5% — Buyer's share of our exports +0.08; Demand growth outside the buyer +0.11; Room in markets outside the buyer +0.11; Reporter is Canada +0.18.

## Coercion
- CHN→AUS 2020 coercion — Coal: 81,679 kt lost; redirected 0.66 by volume (3.50 by value), price elsewhere +55%; model predicted 0.13 → gap +0.33.
- CHN→AUS 2020 coercion — Logs: 4,057 kt lost; redirected 0.13 by volume (0.20 by value), price elsewhere +40%; model predicted -0.22 → gap +0.35.
- CHN→AUS 2020 coercion — Barley: 3,194 kt lost; redirected 2.02 by volume (2.36 by value), price elsewhere +6%; model predicted 0.72 → gap +1.28.
- CHN→AUS 2020 coercion — Copper ores: 1,107 kt lost; redirected 0.51 by volume (1.54 by value), price elsewhere +21%; model predicted 0.21 → gap +0.29.
- CHN→AUS 2020 coercion — Cotton: 291 kt lost; redirected 1.79 by volume (2.31 by value), price elsewhere +28%; model predicted -0.13 → gap +1.92.
- CHN→AUS 2020 coercion — Wine: 147 kt lost; redirected -0.15 by volume (0.24 by value), price elsewhere +10%; model predicted -0.48 → gap +0.38.
- CHN→AUS 2020 coercion — Sugar: 125 kt lost; redirected -0.55 by volume (9.60 by value), price elsewhere +53%; model predicted -0.46 → gap -0.09.
- CHN→AUS 2020 coercion — Beef: 74 kt lost; redirected -2.00 by volume (-0.62 by value), price elsewhere +24%; model predicted -0.08 → gap -0.74.
- CHN→AUS 2020 coercion — Sawn timber: 17 kt lost; redirected -1.65 by volume (-0.64 by value), price elsewhere +35%; model predicted -0.04 → gap -0.96.
- CHN→AUS 2020 coercion — Crustaceans/lobster: 9 kt lost; redirected 0.33 by volume (0.18 by value), price elsewhere -31%; model predicted -0.05 → gap +0.38.
- CHN→CAN canola 2019 — Canola seed: 2,520 kt lost; redirected 0.59 by volume (0.43 by value), price elsewhere -5%; model predicted -0.61 → gap +1.20.
- US→CAN Sec.232 metals 2018 — Steel: 663 kt lost; redirected -0.13 by volume (0.26 by value), price elsewhere +18%; model predicted -0.02 → gap -0.01.
- US→CAN Sec.232 metals 2018 — Aluminium: 412 kt lost; redirected 0.11 by volume (0.69 by value), price elsewhere +7%; model predicted 0.11 → gap +0.01.
- US→CAN Sec.232 metals 2018 — Steel products: 226 kt lost; redirected -0.08 by volume (-0.14 by value), price elsewhere +13%; model predicted 0.01 → gap -0.08.
- Across 141 coercion HS6 episodes with a volume loss the median gap is -0.06 vs -0.12 for ordinary episodes (Mann–Whitney p = 0.160).

