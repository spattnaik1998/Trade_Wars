"""Write the tables added in the first revision (Economies) from Notebook 05's outputs.

Usage (from paper/):  python tables/_revision_tables.py [path/to/Trade_Wars]
Default: the repository root (two levels up), or the TRADE_WARS_DIR environment variable.
Every table starts with \\revcolorB so it prints in the Reviewer 2 colour while the revision flag is on.
"""
import os, sys, pathlib
import numpy as np, pandas as pd

BASE = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("TRADE_WARS_DIR", pathlib.Path(__file__).resolve().parents[2]))
T5 = BASE / "nb05_outputs" / "tables"
OUT = pathlib.Path(__file__).resolve().parent
r = lambda f: pd.read_csv(T5 / f"{f}.csv")

def stars(p): return "***" if p < .01 else "**" if p < .05 else "*" if p < .1 else ""
def num(x, d=2, sign=True):
    if pd.isna(x): return "--"
    s = f"{x:+.{d}f}" if sign else f"{x:.{d}f}"
    return s.replace("-", "$-$")
def pct(x, d=0): return "--" if pd.isna(x) else (f"{x:+.{d}f}\\%").replace("-", "$-$")
def write(name, caption, label, body, cols):
    txt = ("\\begin{table}[H]\n\\revcolorB\n\\caption{" + caption + "}\n\\label{" + label + "}\n\\footnotesize\n"
           "\\begin{adjustbox}{max width=\\linewidth}\n\\begin{tabular}{@{}" + cols + "@{}}\n" + body + "\n\\end{tabular}\n\\end{adjustbox}\n\\end{table}\n")
    (OUT / f"{name}.tex").write_text(txt, encoding="utf-8"); print("wrote", name)

# ---------- R2.5: controls and fixed effects ----------
cr = r("r25_controls_all_coefficients")
specs = list(dict.fromkeys(cr.spec))
rows = [("z_dep_share", "Buyer's share of our exports"), ("z_rauch_num", "Differentiation (Rauch)"),
        ("z_uv_ratio", "Price premium at lost buyer (log)"), ("z_row_trend", "Rest-of-world volume trend (pre)"),
        ("z_d_fx_bil", "Bilateral exchange rate, nominal ($\\Delta$ log)"), ("z_d_rer_bil", "Bilateral real exchange rate ($\\Delta$ log)"),
        ("z_d_fx_rep", "Reporter currency per US\\$ ($\\Delta$ log)"), ("z_d_world_price", "World price of the product ($\\Delta$ log)"),
        ("z_d_buyer_imports", "Buyer's imports from all suppliers ($\\Delta$ log)"), ("z_ship_cost", "Distance $\\times$ $\\Delta$ log oil price")]
lines = ["\\toprule", " & (1) & (2) & (3) & (4) & (5) \\\\", "\\midrule"]
for term, lab in rows:
    est, se = [], []
    for s in specs:
        x = cr[(cr.spec == s) & (cr.term == term)]
        scale = 1 if s.startswith("(5)") else 100
        if len(x):
            x = x.iloc[0]; est.append(num(scale * x.estimate, 1 if scale == 100 else 3) + stars(x.p)); se.append(f"({scale * x.se:.{1 if scale == 100 else 3}f})")
        else: est.append("--"); se.append("")
    lines.append(lab + " & " + " & ".join(est) + " \\\\"); lines.append(" & " + " & ".join(se) + " \\\\")
fit = cr.drop_duplicates("spec").set_index("spec")
Y = "\\checkmark"
lines += ["\\midrule", "Outcome & success & success & success & success & $y^{*}$ \\\\",
          f"Year and HS-section effects & {Y} & {Y} & & & \\\\",
          f"Reporter$\\times$year effects & & & {Y} & {Y} & {Y} \\\\",
          f"Buyer effects & & & {Y} & & \\\\",
          f"Buyer$\\times$year effects & & & & {Y} & {Y} \\\\",
          f"HS2 effects & & & {Y} & & \\\\",
          f"HS2$\\times$year effects & & & & {Y} & {Y} \\\\",
          "Observations & " + " & ".join(f"{int(fit.loc[s, 'n']):,}" for s in specs) + " \\\\",
          "$R^2$ & " + " & ".join(f"{fit.loc[s, 'r2']:.3f}" for s in specs) + " \\\\", "\\bottomrule"]
ost = r("r25_oster_bounds")
o1 = ost.iloc[0]; o2 = ost.iloc[1]
write("tab_controls",
      "Drivers of redirection with exchange rates, prices, demand, shipping costs and fixed effects. Linear probability "
      "model of success ($y^{*} \\geq 0.5$) on the 2{,}224 ordinary episodes; columns (1)--(4) in percentage points per "
      "standard deviation, column (5) in units of $y^{*}$. All columns include the 24 features of Section~\\ref{subsec:m_ml}; "
      "a subset is shown. Controls are changes from the pre-loss to the post-loss window. A dash means the variable is "
      "absorbed by the fixed effects or not included. Standard errors clustered by HS4; singletons dropped. Oster (2019) "
      f"bounds for column (4): $\\delta = {o1.delta_for_beta0:.1f}$ for the buyer's share and ${o2.delta_for_beta0:.1f}$ for "
      "differentiation ($R^2_{\\max} = 1.3R^2$). ***, **, * denote $p<0.01$, $0.05$, $0.10$. Source: authors' calculations.",
      "tab:controls", "\n".join(lines), "lccccc")

# ---------- R2.3 / R2.6: identification checks for China -> Australia ----------
pt = r("r23_pretrend_tests"); tw = r("r26_did_treatment_windows"); lo = r("r23_leave_one_out_and_controls")
td = r("r23_triple_difference_event_study")
A = lambda o: pt[(pt.event == "CHN→AUS 2020") & (pt.outcome == o)].iloc[0]
W = tw[tw.event == "CHN→AUS 2020"]
def row_tw(win):
    a = W[(W.window == win) & (W.outcome == "to coercer")].iloc[0]; b = W[(W.window == win) & (W.outcome == "to rest of world")].iloc[0]
    return f"{pct(a.pct)}{stars(a.p)} & {pct(b.pct)}{stars(b.p)}"
L = lo[~lo.dropped.str.startswith(("(none", "control", "treated"))]
Lc, Lr = L[L.outcome == "to coercer"], L[L.outcome == "to rest of world"]
H = lambda s, o: lo[lo.dropped.str.startswith(s) & (lo.outcome == o)].iloc[0]
td_post = 100 * (np.exp(td[td.year.isin([2021, 2022])].Estimate.mean()) - 1)
lines = ["\\toprule", "Check & To China & To rest of world \\\\", "\\midrule",
         "\\multicolumn{3}{@{}l}{\\emph{Panel A. Main estimate and pre-trends}} \\\\",
         "Pooled PPML, 2021--22 vs 2018--19 & " + row_tw("main") + " \\\\",
         f"Joint test, all pre-period coefficients $=0$: $\\chi^2$ ($p$) & {A('to coercer').wald_chi2:,.0f} ({A('to coercer').wald_p:.3f}) & {A('to rest of world').wald_chi2:,.0f} ({A('to rest of world').wald_p:.3f}) \\\\",
         f"Linear pre-trend slope, log points a year ($p$) & {num(A('to coercer').pre_slope, 3)} ({A('to coercer').pre_slope_p:.3f}) & {num(A('to rest of world').pre_slope, 3)} ({A('to rest of world').pre_slope_p:.3f}) \\\\",
         f"Event-study effect, 2021--22 & {pct(A('to coercer').post_effect_pct)} & {pct(A('to rest of world').post_effect_pct)} \\\\",
         f"\\quad net of the extrapolated pre-trend & {pct(A('to coercer').post_effect_trend_adjusted_pct)} & {pct(A('to rest of world').post_effect_trend_adjusted_pct)} \\\\",
         "\\multicolumn{3}{@{}l}{\\emph{Panel B. Simultaneous shocks and control groups}} \\\\",
         f"Triple difference: also vs other suppliers to China, 2021--22 & {pct(td_post)} & -- \\\\",
         f"Controls: homogeneous (Rauch w, r) lines only & {pct(H('control', 'to coercer').pct)}{stars(H('control', 'to coercer').p)} & {pct(H('control', 'to rest of world').pct)}{stars(H('control', 'to rest of world').p)} \\\\",
         f"Treated: non-farm lines only & {pct(H('treated', 'to coercer').pct)}{stars(H('treated', 'to coercer').p)} & {pct(H('treated', 'to rest of world').pct)}{stars(H('treated', 'to rest of world').p)} \\\\",
         f"Leave one product group out ({len(Lc)} groups), range & {pct(Lc.pct.min())} to {pct(Lc.pct.max())} & {pct(Lr.pct.min())} to {pct(Lr.pct.max())} \\\\",
         f"\\quad excluding the coal run & {pct(Lc[Lc.dropped != 'Coal'].pct.min())} to {pct(Lc[Lc.dropped != 'Coal'].pct.max())} & {pct(Lr[Lr.dropped != 'Coal'].pct.min())} to {pct(Lr[Lr.dropped != 'Coal'].pct.max())} \\\\",
         "\\multicolumn{3}{@{}l}{\\emph{Panel C. Treatment windows (pooled PPML)}} \\\\"]
for win, lab in [("treatment from 2020 (post 2020–22)", "Treatment from 2020: 2020--22 vs 2018--19"), ("post 2021 only", "2021 vs 2018--19"),
                 ("post 2021–23", "2021--23 vs 2018--19 (includes reopening)"), ("base 2017–19", "2021--22 vs 2017--19"),
                 ("base 2016–17", "2021--22 vs 2016--17"), ("base 2019 only", "2021--22 vs 2019")]:
    lines.append(lab + " & " + row_tw(win) + " \\\\")
lines.append("\\bottomrule")
write("tab_identification",
      "Identification checks for China's 2020 restrictions on Australia. Percentage difference in tonnes between targeted and "
      "other China-exposed Australian HS6 lines (17 treated, 244 control), PPML with line and year fixed effects, standard errors "
      "clustered by line. The triple difference adds every other supplier's exports to China of the same lines, with line$\\times$year "
      "fixed effects and Australia$\\times$year terms. ***, **, * denote $p<0.01$, $0.05$, $0.10$. Source: authors' calculations from BACI.",
      "tab:identification", "\n".join(lines), "lrr")

# ---------- R2.7: pass-through robustness ----------
p = r("r27_passthrough_robustness")
names = [("S0 baseline", "Baseline (Table~\\ref{tab:passthrough})"), ("S1 HS4×month FE", "HS4$\\times$month fixed effects"),
         ("S2 + HS10 FE", "+ HS10 fixed effects"), ("S3 trimmed", "Trimmed ($|\\Delta\\log p|<1$, $|\\Delta\\log q|<2$)"),
         ("S4 continuing lines", "Continuing lines only"), ("S5 unweighted", "Unweighted"),
         ("S6 no energy/precious metals", "Without HS27 and HS71"), ("S7 pooled origins + exchange rate", "Origins pooled, exchange rate as control"),
         ("P placebo (pre-period, future tariff)", "Placebo: same lines, months before the wave")]
cols = [("Trump 1.0", "CAN"), ("Trump 2.0", "CAN"), ("Trump 1.0", "CHN"), ("Trump 2.0", "CHN")]
lines = ["\\toprule", " & \\multicolumn{2}{c}{Canada} & \\multicolumn{2}{c}{China} \\\\", "\\cmidrule(lr){2-3}\\cmidrule(lr){4-5}",
         "Specification & 2018--19 & 2025--26 & 2018--19 & 2025--26 \\\\", "\\midrule"]
for key_, lab in names:
    if key_.startswith("P"): lines.append("\\midrule")
    e, s = [], []
    for w, o in cols:
        x = p[(p.window == w) & (p.origin == o) & (p.spec == key_)]
        if len(x): x = x.iloc[0]; e.append(num(x.beta) + stars(x.p)); s.append(f"({x.se:.2f})")
        else: e.append("--"); s.append("")
    lines.append(lab + " & " + " & ".join(e) + " \\\\"); lines.append(" & " + " & ".join(s) + " \\\\")
lines.append("\\bottomrule")
write("tab_passthrough_robust",
      "Robustness of tariff pass-through. Coefficient $\\beta$ of Equation~\\eqref{eq:passthrough}: the change in the pre-duty unit "
      "value for a change in $\\log(1+\\tau)$; $-\\beta$ is the share of the tariff absorbed by the exporter. Unless stated, HS2$\\times$month "
      "fixed effects, weights equal to import value a year earlier, standard errors clustered by HS6. The pooled specification uses "
      "all three origins with HS2$\\times$month and origin$\\times$HS2 effects and the twelve-month change in the bilateral exchange rate. "
      "The placebo regresses the price change in the 14 (2018) or 13 (2025) months before each wave on the tariff change the line later "
      "received. ***, **, * denote $p<0.01$, $0.05$, $0.10$. Source: authors' calculations from Census HS10 records.",
      "tab:passthroughrobust", "\n".join(lines), "lrrrr")

# ---------- R2.4: model comparison (appendix) ----------
m = r("r24_ml_model_comparison"); th = r("r24_ml_threshold_metrics")
g = m[m.cv == "grouped by HS4"].set_index("model"); rnd = m[m.cv == "random"].set_index("model")
short = {"Base rate (no skill)": "No skill (base rate)", "Logistic regression (L2)": "Logit, L2", "Lasso logistic (L1)": "Logit, L1 (lasso)",
         "SVM (RBF kernel)": "SVM, RBF kernel", "Neural network (MLP)": "Neural network", "Random forest": "Random forest",
         "Hist. gradient boosting": "Hist. gradient boosting", "XGBoost": "XGBoost", "LightGBM (paper model)": "LightGBM (paper)",
         "LightGBM, class-weighted": "LightGBM, weighted"}
lines = ["\\toprule", "Model & ROC-AUC [95\\% CI] & $\\Delta$ vs LightGBM & PR-AUC & Brier & Precision & Recall & F1 & MCC \\\\", "\\midrule"]
for mod in g.index:
    x = g.loc[mod]; t = th[(th.model == mod) & (th.threshold == "base rate")].iloc[0]
    d = "--" if pd.isna(x.AUC_minus_LightGBM) or mod.startswith("LightGBM (paper") else num(x.AUC_minus_LightGBM, 3) + (stars(x.p_two_sided) if not pd.isna(x.p_two_sided) else "")
    lines.append(f"{short[mod]} & {x.ROC_AUC:.3f} {x.ROC_AUC_95CI.replace(',', ';')} & {d} & {x.PR_AUC:.3f} & {x.Brier:.3f} & "
                 f"{t.precision:.2f} & {t.recall:.2f} & {t.F1:.2f} & {t.MCC:.2f} \\\\")
lines.append("\\bottomrule")
lg = th[(th.model == "LightGBM (paper model)")].set_index("threshold")
write("tab_ml_compare",
      "Classifiers compared on the same five folds grouped by HS4 (2{,}224 ordinary episodes, base rate 23.2\\%). Confidence "
      "intervals and the paired difference from LightGBM come from 300 bootstrap draws of HS4 families. Precision, recall, F1 "
      "and the Matthews correlation coefficient (MCC) classify an episode as a success when its predicted probability exceeds the "
      f"training-fold base rate. For LightGBM at a threshold of 0.5 they are {lg.loc['0.5'].precision:.2f}, {lg.loc['0.5'].recall:.2f}, "
      f"{lg.loc['0.5'].F1:.2f} and {lg.loc['0.5'].MCC:.2f}; at the F1-maximising threshold chosen by inner cross-validation "
      f"(mean {lg.loc['F1-optimal (inner CV)'].mean_threshold:.2f}) {lg.loc['F1-optimal (inner CV)'].precision:.2f}, "
      f"{lg.loc['F1-optimal (inner CV)'].recall:.2f}, {lg.loc['F1-optimal (inner CV)'].F1:.2f} and {lg.loc['F1-optimal (inner CV)'].MCC:.2f}. "
      f"With random folds the ROC-AUC ranges from {rnd.drop(index='Base rate (no skill)').ROC_AUC.min():.3f} to {rnd.drop(index='Base rate (no skill)').ROC_AUC.max():.3f}. "
      "The logistic models here one-hot encode the HS section, so the L2 benchmark differs slightly from Table~\\ref{tab:ml}. "
      "***, **, * denote $p<0.01$, $0.05$, $0.10$ for the paired difference. Source: authors' calculations.",
      "tab:mlcompare", "\n".join(lines), "lcrrrrrrr")

# ---------- R2.6: thresholds and windows (appendix) ----------
t1 = r("r26_threshold_ordinary"); tc = r("r26_threshold_coercion_cases"); hb = r("r26_baseline_horizon_grid")
au = tc[tc.event == "CHN→AUS 2020"].set_index("threshold")
lines = ["\\multicolumn{8}{@{}l}{\\emph{Panel A. Success threshold on $y^{*}$}} \\\\", "\\toprule",
         "Threshold & Success rate & Exchange-traded & Differentiated & Buyer share, pp & Rauch, pp & AUS 2020: actual & predicted \\\\", "\\midrule"]
for x in t1.itertuples():
    a = au.loc[round(x.threshold, 3)] if round(x.threshold, 3) in au.index else None
    lines.append(f"{x.threshold:.2f} & {100 * x.success_rate:.1f}\\% & {100 * x.exchange_traded_w:.1f}\\% & {100 * x.differentiated_n:.1f}\\% & "
                 f"{num(x.dep_share_pp, 1)}{stars(x.dep_share_p)} & {num(x.rauch_pp, 1)}{stars(x.rauch_p)} & "
                 f"{100 * a.actual_share_lost_tonnes:.0f}\\% & {100 * a.predicted:.0f}\\% \\\\")
lines += ["\\bottomrule", "\\end{tabular}", "\\end{adjustbox}", "", "\\vspace{6pt}", "\\begin{adjustbox}{max width=\\linewidth}",
          "\\begin{tabular}{@{}cccccccc@{}}", "\\multicolumn{8}{@{}l}{\\emph{Panel B. Years before and after the loss (loss years 2015--2022)}} \\\\", "\\toprule",
          "Years before & Years after & Episodes & Success rate & Exchange-traded & Differentiated & Buyer share, pp & Rauch, pp \\\\", "\\midrule"]
for x in hb.itertuples():
    lines.append(f"{x.pre_years} & {x.post_years} & {x.episodes:,} & {100 * x.success_rate:.1f}\\% & {100 * x.exchange_traded_w:.1f}\\% & "
                 f"{100 * x.differentiated_n:.1f}\\% & {num(x.dep_share_pp, 1)}{stars(x.dep_share_p)} & {num(x.rauch_pp, 1)}{stars(x.rauch_p)} \\\\")
lines.append("\\bottomrule")
write("tab_thresholds",
      "Success thresholds, baselines and horizons. Panel A re-classifies the 2{,}224 ordinary episodes at each threshold; the "
      "coefficients are from the linear probability model of Table~\\ref{tab:ml} (percentage points per standard deviation); the "
      "last two columns give, for China's 2020 restrictions on Australia, the tonne-weighted share of lost volume in lines above the "
      "threshold and the share predicted by a classifier refitted at that threshold. Panel B re-detects episodes from scratch with "
      "1 to 3 years before and after the loss; the regression has year fixed effects and HS4-clustered errors. ***, **, * denote "
      "$p<0.01$, $0.05$, $0.10$. Source: authors' calculations.",
      "tab:thresholds", "\n".join(lines), "cccccccc")

# ---------- R2.2: index validity (appendix) ----------
iv = r("r22_index_predictive_validity"); fw = r("r22_fitted_vs_equal_weights")
lab = {"Equal weights (paper)": "Equal weights (baseline)", "dep only": "Dependence only", "repl only": "Replaceability only",
       "thin only": "Thin outside market only", "diff only": "Differentiation only", "drop dep": "Drop dependence",
       "drop repl": "Drop replaceability", "drop thin": "Drop thin outside market", "drop diff": "Drop differentiation",
       "PCA weights": "First principal component weights", "Geometric mean": "Geometric mean",
       "Fitted weights (logit, grouped CV)": "Weights fitted by logit (grouped CV)"}
lines = ["\\toprule", "Index & AUC & 95\\% CI & Failure rate, least vulnerable fifth & most vulnerable fifth \\\\", "\\midrule"]
for x in iv.itertuples():
    lines.append(f"{lab[x.score]} & {x.AUC_failure:.3f} & {x.AUC_95CI.replace(',', ';')} & {100 * x.fail_rate_bottom_quintile:.0f}\\% & {100 * x.fail_rate_top_quintile:.0f}\\% \\\\")
lines.append("\\bottomrule")
wtxt = ", ".join(f"{c} {w:+.2f}" for c, w in zip(["dependence", "replaceability", "thin outside market", "differentiation"], fw.normalised))
write("tab_indexvalidity",
      "Does the 2017--19 vulnerability index predict which lost markets were not replaced? Sample: 1{,}112 Canadian and Australian "
      "products whose volume to their 2017--19 largest buyer fell by at least half by 2022--24. Failure: less than half of the lost "
      "volume re-sold elsewhere ($y^{*}<0.5$). AUC of each index for failure; 95\\% interval from 500 bootstrap draws. Fitted logit "
      f"weights, normalised: {wtxt}. Source: authors' calculations from BACI.",
      "tab:indexvalidity", "\n".join(lines), "lrcrr")
