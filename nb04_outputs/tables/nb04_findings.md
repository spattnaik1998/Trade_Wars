# Notebook 04 findings — supply-adjusted redirection, causal checks, robustness

## Key results
- **Share of ordinary lost markets re-sold ≥ half (main outcome)**: 23% (n = 2,224, 2014–2023)
- **Farm lost-market episodes coinciding with a ≥20% production fall**: 17% (n = 96)
- **ML: AUC for 're-sold ≥ half' on unseen product families**: 0.67 (95% CI 0.64–0.69; logistic 0.69)
- **CHN→AUS 2020: excess success vs model (tonne-weighted)**: +64% (95% CI [+0.10, +0.78]; 21 HS6 lines)
- **CHN→CAN canola 2019: excess success vs model (tonne-weighted)**: +91% (95% CI n/a (<3 lines); 1 HS6 lines)
- **US→CAN Sec.232 2018: excess success vs model (tonne-weighted)**: -1% (95% CI [-0.02, +0.01]; 119 HS6 lines)
- **DiD CHN→AUS 2020: tonnes to coercer / to rest of world**: -96% / +17% (PPML, 2021–2022 vs base year)
- **DiD CHN→AUS 2020 (non-farm treated only): tonnes to coercer / to rest of world**: -96% / +14% (PPML, 2021–2022 vs base year)
- **DiD US→CAN Sec.232 2018: tonnes to coercer / to rest of world**: -7% / -7% (PPML, 2018–2019 vs base year)
- **RI p-value: targeted AUS lines' fall in tonnes to China**: 0.000 (median -98%, 17 lines)
- **RI p-value: targeted AUS lines' rise in tonnes to rest of world**: 0.249 (median +6%)
- **Success rate across 27 episode definitions**: 19%–28% (baseline 23%)

## Supply
- 17% of the 96 farm-product lost-market episodes coincide with a ≥20% fall in the reporter's own production — the 'lost market' there is largely a harvest/herd shortfall.
- Farm episodes: median redirection raw -0.22 → supply-adjusted -0.03; success rate 29% → 31%.
- All ordinary episodes, main outcome: median -0.06; 23% re-sold at least half (CAN 19%, AUS 27%).
- Rauch 'n': 1335 episodes, 20% re-sold ≥ half (main outcome), median -0.09.
- Rauch 'r': 676 episodes, 25% re-sold ≥ half (main outcome), median -0.04.
- Rauch 'w': 213 episodes, 34% re-sold ≥ half (main outcome), median +0.04.

## ML
- Predicting 're-sold ≥ half' (base rate 23%): LightGBM AUC 0.668 (95% CI 0.641–0.694) on unseen HS4 families, 0.705 with random folds; logistic benchmark 0.687. Useful for ranking risk, not for point forecasts.
- Driver 'Buyer's share of our exports': mean |SHAP| 0.632 log-odds; higher values LOWER the chance of success (ρ = -0.84).
- Driver 'Our rest-of-world volume trend (pre)': mean |SHAP| 0.381 log-odds; higher values RAISE the chance of success (ρ = +0.96).
- Driver 'Distance to lost buyer (log)': mean |SHAP| 0.317 log-odds; higher values RAISE the chance of success (ρ = +0.77).
- Driver 'Price premium at lost buyer (log)': mean |SHAP| 0.270 log-odds; higher values RAISE the chance of success (ρ = +0.76).
- Driver 'HS section': mean |SHAP| 0.200 log-odds; higher values RAISE the chance of success (ρ = +0.13).
- Linear probability model (1 s.d., year & section FE, HS4-clustered), significant at 5%: Buyer's share of our exports -8.1 pp; Our rest-of-world volume trend (pre) +2.5 pp; Price premium at lost buyer (log) +4.2 pp.

## Coercion
- CHN→AUS 2020 — Coal: 81,679 kt lost (20% of exports); redirected raw 0.66 → adjusted 0.74 (range across windows 0.51 to 0.86).
- CHN→AUS 2020 — Logs: 4,057 kt lost (94% of exports); redirected raw 0.13 → adjusted 0.13 (range across windows 0.13 to 0.19).
- CHN→AUS 2020 — Barley: 3,194 kt lost (68% of exports); redirected raw 2.02 → adjusted 1.11; production +57% (range across windows 0.88 to 1.86).
- CHN→AUS 2020 — Copper ores: 1,107 kt lost (55% of exports); redirected raw 0.51 → adjusted 0.78 (range across windows 0.73 to 0.78).
- CHN→AUS 2020 — Cotton: 291 kt lost (45% of exports); redirected raw 1.79 → adjusted 2.50; production -18% (range across windows 2.09 to 4.51).
- CHN→AUS 2020 — Wine: 147 kt lost (18% of exports); redirected raw -0.15 → adjusted -0.63; production +12% (range across windows -0.87 to -0.49).
- CHN→AUS 2020 — Sugar: 125 kt lost (4% of exports); redirected raw -0.55 → adjusted 1.41; production -7% (range across windows 0.68 to 3.03) [UNRELIABLE: lost market only 4% of exports].
- CHN→AUS 2020 — Beef: 74 kt lost (8% of exports); redirected raw -2.00 → adjusted -0.17; production -20% (range across windows -4.84 to 0.16) [UNRELIABLE: lost market only 8% of exports].
- CHN→AUS 2020 — Sawn timber: 17 kt lost (14% of exports); redirected raw -1.65 → adjusted -1.67 (range across windows -2.00 to -1.67).
- CHN→AUS 2020 — Crustaceans/lobster: 9 kt lost (64% of exports); redirected raw 0.33 → adjusted 0.10 (range across windows -0.64 to 0.25).
- CHN→CAN canola 2019 — Canola seed: 2,520 kt lost (23% of exports); redirected raw 0.59 → adjusted 0.70; production -3% (range across windows 0.19 to 0.70).
- US→CAN Sec.232 2018 — Steel: 663 kt lost (21% of exports); redirected raw -0.13 → adjusted -0.79 (range across windows -2.59 to -0.78).
- US→CAN Sec.232 2018 — Aluminium: 412 kt lost (12% of exports); redirected raw 0.11 → adjusted 0.12 (range across windows 0.12 to 0.18).
- US→CAN Sec.232 2018 — Steel products: 226 kt lost (22% of exports); redirected raw -0.08 → adjusted -0.14 (range across windows -0.14 to -0.05).
- CHN→AUS 2020: 95% of lost tonnes were in lines that re-sold ≥ half vs 31% predicted for ordinary lost markets → excess +64% (95% CI [+0.10, +0.78]).
- CHN→CAN canola 2019: 100% of lost tonnes were in lines that re-sold ≥ half vs 9% predicted for ordinary lost markets → excess +91% (95% CI n/a (<3 lines)).
- US→CAN Sec.232 2018: 1% of lost tonnes were in lines that re-sold ≥ half vs 2% predicted for ordinary lost markets → excess -1% (95% CI [-0.02, +0.01]).

## DiD
- CHN→AUS 2020 (2021–2022): targeted lines' tonnes to the coercer -96% and to the rest of the world +17% relative to other exposed lines; 0 of 6 pre-period ROW coefficients significant at 5% (pre-trend check).
- CHN→AUS 2020 (non-farm treated only) (2021–2022): targeted lines' tonnes to the coercer -96% and to the rest of the world +14% relative to other exposed lines; 0 of 6 pre-period ROW coefficients significant at 5% (pre-trend check).
- US→CAN Sec.232 2018 (2018–2019): targeted lines' tonnes to the coercer -7% and to the rest of the world -7% relative to other exposed lines; 0 of 4 pre-period ROW coefficients significant at 5% (pre-trend check).

## Placebo
- Targeted lines: median tonnes to China -98% (random-set p = 0.000); to the rest of the world +6% (p = 0.249). In placebo windows the targeted lines' China tonnes moved +12% to +23%.

## Index
- CAN: across 6 alternative indices the rank correlation with the baseline is 0.69–0.87; top-20% overlap (Jaccard) 0.25–0.59; high-risk exports US$18–284bn (baseline 139bn); US share of it 88–99%. Lowest $ under 'drop thin', highest under 'drop diff'; least similar ranking: 'drop dep'.
- AUS: across 6 alternative indices the rank correlation with the baseline is 0.77–0.86; top-20% overlap (Jaccard) 0.41–0.70; high-risk exports US$7–209bn (baseline 43bn); US share of it 4–69%. Lowest $ under 'drop thin', highest under 'drop repl'; least similar ranking: 'drop repl'.

## Sensitivity
- Across 27 episode definitions (1,117–4,118 episodes) the success rate ranges 19%–28% (baseline 23%); exchange-traded goods beat differentiated goods in 27 of 27 definitions; Australia beats Canada in 26 of 27.

