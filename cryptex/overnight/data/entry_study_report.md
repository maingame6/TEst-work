# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1798680600; captured candles: 13823.
Missed fills: 134; censored exits: 56.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 60 | 4 | -2.1178% | -2.6060% | 21 | 1 |
| COST_AWARE | 2.172% | 76 | 5 | -2.0756% | -2.5640% | 27 | 2 |
| BALANCED_TEST | 1.200% | 344 | 16 | -2.0978% | -2.5861% | 131 | 5 |
| LOW_HURDLE_CONTROL | 0.500% | 1120 | 27 | -2.0518% | -2.5404% | 494 | 1 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 264 | 132875 | 101163 | 98 | 60 | -2.1178% | 72.549% |
| COST_AWARE | 320 | 132784 | 99763 | 126 | 76 | -2.0756% | 79.876% |
| BALANCED_TEST | 1341 | 130720 | 99763 | 595 | 344 | -2.0978% | 99.934% |
| LOW_HURDLE_CONTROL | 5145 | 119815 | 98281 | 2294 | 1120 | -2.0518% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 40 | 17 | -2.074% | -0.346% |
| V4_TAKER_STRICT | 24h | 15 | 6 | -6.805% | -4.408% |
| COST_AWARE | 4h | 50 | 22 | -2.110% | -0.100% |
| COST_AWARE | 24h | 19 | 7 | -6.222% | -3.934% |
| BALANCED_TEST | 4h | 213 | 55 | -1.707% | +0.144% |
| BALANCED_TEST | 24h | 72 | 12 | -2.729% | -1.093% |
| LOW_HURDLE_CONTROL | 4h | 591 | 95 | -1.926% | +0.147% |
| LOW_HURDLE_CONTROL | 24h | 149 | 13 | -3.640% | -1.413% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
