# Frozen prospective book-momentum thresholds

**NO TRADES, NO CHANGES to the $210 accounts or existing V4 strategy.**
These four rules use a new **15-minute snapshot** signal, not the original 5m V4 feature.
Frozen at 2026-11-01T19:30:00+00:00

| Candidate | Move threshold | Completed hypotheses | Mean base-cost net | Stress-cost net | Promotable |
|---|---:|---:|---:|---:|---|
| STRICT_232BPS | 2.322% | 39 | -2.06174% | -2.55022% | No |
| COST_AWARE_217BPS | 2.172% | 58 | -1.80939% | -2.29912% | No |
| BALANCED_120BPS | 1.2% | 201 | -2.01918% | -2.50786% | No |
| CONTROL_50BPS | 0.5% | 1273 | -1.90587% | -2.39512% | No |

Censored entries: 25
Censored exits: 53
Gaps: 450
Consecutive observed market-pair intervals: 37425 of 37875 observed transitions. These are NOT missing five-minute Kraken candles.

Cash benchmark: zero assumed. Matched buy/hold and statistically robust comparison NOT YET verified.
Fees are published-spot-tier or labeled assumptions; actual fills unverified.
Snapshots cannot establish actual fills or exchange account profitability.
