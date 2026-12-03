# Frozen prospective book-momentum thresholds

**NO TRADES, NO CHANGES to the $210 accounts or existing V4 strategy.**
These four rules use a new **15-minute snapshot** signal, not the original 5m V4 feature.
Frozen at 2026-11-01T19:30:00+00:00

| Candidate | Move threshold | Completed hypotheses | Mean base-cost net | Stress-cost net | Promotable |
|---|---:|---:|---:|---:|---|
| STRICT_232BPS | 2.322% | 29 | -2.94744% | -3.4315% | No |
| COST_AWARE_217BPS | 2.172% | 44 | -2.53942% | -3.02551% | No |
| BALANCED_120BPS | 1.2% | 170 | -2.26618% | -2.75364% | No |
| CONTROL_50BPS | 0.5% | 1238 | -1.95648% | -2.44548% | No |

Censored entries: 25
Censored exits: 52
Gaps: 450
Consecutive observed market-pair intervals: 37020 of 37470 observed transitions. These are NOT missing five-minute Kraken candles.

Cash benchmark: zero assumed. Matched buy/hold and statistically robust comparison NOT YET verified.
Fees are published-spot-tier or labeled assumptions; actual fills unverified.
Snapshots cannot establish actual fills or exchange account profitability.
