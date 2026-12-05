# Frozen prospective book-momentum thresholds

**NO TRADES, NO CHANGES to the $210 accounts or existing V4 strategy.**
These four rules use a new **15-minute snapshot** signal, not the original 5m V4 feature.
Frozen at 2026-11-01T19:30:00+00:00

| Candidate | Move threshold | Completed hypotheses | Mean base-cost net | Stress-cost net | Promotable |
|---|---:|---:|---:|---:|---|
| STRICT_232BPS | 2.322% | 67 | -1.96974% | -2.45867% | No |
| COST_AWARE_217BPS | 2.172% | 88 | -1.80488% | -2.29463% | No |
| BALANCED_120BPS | 1.2% | 278 | -1.99145% | -2.48028% | No |
| CONTROL_50BPS | 0.5% | 1466 | -1.97035% | -2.45929% | No |

Censored entries: 27
Censored exits: 65
Gaps: 450
Consecutive observed market-pair intervals: 39420 of 39870 observed transitions. These are NOT missing five-minute Kraken candles.

Cash benchmark: zero assumed. Matched buy/hold and statistically robust comparison NOT YET verified.
Fees are published-spot-tier or labeled assumptions; actual fills unverified.
Snapshots cannot establish actual fills or exchange account profitability.
