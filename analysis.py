"""Wise vs PayPal teardown analysis. Reads data/kpi_comparison.csv (sourced inputs),
prints derived metrics and writes 3 SVG charts to charts/.
Periods aligned to quarter ended 2026-09-30: Wise Q2 FY27 vs PayPal Q3 2026.
Definitions differ (Wise cross-border volume vs PayPal total TPV) — see README limitations.
"""
import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).parent
rows = list(csv.DictReader(open(ROOT / "data/kpi_comparison.csv")))
def val(company, metric, period_contains):
    for r in rows:
        if r["company"] == company and r["metric"] == metric and period_contains in r["period"]:
            return float(r["value"])
    raise KeyError((company, metric, period_contains))

wise_vol = val("Wise", "Cross-border volume", "Q2 FY27")          # $B
wise_rev = val("Wise", "Net revenue", "Q2 FY27")                   # $M
wise_take = val("Wise", "Cross-border take rate", "Q2 FY27")       # %
wise_cust = val("Wise", "Active customers (quarter)", "Q2 FY27")   # M
pp_tpv = val("PayPal", "Total payment volume (TPV)", "Q3 2026")    # $B
pp_rev = val("PayPal", "Net revenues", "Q3 2026")                  # $M
pp_acct = val("PayPal", "Active accounts", "Q3 2026")              # M
pp_tm = val("PayPal", "Transaction margin dollars", "Q3 2026")     # $M

derived = {
    "Wise cross-border take rate % (reported)": wise_take,
    "PayPal revenue / TPV % (derived take)": pp_rev / (pp_tpv * 1000) * 100,
    "PayPal prior-year revenue / TPV % (8417/458088)": 8417 / 458088 * 100,
    "Scale ratio PayPal TPV / Wise cross-border volume": pp_tpv / wise_vol,
    "Scale ratio PayPal revenue / Wise net revenue (quarter)": pp_rev / wise_rev,
    "Wise net revenue per quarterly active customer $": wise_rev / wise_cust,
    "PayPal net revenue per active account $ (quarter)": pp_rev / pp_acct,
    "Wise cross-border volume per quarterly active customer $": wise_vol * 1000 / wise_cust,
    "PayPal TPV per active account $ (quarter)": pp_tpv * 1000 / pp_acct,
    "PayPal transaction margin % of revenue": pp_tm / pp_rev * 100,
    "Growth delta volume pts (Wise +22 vs PayPal +6)": 22 - 6,
    "Growth delta revenue pts (Wise +21 vs PayPal +2)": 21 - 2,
    "Growth delta customers pts (Wise +20 vs PayPal +0.6)": 20 - 0.6,
}
for k, v in derived.items():
    print(f"{k:58s} {v:,.2f}")

plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
W, P = "#163300", "#003087"  # Wise-ish dark green, PayPal-ish blue

# 1 Growth head-to-head
labels = ["Volume", "Revenue", "Active\ncustomers"]
wise_g = [22, 21, 20]; pp_g = [6, 2, 0.6]
fig, ax = plt.subplots(figsize=(7, 4))
x = range(len(labels)); w = 0.38
ax.bar([i - w/2 for i in x], wise_g, w, label="Wise (Q2 FY27)", color=W)
ax.bar([i + w/2 for i in x], pp_g, w, label="PayPal (Q3 2026)", color=P)
for i, (a, b) in enumerate(zip(wise_g, pp_g)):
    ax.text(i - w/2, a + 0.5, f"+{a:g}%", ha="center", fontsize=9)
    ax.text(i + w/2, b + 0.5, f"+{b:g}%", ha="center", fontsize=9)
ax.set_xticks(list(x)); ax.set_xticklabels(labels); ax.set_ylabel("YoY growth %")
ax.set_title("Same quarter, different engines: growth head-to-head"); ax.legend(frameon=False)
fig.tight_layout(); fig.savefig(ROOT / "charts/growth_head_to_head.svg"); plt.close(fig)

# 2 Take-rate compression vs volume growth
fig, ax = plt.subplots(figsize=(7, 4))
ax.bar(["Wise\ncross-border take", "PayPal\nrevenue / TPV"], [0.52, 1.84], 0.5, label="Prior year", color="#bbbbbb")
ax.bar(["Wise\ncross-border take", "PayPal\nrevenue / TPV"], [0.49, derived["PayPal revenue / TPV % (derived take)"]], 0.5, label="Latest quarter", color=[W, P])
ax.set_ylabel("Take rate %"); ax.set_title("Both cut price — only one bought growth with it")
ax.legend(frameon=False)
for i, t in enumerate(["-3 bps\nvolume +22%", "-8 bps\nTPV +6%"]):
    ax.text(i, max([0.52, 1.84][i], [0.49, 1.76][i]) + 0.06, t, ha="center", fontsize=9)
fig.tight_layout(); fig.savefig(ROOT / "charts/take_rate_compression.svg"); plt.close(fig)

# 3 Scale vs monetization (quarter)
fig, axes = plt.subplots(1, 2, figsize=(7.5, 4))
axes[0].bar(["Wise\ncross-border", "PayPal\nTPV"], [wise_vol, pp_tpv], color=[W, P])
axes[0].set_ylabel("$B / quarter"); axes[0].set_title("Volume scale")
axes[1].bar(["Wise", "PayPal"], [wise_rev / 1000, pp_rev / 1000], color=[W, P])
axes[1].set_ylabel("$B / quarter"); axes[1].set_title("Net revenue")
fig.suptitle("PayPal is ~7x the volume, ~12x the revenue (definitions differ)")
fig.tight_layout(); fig.savefig(ROOT / "charts/scale_vs_monetization.svg"); plt.close(fig)
print("Charts written to charts/")
