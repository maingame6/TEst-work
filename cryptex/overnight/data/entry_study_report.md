# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797020400; captured candles: 10319.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 66 | 6 | -1.9397% | -2.4288% | 24 | 0 |
| COST_AWARE | 2.172% | 78 | 7 | -1.8841% | -2.3735% | 29 | 0 |
| BALANCED_TEST | 1.200% | 329 | 15 | -2.0285% | -2.5171% | 139 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1127 | 34 | -2.0175% | -2.5062% | 508 | 0 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 246 | 103683 | 79015 | 87 | 66 | -1.9397% | 72.809% |
| COST_AWARE | 295 | 103600 | 77939 | 108 | 78 | -1.8841% | 77.548% |
| BALANCED_TEST | 1128 | 101814 | 77939 | 487 | 329 | -2.0285% | 99.885% |
| LOW_HURDLE_CONTROL | 4167 | 92796 | 76749 | 1815 | 1127 | -2.0175% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 46 | 16 | -2.224% | -0.580% |
| V4_TAKER_STRICT | 24h | 24 | 7 | -5.805% | -3.609% |
| COST_AWARE | 4h | 53 | 20 | -2.043% | -0.243% |
| COST_AWARE | 24h | 29 | 9 | -5.255% | -3.126% |
| BALANCED_TEST | 4h | 221 | 52 | -1.525% | +0.378% |
| BALANCED_TEST | 24h | 92 | 13 | -3.111% | -0.785% |
| LOW_HURDLE_CONTROL | 4h | 628 | 95 | -2.236% | -0.109% |
| LOW_HURDLE_CONTROL | 24h | 183 | 15 | -3.488% | -1.206% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
