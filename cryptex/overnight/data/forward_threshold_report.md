# Frozen prospective book-momentum thresholds

**NO TRADES, NO CHANGES to the $210 accounts or existing V4 strategy.**
These four rules use a new **15-minute snapshot** signal, not the original 5m V4 feature.
Frozen at 2026-11-01T19:30:00+00:00

| Candidate | Move threshold | Completed hypotheses | Mean base-cost net | Stress-cost net | Promotable |
|---|---:|---:|---:|---:|---|
| STRICT_232BPS | 2.322% | 71 | -2.04613% | -2.53468% | No |
| COST_AWARE_217BPS | 2.172% | 94 | -1.87955% | -2.36894% | No |
| BALANCED_120BPS | 1.2% | 321 | -1.82861% | -2.31825% | No |
| CONTROL_50BPS | 0.5% | 1536 | -1.94027% | -2.42935% | No |

Censored entries: 28
Censored exits: 98
Gaps: 465
Consecutive observed market-pair intervals: 40050 of 40515 observed transitions. These are NOT missing five-minute Kraken candles.

Cash benchmark: zero assumed. Matched buy/hold and statistically robust comparison NOT YET verified.
Fees are published-spot-tier or labeled assumptions; actual fills unverified.
Snapshots cannot establish actual fills or exchange account profitability.
