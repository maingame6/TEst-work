# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1798648800; captured candles: 13717.
Missed fills: 134; censored exits: 56.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 60 | 4 | -2.0714% | -2.5598% | 22 | 0 |
| COST_AWARE | 2.172% | 74 | 5 | -2.0200% | -2.5087% | 28 | 0 |
| BALANCED_TEST | 1.200% | 342 | 15 | -2.1000% | -2.5882% | 134 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1124 | 27 | -2.0509% | -2.5394% | 490 | 0 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 261 | 131636 | 100259 | 95 | 60 | -2.0714% | 71.761% |
| COST_AWARE | 314 | 131548 | 98871 | 120 | 74 | -2.0200% | 78.117% |
| BALANCED_TEST | 1299 | 129542 | 98871 | 578 | 342 | -2.1000% | 99.931% |
| LOW_HURDLE_CONTROL | 5018 | 118818 | 97401 | 2263 | 1124 | -2.0509% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 40 | 16 | -1.937% | -0.440% |
| V4_TAKER_STRICT | 24h | 17 | 7 | -6.632% | -4.488% |
| COST_AWARE | 4h | 50 | 21 | -1.966% | -0.144% |
| COST_AWARE | 24h | 21 | 8 | -6.078% | -4.063% |
| BALANCED_TEST | 4h | 218 | 56 | -1.587% | +0.217% |
| BALANCED_TEST | 24h | 76 | 11 | -3.805% | -2.064% |
| LOW_HURDLE_CONTROL | 4h | 599 | 96 | -1.984% | +0.064% |
| LOW_HURDLE_CONTROL | 24h | 144 | 13 | -3.599% | -1.495% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
