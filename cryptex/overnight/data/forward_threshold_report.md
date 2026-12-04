# Frozen prospective book-momentum thresholds

**NO TRADES, NO CHANGES to the $210 accounts or existing V4 strategy.**
These four rules use a new **15-minute snapshot** signal, not the original 5m V4 feature.
Frozen at 2026-11-01T19:30:00+00:00

| Candidate | Move threshold | Completed hypotheses | Mean base-cost net | Stress-cost net | Promotable |
|---|---:|---:|---:|---:|---|
| STRICT_232BPS | 2.322% | 44 | -2.02833% | -2.51697% | No |
| COST_AWARE_217BPS | 2.172% | 63 | -1.80608% | -2.29583% | No |
| BALANCED_120BPS | 1.2% | 216 | -1.99368% | -2.48249% | No |
| CONTROL_50BPS | 0.5% | 1291 | -1.88873% | -2.37807% | No |

Censored entries: 25
Censored exits: 54
Gaps: 450
Consecutive observed market-pair intervals: 37635 of 38085 observed transitions. These are NOT missing five-minute Kraken candles.

Cash benchmark: zero assumed. Matched buy/hold and statistically robust comparison NOT YET verified.
Fees are published-spot-tier or labeled assumptions; actual fills unverified.
Snapshots cannot establish actual fills or exchange account profitability.
