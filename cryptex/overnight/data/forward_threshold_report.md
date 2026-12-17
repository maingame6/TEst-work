# Frozen prospective book-momentum thresholds

**NO TRADES, NO CHANGES to the $210 accounts or existing V4 strategy.**
These four rules use a new **15-minute snapshot** signal, not the original 5m V4 feature.
Frozen at 2026-11-01T19:30:00+00:00

| Candidate | Move threshold | Completed hypotheses | Mean base-cost net | Stress-cost net | Promotable |
|---|---:|---:|---:|---:|---|
| STRICT_232BPS | 2.322% | 76 | -2.15238% | -2.6404% | No |
| COST_AWARE_217BPS | 2.172% | 99 | -1.96953% | -2.45846% | No |
| BALANCED_120BPS | 1.2% | 381 | -1.87303% | -2.36245% | No |
| CONTROL_50BPS | 0.5% | 2324 | -1.88198% | -2.37136% | No |

Censored entries: 34
Censored exits: 109
Gaps: 510
Consecutive observed market-pair intervals: 54915 of 55425 observed transitions. These are NOT missing five-minute Kraken candles.

Cash benchmark: zero assumed. Matched buy/hold and statistically robust comparison NOT YET verified.
Fees are published-spot-tier or labeled assumptions; actual fills unverified.
Snapshots cannot establish actual fills or exchange account profitability.
