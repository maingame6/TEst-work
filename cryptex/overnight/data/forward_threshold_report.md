# Frozen prospective book-momentum thresholds

**NO TRADES, NO CHANGES to the $210 accounts or existing V4 strategy.**
These four rules use a new **15-minute snapshot** signal, not the original 5m V4 feature.
Frozen at 2026-11-01T19:30:00+00:00

| Candidate | Move threshold | Completed hypotheses | Mean base-cost net | Stress-cost net | Promotable |
|---|---:|---:|---:|---:|---|
| STRICT_232BPS | 2.322% | 77 | -2.16004% | -2.64803% | No |
| COST_AWARE_217BPS | 2.172% | 100 | -1.97726% | -2.46616% | No |
| BALANCED_120BPS | 1.2% | 389 | -1.88963% | -2.37897% | No |
| CONTROL_50BPS | 0.5% | 2394 | -1.88081% | -2.37019% | No |

Censored entries: 34
Censored exits: 113
Gaps: 523
Consecutive observed market-pair intervals: 56552 of 57075 observed transitions. These are NOT missing five-minute Kraken candles.

Cash benchmark: zero assumed. Matched buy/hold and statistically robust comparison NOT YET verified.
Fees are published-spot-tier or labeled assumptions; actual fills unverified.
Snapshots cannot establish actual fills or exchange account profitability.
