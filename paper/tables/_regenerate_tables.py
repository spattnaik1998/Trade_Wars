"""Emit every LaTeX table in the paper straight from the notebook outputs.

Usage (from paper/):  python tables/_regenerate_tables.py [path/to/Trade_Wars]
The Trade_Wars folder is the one holding nb02_outputs/, nb02_iter2_outputs/, nb03_outputs/ and
nb04_outputs/ (produced by notebooks 02, 02b, 03 and 04). Default: the repository root (two levels up), or the
TRADE_WARS_DIR environment variable. No number in a table is typed by hand.
"""
import os, re, sys, pathlib
import numpy as np, pandas as pd

BASE = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("TRADE_WARS_DIR", pathlib.Path(__file__).resolve().parents[2]))
N2 = BASE / "nb02_outputs" / "outputs" / "tables"
N2B = BASE / "nb02_iter2_outputs" / "nb02_iter2" / "outputs" / "tables"
N2BD = BASE / "nb02_iter2_outputs" / "nb02_iter2" / "data" / "processed"
N3, N3D = BASE / "nb03_outputs" / "tables", BASE / "nb03_outputs" / "data"
N4 = BASE / "nb04_outputs" / "tables"
OUT = pathlib.Path(__file__).resolve().parent

def w(name, body):
    # every tabular is capped at the line width (shrunk only if it would overflow, never enlarged)
    body = re.sub(r"(\\begin\{tabular\}.*?\\end\{tabular\})", lambda m_: "\\begin{adjustbox}{max width=\\linewidth}\n" + m_.group(1) + "\n\\end{adjustbox}", body, flags=re.S)
    (OUT / f"{name}.tex").write_text(body.strip() + "\n", encoding="utf-8"); print("  wrote", name)

def num(x, d=2, sign=False):
    if x is None or (isinstance(x, float) and np.isnan(x)): return "--"
    s = f"{x:+,.{d}f}" if sign else f"{x:,.{d}f}"
    s = s.replace(",", "{,}")
    return s.replace("-", "$-$", 1) if s.startswith("-") else s

def pct(x, d=0, sign=False): return num(x, d, sign) + r"\%" if pd.notna(x) else "--"
def tex(s): return str(s).replace("$", r"\$").replace("&", r"\&").replace("%", r"\%").replace("_", r"\_").replace("→", r"$\rightarrow$").replace("–", "--").replace("≥", r"$\geq$").replace("~", r"$\sim$").replace("#", r"\#")

# ------------------------------------------------------------------ T: data sources (static text)
w("tab_sources", r"""
\begin{table}[H]
\caption{Data sources. All series are public. BACI is the backbone for exposure and redirection; the
Census records carry the duty paid on every US import line; the monthly partner series extend the
analysis past BACI's last year (2024).}
\label{tab:sources}
\footnotesize
\begin{tabular}{@{}p{2.5cm}p{4.1cm}p{2.6cm}p{3.6cm}@{}}
\toprule
Input & Source and series & Coverage & Used for \\
\midrule
Bilateral trade, HS6 & CEPII BACI, HS92, version 202601; value (US\$ thousand) and quantity (tonnes) & 2012--2024, annual & Exposure index, lost-market episodes, coercion cases, DiD \\[2pt]
US imports, HS10 & US Census International Trade API; customs value, first quantity, calculated duty, by origin & Jan 2016--Jul 2026, monthly; Canada, China, Australia & Effective tariffs, pass-through, event study \\[2pt]
US import prices & BLS import price indexes by locality of origin, via FRED & 2010--Aug 2026, monthly & Who pays \\[2pt]
Partner exports, HS6 & UN Comtrade (reporter data), Canada and Australia; value and net weight & Jan 2023--Jul 2026, monthly & 2025--26 shocks, reopening \\[2pt]
China's imports, HS4 & UN Comtrade (China as reporter) & Jan 2017--Dec 2024, monthly & Backfilling \\[2pt]
Australian exports, SITC & ABS \texttt{MERCH\_EXP} by destination (A\$) & Jan 2016--Jul 2026, monthly & 2020 case values \\[2pt]
Canadian trade by partner & Statistics Canada table 12-10-0011 & monthly & Aggregate checks \\[2pt]
Production & FAOSTAT Crops and livestock products (QCL), release of 31 Dec 2025 & 2008--2024 & Supply adjustment \\[2pt]
Differentiation & Rauch (1999), conservative; WITS HS1992--SITC Rev.~2 concordance & time-invariant & Exposure index, features \\[2pt]
Gravity & CEPII Gravity, version 202211 & 2021 cross-section & Features \\[2pt]
Macro context & World Bank WDI; BEA International Transactions & 1999--2025, annual & Context (Section~\ref{subsec:res_context}) \\[2pt]
Policy events & PIIE trade-war timeline; MOFCOM notices; US Studies Centre tracker; press & 2018--2026 & Event dates (Table~\ref{tab:events}) \\
\bottomrule
\end{tabular}
\end{table}
""")

# ------------------------------------------------------------------ T: events
ev = pd.read_csv(N2BD / "events_v2.csv")
ev = ev[ev.in_window.astype(str) == "True"]
rows = []
for r in ev.itertuples():
    end = "" if pd.isna(r.end) else str(r.end)
    hs = tex(r.hs_prefix).replace(",", ", ") if pd.notna(r.hs_prefix) else "--"
    rows.append(f"{tex(r.sender)} & {tex(r.target)} & {tex(r.measure)} & {hs} & {r.start} & {end or 'open'} & {tex(r.confidence)} \\\\")
w("tab_events", r"""
\begin{table}[H]
\caption{Policy events used to fix treatment windows. Dates are those of entry into force. Confidence
records how well the date and scope are documented: ``high'' for published legal notices, ``medium'' for
measures documented by a consistent secondary record, ``low'' for informal measures dated from press
reports. Rows marked as a confounder or data gap are not treatments. Sources: PIIE trade-war timeline,
MOFCOM notices, United States Studies Centre, press reports; compiled by the authors.}
\label{tab:events}
\scriptsize
\begin{adjustwidth}{-\extralength}{0cm}
\begin{tabular}{@{}llp{6.4cm}p{2.9cm}lll@{}}
\toprule
From & To & Measure & HS prefixes & Start & End & Conf. \\
\midrule
""" + "\n".join(rows) + r"""
\bottomrule
\end{tabular}
\end{adjustwidth}
\end{table}
""")

# ------------------------------------------------------------------ T: FAO timing (static)
w("tab_fao_timing", r"""
\begin{table}[H]
\caption{Aligning harvest years with export calendar years. The supply index for calendar year $t$ is
$S_t = w_0 P_t + w_1 P_{t-1}$, where $P$ is FAOSTAT production.}
\label{tab:faotiming}
\footnotesize
\begin{tabular}{@{}lccp{5.6cm}@{}}
\toprule
Reporter and product type & $w_0$ & $w_1$ & Reason \\
\midrule
Australia, winter crops (wheat, barley, canola, pulses) & 0.25 & 0.75 & Harvest in November--December; shipped mostly the next calendar year \\
Australia, summer crops (cotton, sorghum, sugar) & 0.50 & 0.50 & Harvest March--June; shipped over the following twelve months \\
Canada, all crops & 0.40 & 0.60 & Harvest August--October; crop year August--July \\
Meat, wine, dairy, wool & 1.00 & 0.00 & Continuous output \\
\bottomrule
\end{tabular}
\end{table}
""")

# ------------------------------------------------------------------ T: case windows (static; mirrors Notebook 04)
w("tab_windows", r"""
\begin{table}[H]
\caption{Fixed before--after windows for the three policy shocks. Each window compares annual averages.
The main window is used throughout; the alternatives enter the range reported in Table~\ref{tab:cases}.}
\label{tab:windows}
\footnotesize
\begin{tabular}{@{}lp{3.9cm}lp{4.3cm}@{}}
\toprule
Shock & Targeted HS prefixes & Main window & Alternatives \\
\midrule
China $\rightarrow$ Australia, 2020 & 1003, 2204, 2701, 5201, 4403, 4407, 0306, 2603, 0201, 0202, 1701 & 2018--19 vs 2021--22 & 2017--19 vs 2021--22; 2018--19 vs 2021; 2019 vs 2021--22 \\
China $\rightarrow$ Canada, canola 2019 & 1205 & 2017--18 vs 2019--20 & 2016--18 vs 2019--20; 2017--18 vs 2019 \\
US $\rightarrow$ Canada, Section 232, 2018 & 72, 73, 76 & 2016--17 vs 2018--19 & 2015--17 vs 2018--19; 2016--17 vs 2018 \\
\bottomrule
\end{tabular}
\end{table}
""")

# ------------------------------------------------------------------ T: vulnerability (high risk by buyer + clusters)
hr = pd.read_csv(N3 / "rq1_exports_at_high_risk.csv"); hr.columns = ["window"] + list(hr.columns[1:]); hr = hr.rename(columns={"United States": "US"})
cl = pd.read_csv(N3 / "rq1_cluster_profiles.csv")
vc = pd.read_parquet(N3D / "vulnerability_clusters.parquet")
sh = vc.groupby(["cluster_label", "reporter"]).exports.sum().unstack(fill_value=0); sh = 100 * sh / sh.sum()
rows_hr = []
for r in hr.sort_values(["reporter", "window"]).itertuples():
    rows_hr.append(f"{r.reporter} & {r.window} & {num(r.total_high_risk_bn, 1)} & {num(r.share_of_all_exports_pct, 1)} & "
                   f"{num(r.US, 1)} & {num(r.China, 1)} & {num(r.Other, 1)} \\\\")
rows_cl = []
for r in cl.sort_values("exports_bn", ascending=False).itertuples():
    rows_cl.append(f"{tex(r.label)} & {num(int(r.n), 0)} & {num(r.exports_bn, 0)} & {num(r.top_share, 2)} & {num(r.rep_share_in_buyer, 2)} & {num(r.sh_usa, 2)} & {num(r.sh_china, 2)} & {num(r.rauch_num, 2)} & {num(sh.loc[r.label, 'CAN'], 1)} & {num(sh.loc[r.label, 'AUS'], 1)} \\\\")
w("tab_vulnerability", r"""
\begin{table}[H]
\caption{Export exposure. Panel A: annual exports in the 20\% of products ranked most vulnerable by the
index of Equation~\eqref{eq:vindex}, split by each product's largest buyer (US\$ billion per year).
Panel B: the three exposure types found by $k$-means ($k=3$ by silhouette) on products with at least
US\$1 million of exports in 2022--24; feature columns are cluster means, the last two columns the
share of each reporter's 2022--24 exports in the cluster. Source: authors' calculations from BACI.}
\label{tab:vulnerability}
\footnotesize
\begin{adjustwidth}{-\extralength}{0cm}
\centering
\begin{tabular}{@{}llrrrrr@{}}
\multicolumn{7}{@{}l}{\emph{Panel A. Exports in the most vulnerable quintile of products}} \\
\toprule
Reporter & Window & Total & \% of exports & Largest buyer US & China & Other \\
\midrule
""" + "\n".join(rows_hr) + r"""
\bottomrule
\end{tabular}

\vspace{6pt}
\begin{tabular}{@{}lrrrrrrrrr@{}}
\multicolumn{10}{@{}l}{\emph{Panel B. Exposure types, 2022--24}} \\
\toprule
Cluster & Products & US\$ bn & Top-buyer & Our share & US & China & Rauch & \% of CAN & \% of AUS \\
 & & & share & of buyer & share & share & (0--1) & exports & exports \\
\midrule
""" + "\n".join(rows_cl) + r"""
\bottomrule
\end{tabular}
\end{adjustwidth}
\end{table}
""")

# ------------------------------------------------------------------ T: chokepoints
ck = pd.read_csv(N3 / "rq1b_chokepoints_timeseries.csv")
cm = pd.read_csv(N3 / "rq1b_critical_minerals_2024.csv").set_index("reporter")
yrs = [2012, 2016, 2018, 2020, 2022, 2024]
rows = []
for rep in ["CAN", "AUS"]:
    s = ck[ck.reporter == rep].set_index("t")
    rows.append(f"{rep} & share of imports (\\%) & " + " & ".join(num(s.loc[y, 'share_of_imports_pct'], 1) for y in yrs) + r" \\")
    rows.append(f" & products & " + " & ".join(num(s.loc[y, 'n_chokepoints'], 0) for y in yrs) + r" \\")
    rows.append(f" & US\\$ bn & " + " & ".join(num(s.loc[y, 'chokepoint_value_bn'], 1) for y in yrs) + r" \\")
cmrows = "\n".join(f"{r} & {num(cm.loc[r,'crit_products'],0)} & {num(cm.loc[r,'crit_imports_m'],0)} & {num(cm.loc[r,'china_share_value_weighted_pct'],0)} & {num(cm.loc[r,'n_chokepoints'],0)} \\\\" for r in ["CAN", "AUS"])
w("tab_chokepoints", r"""
\begin{table}[H]
\caption{Import chokepoints: products in which China supplies at least half of the reporter's imports
\emph{and} at least half of world exports. Lower panel: imports whose HS description names a critical
mineral, 2024. Source: authors' calculations from BACI.}
\label{tab:chokepoints}
\footnotesize
\begin{tabular}{@{}ll""" + "r" * len(yrs) + r"""@{}}
\toprule
 & & """ + " & ".join(str(y) for y in yrs) + r""" \\
\midrule
""" + "\n".join(rows) + r"""
\bottomrule
\end{tabular}

\vspace{6pt}
\begin{tabular}{@{}lrrrr@{}}
\toprule
Reporter & Critical-mineral products & Imports (US\$ m) & China's share (\%) & Chokepoints \\
\midrule
""" + cmrows + r"""
\bottomrule
\end{tabular}
\end{table}
""")

# ------------------------------------------------------------------ T: pass-through
pt = pd.read_csv(N2 / "rq3_passthrough.csv")
rows = []
for win in pt.window.unique():
    lab = "2018--19 (Mar 2018--Dec 2019)" if "1.0" in win else "2025--26 (Mar 2025--Jul 2026)"
    rows.append(r"\multicolumn{7}{@{}l}{\emph{" + lab + r"}} \\")
    for smp in ["All origins", "CHN", "CAN", "AUS"]:
        u = pt[(pt.window == win) & (pt["sample"] == smp) & (pt.outcome == "dlog_uv")]
        q = pt[(pt.window == win) & (pt["sample"] == smp) & (pt.outcome == "dlog_q")]
        if u.empty: continue
        u, q = u.iloc[0], q.iloc[0]
        lo, hi = u.beta - 1.96 * u.se, u.beta + 1.96 * u.se
        name = {"All origins": "Pooled (three origins)", "CHN": "China", "CAN": "Canada", "AUS": "Australia"}[smp]
        rows.append(f"\\quad {name} & {num(u.beta, 2, True)} & ({num(u.se, 2)}) & [{num(lo, 2)}, {num(hi, 2)}] & {num(q.beta, 2, True)} & ({num(q.se, 2)}) & {num(int(u.n), 0)} \\\\")
w("tab_passthrough", r"""
\begin{table}[H]
\caption{Tariff pass-through into pre-tariff import prices. Each row is Equation~\eqref{eq:passthrough}
estimated on twelve-month changes for HS10--origin pairs, weighted by lagged import value, with
HS2$\times$month fixed effects (and origin$\times$month in the pooled rows); standard errors clustered by
HS6. A coefficient of zero means US buyers bore the whole tariff; $-1$ means the exporter absorbed it.
The pooled sample contains the three origins the Census extract covers. Source: authors' calculations
from Census HS10 records.}
\label{tab:passthrough}
\footnotesize
\begin{tabular}{@{}lrrcrrr@{}}
\toprule
 & \multicolumn{3}{c}{Unit value (pre-tariff)} & \multicolumn{2}{c}{Quantity} & \\
\cmidrule(lr){2-4}\cmidrule(lr){5-6}
Sample & $\beta$ & s.e. & 95\% CI & $\beta$ & s.e. & $N$ \\
\midrule
""" + "\n".join(rows) + r"""
\bottomrule
\end{tabular}
\end{table}
""")

# ------------------------------------------------------------------ T: redirection outcomes
oc = pd.read_csv(N4 / "s2_outcome_comparison.csv", index_col=0)
br = pd.read_csv(N4 / "s2_by_rauch.csv", index_col=0)
labels = {"farm · raw": "Farm products, raw", "farm · supply-adjusted": "Farm products, supply-adjusted",
          "all · raw": "All episodes, raw", "all · demand-adjusted": "All episodes, demand-adjusted", "all · y_star (main)": "All episodes, main outcome $y^{*}$"}
rows = [f"{labels[i]} & {num(r['median'], 2, True)} & {num(100 * r.share_success, 1)} & {num(100 * r.share_at_minus1, 1)} \\\\" for i, r in oc.iterrows()]
rrows = [f"{ {'w': 'Exchange-traded (w)', 'r': 'Reference-priced (r)', 'n': 'Differentiated (n)'}[i] } & {num(int(r.n), 0)} & {num(r.median_y, 2, True)} & {num(100 * r.success, 1)} \\\\" for i, r in br.loc[["w", "r", "n"]].iterrows()]
w("tab_outcomes", r"""
\begin{table}[H]
\caption{Redirection after ordinary lost markets, 2014--2023. Redirection is the share of the lost volume
re-sold to other buyers within two years (Equations~\eqref{eq:raw}--\eqref{eq:ystar}), clipped to
$[-1,2]$; success means at least half. Farm products are the 96 episodes whose product maps to a FAOSTAT
production series. Panel B uses the main outcome. Source: authors' calculations from BACI and FAOSTAT.}
\label{tab:outcomes}
\footnotesize
\begin{tabular}{@{}lrrr@{}}
\multicolumn{4}{@{}l}{\emph{Panel A. Outcome definitions}} \\
\toprule
Sample and measure & Median & Success (\%) & At $-1$ (\%) \\
\midrule
""" + "\n".join(rows) + r"""
\bottomrule
\end{tabular}

\vspace{6pt}
\begin{tabular}{@{}lrrr@{}}
\multicolumn{4}{@{}l}{\emph{Panel B. By Rauch differentiation}} \\
\toprule
Product type & Episodes & Median $y^{*}$ & Success (\%) \\
\midrule
""" + "\n".join(rrows) + r"""
\bottomrule
\end{tabular}
\end{table}
""")

# ------------------------------------------------------------------ T: ML performance + LPM
pf_ = pd.read_csv(N4 / "s3_ml_performance.csv")
rows = []
for r in pf_.itertuples():
    ci = r.AUC_95CI if isinstance(r.AUC_95CI, str) else ""
    rows.append(f"{tex(r.cv)} & {tex(r.model)} & {num(r.AUC, 3)} & {ci.replace(',', ';') if ci else ''} & {num(r.Brier, 3)} & {num(r.Spearman, 3)} \\\\")
lp = pd.read_csv(N4 / "s3_lpm_drivers.csv")
keep = ["z_dep_share", "z_uv_ratio", "z_row_trend", "z_rauch_num", "z_rep_share_in_buyer", "z_outside_room", "z_outside_growth", "z_log_dist", "z_log_pre_v", "farm_i", "is_CAN"]
lab2 = {"farm_i": "Farm product (FAOSTAT-matched)"}
lrows = []
for c in keep:
    r = lp[lp.Coefficient == c].iloc[0]
    star = "***" if r["Pr(>|t|)"] < 0.01 else ("**" if r["Pr(>|t|)"] < 0.05 else ("*" if r["Pr(>|t|)"] < 0.1 else ""))
    lrows.append(f"{tex(lab2.get(c, r.label))} & {num(100 * r.Estimate, 1, True)}{star} & ({num(100 * r['Std. Error'], 1)}) \\\\")
w("tab_ml", r"""
\begin{table}[H]
\caption{What predicts re-selling at least half of a lost market. Panel A: out-of-fold performance on the
2,224 ordinary episodes (base rate 23.2\%); the 95\% interval resamples HS4 families. Brier is the mean
squared error of the predicted probability; Spearman is the rank correlation of the regressor with $y^{*}$.
Panel B: linear probability model, percentage points per standard deviation of each predetermined
feature (binary variables: per unit), with year and HS-section fixed effects, standard errors clustered
by HS4; all 24 features are included, a subset is shown. ***, **, * denote $p<0.01$, $0.05$, $0.10$.
Source: authors' calculations.}
\label{tab:ml}
\footnotesize
\begin{tabular}{@{}llrcrr@{}}
\multicolumn{6}{@{}l}{\emph{Panel A. Cross-validated performance}} \\
\toprule
Folds & Model & AUC & 95\% CI & Brier & Spearman \\
\midrule
""" + "\n".join(rows) + r"""
\bottomrule
\end{tabular}

\vspace{6pt}
\begin{tabular}{@{}lrr@{}}
\multicolumn{3}{@{}l}{\emph{Panel B. Linear probability model}} \\
\toprule
Feature (measured in $t-2$, $t-1$) & pp & (s.e.) \\
\midrule
""" + "\n".join(lrows) + r"""
\bottomrule
\end{tabular}
\end{table}
""")

# ------------------------------------------------------------------ T: coercion cases
ca = pd.read_csv(N4 / "s4_coercion_cases_all_windows.csv")
rng = ca.groupby(["event", "group"]).redirect_main.agg(["min", "max"])
m = ca[ca.window == "main"].copy()
order = {"CHN→AUS 2020": 0, "CHN→CAN canola 2019": 1, "US→CAN Sec.232 2018": 2}
m["o"] = m.event.map(order); m = m.sort_values(["o", "lost_kt"], ascending=[True, False])
rows, cur = [], None
for r in m.itertuples():
    if r.event != cur:
        cur = r.event; rows.append(r"\multicolumn{8}{@{}l}{\emph{" + tex(r.event) + r"}} \\")
    lo, hi = rng.loc[(r.event, r.group)]
    flag = "" if r.reliable else r"$^{\dagger}$"
    rows.append(f"\\quad {tex(r.group)}{flag} & {num(r.hs6_lines, 0)} & {num(r.lost_kt, 0)} & {num(r.lost_share_of_exports_pct, 0)} & {num(r.redirect_raw, 2, True)} & "
                f"{num(r.supply_change_pct, 0, True) if pd.notna(r.supply_change_pct) else '--'} & {num(r.redirect_main, 2, True)} & [{num(lo, 2)}, {num(hi, 2)}] \\\\")
w("tab_cases", r"""
\begin{table}[H]
\caption{Redirection after the three policy shocks, by product group. Lost volume and the redirection
ratios use the main windows of Table~\ref{tab:windows}. ``Adjusted'' nets out the change in the reporter's
own production for farm products (production change shown) and the change in world import volume
outside the reporter for all others. The range is the adjusted ratio across the alternative windows.
$^{\dagger}$The lost market was under 10\% of the product's exports, so the ratio divides one small
difference by another and is not interpreted. Source: authors' calculations from BACI and FAOSTAT.}
\label{tab:cases}
\footnotesize
\begin{adjustwidth}{-\extralength}{0cm}
\centering
\begin{tabular}{@{}lrrrrrrc@{}}
\toprule
Product group & HS6 & Lost & Lost, \% & Raw & Production & Adjusted & Range across \\
 & lines & (kt) & of exports & ratio & change (\%) & ratio & windows \\
\midrule
""" + "\n".join(rows) + r"""
\bottomrule
\end{tabular}
\end{adjustwidth}
\end{table}
""")

ex = pd.read_csv(N4 / "s4_excess_success_vs_model.csv")
def ci_pp(s):
    m_ = re.findall(r"[+-]?\d*\.\d+", str(s))
    return "[" + ", ".join(num(100 * float(x), 0, True) for x in m_) + "]" if len(m_) == 2 else "n/a (one line)"
rows = [f"{tex(r.event)} & {num(r.lines, 0)} & {num(100 * r.actual_success_w, 0)} & {num(100 * r.predicted_w, 0)} & {num(100 * r.excess_w, 0, True)} & {ci_pp(r.excess_95CI)} & {num(100 * r.actual_success_lines, 0)} & {num(100 * r.predicted_lines, 0)} \\\\" for r in ex.itertuples()]
w("tab_excess", r"""
\begin{table}[H]
\caption{Did the coerced products re-sell more than ordinary lost markets predict? ``Actual'' is the
share of lost tonnes in HS6 lines whose main outcome reached one half; ``Predicted'' is the classifier's
probability for the same lines, trained only on ordinary episodes. Tonne-weighted columns first,
unweighted line averages last. The interval resamples lines (500 draws); canola is a single line.
Source: authors' calculations.}
\label{tab:excess}
\footnotesize
\begin{tabular}{@{}lrrrrcrr@{}}
\toprule
 & & \multicolumn{4}{c}{Weighted by lost tonnes} & \multicolumn{2}{c}{Per line} \\
\cmidrule(lr){3-6}\cmidrule(lr){7-8}
Shock & Lines & Actual \% & Predicted \% & Excess (pp) & 95\% CI & Actual \% & Pred.\ \% \\
\midrule
""" + "\n".join(rows) + r"""
\bottomrule
\end{tabular}
\end{table}
""")

# ------------------------------------------------------------------ T: DiD event study
dt = pd.read_csv(N4 / "s5_did_event_study.csv")
def col(ev, oc):
    s = dt[(dt.event == ev) & (dt.outcome == oc)].set_index("year")
    return s
A1, A2 = col("CHN→AUS 2020", "to coercer"), col("CHN→AUS 2020", "to rest of world")
B1, B2 = col("US→CAN Sec.232 2018", "to coercer"), col("US→CAN Sec.232 2018", "to rest of world")
def cell(s, y):
    if y not in s.index: return "--"
    r = s.loc[y]
    if r.Estimate == 0 and (pd.isna(r["Std. Error"])): return r"\emph{ref.}"
    p = r["Pr(>|t|)"]; star = "***" if p < 0.01 else ("**" if p < 0.05 else ("*" if p < 0.1 else ""))
    return f"{num(r.Estimate, 2, True)}{star}"
rows = [f"{y} & {cell(A1, y)} & {cell(A2, y)} & {cell(B1, y)} & {cell(B2, y)} \\\\" for y in range(2012, 2025)]
nt_a, nc_a = int(dt[dt.event == "CHN→AUS 2020"].n_treated.iloc[0]), int(dt[dt.event == "CHN→AUS 2020"].n_control.iloc[0])
nt_b, nc_b = int(dt[dt.event == "US→CAN Sec.232 2018"].n_treated.iloc[0]), int(dt[dt.event == "US→CAN Sec.232 2018"].n_control.iloc[0])
w("tab_did", r"""
\begin{table}[H]
\caption{Event-study coefficients $\beta_y$ of Equation~\eqref{eq:did}: log-point difference in tonnes
between targeted and other exposed HS6 lines, relative to the reference year, estimated by PPML with line
and year fixed effects and standard errors clustered by line. China$\rightarrow$Australia: """ + f"{nt_a} targeted and {nc_a} control lines" + r""", reference 2019.
US$\rightarrow$Canada Section 232: """ + f"{nt_b} targeted and {nc_b} control lines" + r""", reference 2017. ***, **, * denote
$p<0.01$, $0.05$, $0.10$. Source: authors' calculations from BACI.}
\label{tab:did}
\footnotesize
\begin{tabular}{@{}lrrrr@{}}
\toprule
 & \multicolumn{2}{c}{China $\rightarrow$ Australia, 2020} & \multicolumn{2}{c}{US $\rightarrow$ Canada, 2018} \\
\cmidrule(lr){2-3}\cmidrule(lr){4-5}
Year & To China & To rest of world & To US & To rest of world \\
\midrule
""" + "\n".join(rows) + r"""
\bottomrule
\end{tabular}
\end{table}
""")

# ------------------------------------------------------------------ T: RI + placebo
ri = pd.read_csv(N4 / "s6_randomisation_inference.csv")
pl = pd.read_csv(N4 / "s6_placebo_windows.csv")
rrows = [f"{tex(r.stat).capitalize()} & {num(100 * (np.exp(r.targeted) - 1), 0, True)} & {num(100 * (np.exp(r.random_sets_median) - 1), 0, True)} & {'$<$0.0005' if r.one_sided_p == 0 else num(r.one_sided_p, 3)} \\\\" for r in ri.itertuples()]
prow = [f"{tex(r.window)} & {num(r.treated_china_median_pct, 0, True)} & {num(r.control_china_median_pct, 0, True)} & {num(r.treated_row_median_pct, 0, True)} & {num(r.control_row_median_pct, 0, True)} \\\\" for r in pl.itertuples()]
w("tab_ri", r"""
\begin{table}[H]
\caption{China$\rightarrow$Australia: randomisation inference and placebo windows. Panel A compares the
median change in tonnes (2018--19 to 2021--22) across the targeted lines with its distribution across
2,000 random sets of the same number of untargeted China-exposed lines; the $p$-value is the share of
random sets at least as extreme (one-sided). Panel B applies the same before--after comparison to windows
with no restriction in force. All figures are median per-line percentage changes. Source: authors'
calculations from BACI.}
\label{tab:ri}
\footnotesize
\begin{tabular}{@{}lrrr@{}}
\multicolumn{4}{@{}l}{\emph{Panel A. Randomisation inference}} \\
\toprule
Statistic & Targeted (\%) & Random sets, median (\%) & $p$ \\
\midrule
""" + "\n".join(rrows) + r"""
\bottomrule
\end{tabular}

\vspace{6pt}
\begin{tabular}{@{}lrrrr@{}}
\multicolumn{5}{@{}l}{\emph{Panel B. Placebo windows (median \% change in tonnes)}} \\
\toprule
 & \multicolumn{2}{c}{To China} & \multicolumn{2}{c}{To rest of world} \\
\cmidrule(lr){2-3}\cmidrule(lr){4-5}
Window & Targeted & Control & Targeted & Control \\
\midrule
""" + "\n".join(prow) + r"""
\bottomrule
\end{tabular}
\end{table}
""")

# ------------------------------------------------------------------ T: backfilling
bf = pd.read_csv(N2 / "backfilling_china_imports.csv", dtype={"hs4": str})
rows = [f"{tex(r.product)} & {r.hs4} & {r.focus} & {num(r.focus_share_2019, 1)} & {num(r.focus_share_2022, 1)} & {num(r.focus_share_2024, 1)} & {tex(r.top_backfillers)} \\\\" for r in bf.itertuples()]
w("tab_backfill", r"""
\begin{table}[H]
\caption{Who replaced the coerced supplier in China's market. Share of China's imports (by value) supplied
by the targeted country, and the three suppliers whose share rose most between 2019 and 2022. Iron ore,
never restricted, is a placebo. Source: authors' calculations from UN Comtrade (China as reporter).}
\label{tab:backfill}
\footnotesize
\begin{tabular}{@{}llcrrrp{5.2cm}@{}}
\toprule
Product & HS4 & Supplier & 2019 (\%) & 2022 (\%) & 2024 (\%) & Largest gains in share, 2019--22 \\
\midrule
""" + "\n".join(rows) + r"""
\bottomrule
\end{tabular}
\end{table}
""")

# ------------------------------------------------------------------ T: Canada 2025 (China measures) — values + volumes
cc = pd.read_csv(N2 / "rq2b_can_china_2025_redirection.csv")
md = (N2B / "nb02_iter2_findings.md").read_text(encoding="utf-8")
vol = {}
for m_ in re.finditer(r"Canada (.+?) \((\d{4}-\d{2})–(\d{4}-\d{2}), before the Mar-2026 deal\): China volume ([+-]?\d+)% yoy; redirection by VOLUME ([+-]?[\d.]+) vs by value ([+-]?[\d.]+); unit value ([+-]?[\d.]+)%", md):
    vol[m_.group(1)] = dict(a=m_.group(2), b=m_.group(3), cvol=float(m_.group(4)), rq=float(m_.group(5)), rv=float(m_.group(6)), uv=float(m_.group(7)))
rows = []
for r in cc.itertuples():
    v = vol.get(r.product, {})
    rows.append(f"{tex(r.product)} & {num(r.china_share_before, 0)} & {num(r.china_before, 0)} & {num(r.china_after, 0)} & {num(v.get('cvol'), 0, True) if v else '--'} & "
                f"{num(r.redirection_yoy, 2, True)} & {num(v.get('rq'), 2, True) if v else '--'} & {num(v.get('uv'), 1, True) if v else '--'} \\\\")
w("tab_canada_china", r"""
\begin{table}[H]
\caption{Canada's exports under China's 2025 measures, twelve months after each measure against the same
months a year earlier (canola seed from August 2025, the rest from March 2025), before the arrangement
that took effect on 1 March 2026. Value columns in US\$ million; the volume column and the volume-based
redirection use the months to February 2026. A redirection by volume well above that by value, with a
falling unit value, means the goods found buyers at a discount. Source: authors' calculations from UN
Comtrade (Canada as reporter).}
\label{tab:canchina}
\footnotesize
\begin{adjustwidth}{-\extralength}{0cm}
\centering
\begin{tabular}{@{}lrrrrrrr@{}}
\toprule
 & China's share & \multicolumn{2}{c}{To China (US\$ m)} & China & \multicolumn{2}{c}{Redirection} & Unit value \\
\cmidrule(lr){3-4}\cmidrule(lr){6-7}
Product (HS) & before (\%) & before & after & volume (\%) & by value & by volume & change (\%) \\
\midrule
""" + "\n".join(rows) + r"""
\bottomrule
\end{tabular}
\end{adjustwidth}
\end{table}
""")

# ------------------------------------------------------------------ T: Canada -> US 2025
cu = pd.read_csv(N2 / "rq2b_can_exports_to_us_trump2.csv")
net = {}
for m_ in re.finditer(r"- (.+?): to US ([+-]?[\d.]+)% \(prior year ([+-]?[\d.]+)%\), to rest of world ([+-]?[\d.]+)% \(prior year ([+-]?[\d.]+)%\); redirection raw ([+-]?[\d.]+) → net of prior-year trend ([^\s(]+)", md):
    net[m_.group(1).strip()] = dict(us_prior=float(m_.group(3)), row_prior=float(m_.group(5)), net=m_.group(7).rstrip("."))
rows = []
for r in cu.itertuples():
    n = net.get(r.group, {})
    nv = n.get("net", "--"); nv = num(float(nv), 2, True) if nv not in ("--", "n/a") else ("n/a" if nv == "n/a" else "--")
    rows.append(f"{tex(r.group)} & {num(r.us_share_before, 0)} & {num(r.us_change_pct, 1, True)} & {num(n.get('us_prior'), 1, True) if n else '--'} & {num(r.row_change_pct, 1, True)} & {num(n.get('row_prior'), 1, True) if n else '--'} & {num(r.redirection, 2, True)} & {nv} \\\\")
for key_ in ["Crude oil (2709)", "All goods excl. crude"]:
    n = net.get(key_)
    if n: rows.append(f"{tex(key_)} & -- & -- & {num(n['us_prior'], 1, True)} & -- & {num(n['row_prior'], 1, True)} & -- & {num(float(n['net']), 2, True) if n['net'] not in ('n/a',) else 'n/a'} \\\\")
w("tab_canada_us", r"""
\begin{table}[H]
\caption{Canada's exports to the United States under the 2025 tariffs: March 2025--February 2026 against
the same months a year earlier (values). ``Prior'' columns give the change a year before, and the last
column nets that trend out of both markets before forming the ratio; n/a means sales to the US fell no
faster than their prior trend. Source: authors' calculations from UN Comtrade (Canada as reporter).}
\label{tab:canus}
\footnotesize
\begin{adjustwidth}{-\extralength}{0cm}
\centering
\begin{tabular}{@{}lrrrrrrr@{}}
\toprule
 & US share & \multicolumn{2}{c}{To US (\%)} & \multicolumn{2}{c}{To rest of world (\%)} & \multicolumn{2}{c}{Redirection} \\
\cmidrule(lr){3-4}\cmidrule(lr){5-6}\cmidrule(lr){7-8}
Product group & before (\%) & change & prior & change & prior & raw & net of trend \\
\midrule
""" + "\n".join(rows) + r"""
\bottomrule
\end{tabular}
\end{adjustwidth}
\end{table}
""")

# ------------------------------------------------------------------ T: index robustness
ir = pd.read_csv(N4 / "s7_vulnerability_robustness.csv")
rows = []
for r in ir.itertuples():
    rows.append(f"{tex(r.variant)} & {r.top_pct} & {r.reporter} & {num(r.spearman_vs_baseline, 2)} & {num(r.jaccard_top20_vs_baseline, 2) if pd.notna(r.jaccard_top20_vs_baseline) else '--'} & {num(r.high_risk_bn, 0)} & {num(r.share_to_US_pct, 0)} & {num(r.share_to_CHN_pct, 0)} \\\\")
w("tab_index_robust", r"""
\begin{table}[H]
\caption{How much the exposure result depends on the construction of the index. Each variant re-ranks
products in 2022--24. Spearman is the rank correlation with the baseline index; Jaccard is the overlap of
the top-20\% sets. The last three columns give the export value flagged and the share of it whose
largest buyer is the United States or China. Source: authors' calculations from BACI.}
\label{tab:indexrobust}
\footnotesize
\begin{tabular}{@{}lrlrrrrr@{}}
\toprule
Variant & Top \% & Rep. & Spearman & Jaccard & US\$ bn & to US (\%) & to China (\%) \\
\midrule
""" + "\n".join(rows) + r"""
\bottomrule
\end{tabular}
\end{table}
""")

# ------------------------------------------------------------------ T: episode sensitivity
es = pd.read_csv(N4 / "s8_episode_sensitivity.csv")
rows = [f"{num(100 * r.min_drop, 0)} & {num(100 * r.min_dep_share, 0)} & {num(100 * r.buyer_imports_held, 0)} & {num(r.episodes, 0)} & {num(100 * r.success_rate, 1)} & {num(r.median_y, 2, True)} & {num(100 * r.success_CAN, 1)} & {num(100 * r.success_AUS, 1)} & {num(100 * r.success_w, 1)} & {num(100 * r.success_n, 1)} \\\\" for r in es.itertuples()]
w("tab_sensitivity", r"""
\begin{table}[H]
\caption{Sensitivity of the lost-market results to the episode definition. Each row re-detects the
ordinary episodes with a different minimum fall in volume to the buyer, minimum share of the product's
exports taken by the buyer, and minimum share of its own earlier imports the buyer kept buying. The row
50--10--70 is the baseline. Success rates use the main outcome. Source: authors' calculations.}
\label{tab:sensitivity}
\scriptsize
\begin{tabular}{@{}rrrrrrrrrr@{}}
\toprule
Drop & Buyer & Buyer & & Success & Median & \multicolumn{2}{c}{Success by reporter} & \multicolumn{2}{c}{Success by type} \\
\cmidrule(lr){7-8}\cmidrule(lr){9-10}
$\geq$\% & share $\geq$\% & kept $\geq$\% & Episodes & (\%) & $y^{*}$ & CAN & AUS & w & n \\
\midrule
""" + "\n".join(rows) + r"""
\bottomrule
\end{tabular}
\end{table}
""")
print("done:", OUT)
