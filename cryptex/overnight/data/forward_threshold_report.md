# Frozen prospective book-momentum thresholds

**NO TRADES, NO CHANGES to the $210 accounts or existing V4 strategy.**
These four rules use a new **15-minute snapshot** signal, not the original 5m V4 feature.
Frozen at 2026-11-01T19:30:00+00:00

| Candidate | Move threshold | Completed hypotheses | Mean base-cost net | Stress-cost net | Promotable |
|---|---:|---:|---:|---:|---|
| STRICT_232BPS | 2.322% | 76 | -2.15238% | -2.6404% | No |
| COST_AWARE_217BPS | 2.172% | 99 | -1.96953% | -2.45846% | No |
| BALANCED_120BPS | 1.2% | 345 | -1.88257% | -2.37194% | No |
| CONTROL_50BPS | 0.5% | 1675 | -1.91019% | -2.39942% | No |

Censored entries: 28
Censored exits: 100
Gaps: 465
Consecutive observed market-pair intervals: 41355 of 41820 observed transitions. These are NOT missing five-minute Kraken candles.

Cash benchmark: zero assumed. Matched buy/hold and statistically robust comparison NOT YET verified.
Fees are published-spot-tier or labeled assumptions; actual fills unverified.
Snapshots cannot establish actual fills or exchange account profitability.
