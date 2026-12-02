# Notebook 05 findings — revision analyses for the Economies reviews

## Key results
- **ML: ROC-AUC range across 9 classifiers (grouped CV)**: 0.64–0.70 (LightGBM 0.67, PR-AUC 0.33 vs base rate 0.23)
- **ML: LightGBM F1 / precision / recall at the base-rate threshold**: 0.40 / 0.32 / 0.53 (grouped CV)
- **Buyer-share effect: baseline → full controls & FE**: -8.1 → -7.1 pp per s.d. (p = 0.000 → 0.000; Oster δ = 5.29)
- **Success rate across 9 baseline × horizon definitions**: 20%–28% (w > n in 9/9; buyer share < 0 in 9/9)
- **COVID check: triple-difference fall in targeted AUS tonnes to China**: -97% (DiD -96%)
- **Vulnerability index (2017–19) predicts failure to re-sell by 2022–24**: AUC 0.59 (fitted weights 0.61; n = 1,112)
- **Pass-through: share absorbed by Canadian exporters across specs (Trump 2.0)**: 4% to 42% (8 specifications)

## R2.4 ML
- On unseen HS4 families, ROC-AUC ranges 0.637–0.695 across 9 learning models (base rate 23%, no-skill PR-AUC 0.232). LightGBM: ROC-AUC 0.668 [0.641, 0.694], PR-AUC 0.331, Brier 0.180. Best: Lasso logistic (L1) (0.695).
- Paired HS4-bootstrap tests: 4 of 8 alternatives differ from LightGBM at 5% (Lasso logistic (L1) +0.027, SVM (RBF kernel) -0.032, Random forest +0.022, LightGBM, class-weighted -0.006). The ranking signal is modest and does not depend on the learning algorithm.
- LightGBM at threshold '0.5' (mean 0.50): precision 0.39, recall 0.14, F1 0.21, specificity 0.93, balanced accuracy 0.54, MCC 0.12.
- LightGBM at threshold 'base rate' (mean 0.23): precision 0.32, recall 0.53, F1 0.40, specificity 0.66, balanced accuracy 0.59, MCC 0.16.
- LightGBM at threshold 'F1-optimal (inner CV)' (mean 0.09): precision 0.31, recall 0.84, F1 0.45, specificity 0.43, balanced accuracy 0.63, MCC 0.23.
- LightGBM hyperparameter grid (27 settings): ROC-AUC 0.645–0.689; the paper's setting scores 0.668 (rank 15 of 27), so the reported performance is not the product of tuning.

## R2.5 Controls
- Buyer's share of our exports: -8.1 pp per s.d. in the baseline (p = 0.000) and -7.1 pp (p = 0.000) with exchange rates, world prices, buyer demand, shipping proxy and reporter×year, buyer×year and HS2×year effects (N = 1,804).
- Differentiation (Rauch): -2.4 pp (p = 0.070) → -1.5 pp (p = 0.526).
- Oster bounds, Buyer's share of our exports: δ = 5.29 (unobservables would need to be 5.3× as important as all controls and fixed effects to remove the effect); β* (δ = 1) = -5.7 pp vs -7.1 pp controlled.
- Oster bounds, Differentiation (Rauch): δ = 1.91 (unobservables would need to be 1.9× as important as all controls and fixed effects to remove the effect); β* (δ = 1) = -0.7 pp vs -1.5 pp controlled.
- Spec (2): Bilateral exchange rate change (nominal) -2.6 pp per s.d. (p = 0.232).
- Spec (2): Bilateral real exchange rate change +1.1 pp per s.d. (p = 0.628).
- Spec (2): World price change of the product (log) +8.9 pp per s.d. (p = 0.000).
- Spec (2): Buyer's total imports change (log) +0.4 pp per s.d. (p = 0.639).
- Spec (2): Distance × oil-price change (shipping proxy) -7.8 pp per s.d. (p = 0.147).

## R2.6 Robustness
- Success threshold 0.25–1.0: success rate 27% → 18%; exchange-traded beat differentiated goods at 6 of 6 thresholds (gap +8 to +16 pp); buyer-share effect negative at 6 of 6 (p < 0.05 at 6).
- China→Australia 2020: excess of actual over predicted share of lost tonnes in successful lines is -11% to +64% across thresholds 0.25–1.0 (positive at 5 of 6).
- Australian case, six window choices: share of lost tonnes in lines that re-sold ≥ half 94%–95% (main 95%).
- Baseline 1–3 years × horizon 1–3 years (9 definitions, 1,551–2,207 episodes): success rate 20%–28%; exchange-traded > differentiated in 9 of 9; buyer-share effect negative in 9 of 9 (p < 0.05 in 9).
- DiD CHN→AUS 2020, to coercer: pooled effect -96% to -70% across 7 base/post windows (main -96%; p < 0.05 in 7 of 7).
- DiD CHN→AUS 2020, to rest of world: pooled effect +5% to +19% across 7 base/post windows (main +19%; p < 0.05 in 6 of 7).
- DiD US→CAN Sec.232 2018, to coercer: pooled effect -7% to +11% across 5 base/post windows (main +3%; p < 0.05 in 0 of 5).
- DiD US→CAN Sec.232 2018, to rest of world: pooled effect -22% to +13% across 5 base/post windows (main +2%; p < 0.05 in 0 of 5).

## R2.3 DiD
- CHN→AUS 2020, to coercer: joint pre-trend test χ²(7) = 6937.8, p = 0.000; linear pre-trend slope -0.059/yr (p = 0.000); post effect -96% → -95% net of the extrapolated trend.
- CHN→AUS 2020, to rest of world: joint pre-trend test χ²(7) = 680.9, p = 0.000; linear pre-trend slope -0.036/yr (p = 0.011); post effect +17% → +28% net of the extrapolated trend.
- US→CAN Sec.232 2018, to coercer: joint pre-trend test χ²(5) = 25.0, p = 0.000; linear pre-trend slope -0.050/yr (p = 0.020); post effect -7% → +1% net of the extrapolated trend.
- US→CAN Sec.232 2018, to rest of world: joint pre-trend test χ²(5) = 16.0, p = 0.007; linear pre-trend slope -0.153/yr (p = 0.119); post effect -7% → +18% net of the extrapolated trend.
- COVID-19 check (triple difference against 179 other suppliers to China, line×year and Australia×year effects): targeted Australian lines' tonnes to China -97% in 2021–22 vs 2018–19 (95% CI -97% to -96%), against -96% in the double difference. China's product-level demand shocks do not explain the fall.
- Leave-one-product-group-out (9 groups), to coercer: pooled effect -98% to -95% (full -96%); largest change when dropping 'Coal'.
- Homogeneous-goods control group, to coercer: -96% [-96%, -95%] (p = 0.000).
- Leave-one-product-group-out (9 groups), to rest of world: pooled effect +17% to +181% (full +19%); largest change when dropping 'Coal'.
- Homogeneous-goods control group, to rest of world: +19% [+10%, +29%] (p = 0.000).

## R2.2 Index
- Predictive validity: among 1,112 products that lost ≥ half their volume to their 2017–19 top buyer by 2022–24, the 2017–19 equal-weighted index predicts failure to re-sell half with AUC 0.587 [0.541, 0.628]; failure rate 73% in the least vulnerable quintile vs 89% in the most vulnerable.
- Fitted (cross-validated) weights reach AUC 0.611 vs 0.587 for equal weights; single components 0.471–0.616. Component rank correlations -0.54 to +0.10: each measures something different.

## R2.7 Pass-through
- Trump 1.0, Canada: Canadian exporters absorb from -4% to 30% of the tariff across 8 specifications (baseline 24%); significant at 5% in 5. Placebo (same lines, months before the wave): β = +0.86 (p = 0.03).
- Trump 1.0, China: β from -0.40 to -0.12; full pass-through to US buyers rejected at 5% in 1 of 8 specifications.
- Trump 2.0, Canada: Canadian exporters absorb from 4% to 42% of the tariff across 8 specifications (baseline 28%); significant at 5% in 6. Placebo (same lines, months before the wave): β = -0.01 (p = 0.96).
- Trump 2.0, China: β from -0.31 to +0.20; full pass-through to US buyers rejected at 5% in 2 of 8 specifications.

