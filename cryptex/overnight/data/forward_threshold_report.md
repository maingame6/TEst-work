# Frozen prospective book-momentum thresholds

**NO TRADES, NO CHANGES to the $210 accounts or existing V4 strategy.**
These four rules use a new **15-minute snapshot** signal, not the original 5m V4 feature.
Frozen at 2026-11-01T19:30:00+00:00

| Candidate | Move threshold | Completed hypotheses | Mean base-cost net | Stress-cost net | Promotable |
|---|---:|---:|---:|---:|---|
| STRICT_232BPS | 2.322% | 58 | -2.24131% | -2.72889% | No |
| COST_AWARE_217BPS | 2.172% | 77 | -2.00691% | -2.49566% | No |
| BALANCED_120BPS | 1.2% | 256 | -2.08738% | -2.57573% | No |
| CONTROL_50BPS | 0.5% | 1420 | -1.98962% | -2.47846% | No |

Censored entries: 26
Censored exits: 65
Gaps: 450
Consecutive observed market-pair intervals: 39120 of 39570 observed transitions. These are NOT missing five-minute Kraken candles.

Cash benchmark: zero assumed. Matched buy/hold and statistically robust comparison NOT YET verified.
Fees are published-spot-tier or labeled assumptions; actual fills unverified.
Snapshots cannot establish actual fills or exchange account profitability.
