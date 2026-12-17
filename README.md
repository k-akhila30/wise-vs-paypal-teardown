# Wise vs. PayPal: Same Problem, Two Prices
### A data teardown of the quarter ended September 30, 2026 — who owns the cross-border customer?
**Akhila Korlapati · December 2026 · Public data only (company results releases / SEC filing)**

## The question
Both companies move money for people and businesses across borders — PayPal inside a giant general-purpose payments network, Wise as a specialist built on low price and speed. In the same quarter, both cut their take rate. Only one of them bought growth with it. Why?

## Headline answer
PayPal is still ~7x Wise's volume and ~12x its revenue, but Wise grew volume **+22%**, revenue **+21%** and active customers **+20%** while cutting its cross-border take rate 3 bps to **0.49%**. PayPal grew TPV **+6%**, revenue **+2%** and active accounts **+0.6%** while its revenue-to-TPV take fell ~8 bps to **1.76%**. Wise's price cut is an investment funded by operating leverage and monetized elsewhere (cards +43%, holdings +28%); PayPal's compression is mix and merchant incentives defending a mature network. That is the difference between buying growth and renting it.

![Growth head-to-head](charts/growth_head_to_head.svg)
![Take-rate compression](charts/take_rate_compression.svg)
![Scale vs monetization](charts/scale_vs_monetization.svg)

## Head-to-head — quarter ended 2026-09-30 (Wise Q2 FY27 vs PayPal Q3 2026)
| Metric | Wise | PayPal | Read |
|---|---:|---:|---|
| Volume | $71.7B cross-border (+22%) | $487.1B TPV (+6%) | Definitions differ — see limitations |
| Net revenue | $739.1M (+21%) | $8,584M (+2%) | 19-pt growth gap |
| Take rate | 0.49% cross-border (-3 bps) | 1.76% revenue/TPV (-8 bps) | Both cutting; different returns |
| Active customers/accounts | 12.5M quarterly (+20%) | 440M (+0.6%) | Wise adding customers; PayPal deepening |
| Engagement | Holdings $43.5B (+28%), 78% instant | 60.8 txns/account TTM (+6%), Venmo TPV +14% | Both monetizing beyond the transfer |
| Profitability | H1 income before tax $334.9M (+9%), ~23% margin | GAAP op. margin 16.3%, non-GAAP 18.8%; TM$ $3.95B (+2%) | Wise margin funds price cuts |
| Revenue/customer (qtr, derived) | ~$59 / quarterly active | ~$20 / active account | Wise customers are fewer, higher-value |
| Volume/customer (qtr, derived) | ~$5,735 cross-border | ~$1,107 TPV | Specialist vs generalist intensity |

H1 FY27 context (Wise, six months): cross-border volume $141.0B (+24%), cross-border revenue $705.0M (+19%) at 0.50% take, card/other revenue $397.2M (+36%), net revenue $1,453.1M (+23%), 16.2M active customers (+21%), business volume $43.6B (+35%, 31% of cross-border).

## What explains the gap
1. **Price as strategy vs price as mix.** Wise explicitly "proactively invest[s] part of our operating leverage" in lower prices — a chosen, communicated cut. PayPal's take decline reflects product/geographic mix, large-merchant incentives and lower FX fees — compression happening *to* it.
2. **The second revenue engine.** Wise card revenue +43% and holdings +28% mean a cheaper transfer still pays. PayPal's equivalents (Venmo +14% TPV, BNPL, debit) grow fast but off a base where branded checkout maturity dominates.
3. **Customer acquisition vs account saturation.** Wise +20% actives with business volume +35%; PayPal +0.6% accounts, growth from transactions per account (+6%). One is winning new cross-border customers; the other is extracting more from existing ones.
4. **Infrastructure cost base.** Wise's direct integrations (ninth added, Malaysia) and 78% instant transfers lower unit cost, funding the take cut. PayPal carries network, credit and incentive costs — transaction margin held at 46.0% of revenue, helped by lower credit losses (0.08% of TPV vs 0.11%).
5. **Trust/regulatory surface.** Both are licensed money movers; PayPal's scale brings capital/liquidity/stress-testing obligations (hence Capital Risk hiring) that Wise is growing into — a cost today, a moat if managed with data.

## Recommendations — Wise (metric each would move)
1. **Price-elasticity measurement by corridor:** publish internally the volume/customer response per bp cut, by personal (0.55%) vs business (0.38%). Metric: incremental volume and 12-month revenue per bp of take given up.
2. **Holdings-to-transfer conversion:** $43.5B holdings is the retention asset; measure share of holdings customers who also send monthly. Metric: cross-border volume per holdings customer.
3. **Business cohort quality:** business volume +35% at lower take — track cohort gross margin after support/compliance cost. Metric: contribution per business active customer.

## Recommendations — PayPal (metric each would move)
1. **Separate chosen price cuts from mix drift:** decompose take-rate change into price, mix, incentives, FX every quarter. Metric: bps explained; stops defending the wrong lever.
2. **Cross-border cohort P&L vs Wise benchmark:** isolate cross-border senders, their take, loss rate and retention vs domestic. Metric: cross-border active growth and revenue per cross-border account.
3. **Capital/liquidity early-warning analytics:** link TPV mix shifts (Venmo, BNPL, debit) to capital and liquidity stress scenarios before quarter-end. Metric: forecast error on capital/liquidity exposures; loss-rate surprise. (Directly relevant to Capital Risk, Stress Testing.)

## Limitations — read before quoting
- **Non-comparable volume definitions:** Wise volume is cross-border only; PayPal TPV is all payment volume (domestic, Braintree/PSP, Venmo). Scale ratios are directional, not market share.
- **Take rates are not the same product:** Wise 0.49% is cross-border fees on cross-border volume; PayPal 1.76% is total net revenue (incl. interest, other services) over TPV.
- **Customer definitions differ:** Wise quarterly/H1 active customers vs PayPal active accounts (TTM activity); per-customer derived figures are intensity indicators only.
- Periods align to quarter ended 2026-09-30; Wise H1 figures are six months and labeled as such. No cross-border split is disclosed by PayPal in the release, so cross-border share cannot be computed from public data.

## Sources (primary, dated)
- Wise Group plc Q2 FY27 results, quarter ended 2026-09-30, published 2026-10-15 (GlobeNewswire).
- Wise Group plc H1 FY27 results, six months ended 2026-09-30, published 2026-11-12: https://www.globenewswire.com/news-release/2026/11/12/3402135/0/en/wise-group-plc-h1-results-for-fiscal-year-2027.html
- PayPal Q3 2026 earnings release (8-K Ex. 99.1), quarter ended 2026-09-30, published 2026-10-27: https://s205.q4cdn.com/875401827/files/content_files/PYPL-3Q-26-Earnings-Release.pdf
- Derived metrics reproduced by `analysis.py` from `data/kpi_comparison.csv` (every input sourced there).
