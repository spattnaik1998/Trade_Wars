"""Copy the paper's figures from the notebook outputs into figures/ under stable names.

Usage (from paper/):  python figures/_collect_figures.py [path/to/Trade_Wars]
Figures are rendered by notebooks 02, 02b, 03 and 04; this script only collects them. A final styling
pass (one font, no in-plot titles, vector PDF) is planned once the figure list is settled.
"""
import os, sys, shutil, pathlib
BASE = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("TRADE_WARS_DIR", pathlib.Path(__file__).resolve().parents[2]))
OUT = pathlib.Path(__file__).resolve().parent
N2 = BASE / "nb02_outputs" / "outputs" / "figures"
N2B = BASE / "nb02_iter2_outputs" / "nb02_iter2" / "outputs" / "figures"
N3, N4 = BASE / "nb03_outputs" / "figures", BASE / "nb04_outputs" / "figures"
FIGS = {
    "fig_us_balance.png": N2 / "rq4_us_bilateral_goods_balance.png",
    "fig_high_risk_by_buyer.png": N3 / "rq1_exports_high_risk_by_buyer.png",
    "fig_exposure_clusters.png": N3 / "rq1_exposure_clusters.png",
    "fig_chokepoints.png": N3 / "rq1b_chokepoint_share.png",
    "fig_effective_tariff.png": N2 / "rq3_effective_tariff_by_origin.png",
    "fig_import_prices.png": N2B / "fixB_import_prices_manufactured.png",
    "fig_event_study_us.png": N2B / "fixE_event_study_trump2.png",
    "fig_farm_supply_adjusted.png": N4 / "s2_farm_raw_vs_supply_adjusted.png",
    "fig_shap.png": N4 / "s3_shap_importance.png",
    "fig_did_aus.png": N4 / "s5_did_chn_aus_2020.png",
    "fig_ri_aus.png": N4 / "s6_randomisation_inference.png",
    "fig_aus_cases.png": N4 / "s4_aus_raw_vs_adjusted.png",
    "fig_canada_china_2025.png": N2B / "fixF_can_china_2025_volumes.png",
    "fig_crude_tmx.png": N2B / "fixC_crude_non_us_share_tmx.png",
}
for dst, src in FIGS.items():
    shutil.copy2(src, OUT / dst); print("  copied", dst)
