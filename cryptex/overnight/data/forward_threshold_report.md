# Frozen prospective book-momentum thresholds

**NO TRADES, NO CHANGES to the $210 accounts or existing V4 strategy.**
These four rules use a new **15-minute snapshot** signal, not the original 5m V4 feature.
Frozen at 2026-11-01T19:30:00+00:00

| Candidate | Move threshold | Completed hypotheses | Mean base-cost net | Stress-cost net | Promotable |
|---|---:|---:|---:|---:|---|
| STRICT_232BPS | 2.322% | 29 | -2.94744% | -3.4315% | No |
| COST_AWARE_217BPS | 2.172% | 41 | -2.5661% | -3.05206% | No |
| BALANCED_120BPS | 1.2% | 161 | -2.39167% | -2.8785% | No |
| CONTROL_50BPS | 0.5% | 1224 | -1.96453% | -2.4535% | No |

Censored entries: 25
Censored exits: 52
Gaps: 450
Consecutive observed market-pair intervals: 36960 of 37410 observed transitions. These are NOT missing five-minute Kraken candles.

Cash benchmark: zero assumed. Matched buy/hold and statistically robust comparison NOT YET verified.
Fees are published-spot-tier or labeled assumptions; actual fills unverified.
Snapshots cannot establish actual fills or exchange account profitability.
