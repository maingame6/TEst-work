# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1798679700; captured candles: 13820.
Missed fills: 134; censored exits: 56.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 60 | 4 | -2.1178% | -2.6060% | 21 | 1 |
| COST_AWARE | 2.172% | 76 | 5 | -2.0756% | -2.5640% | 27 | 2 |
| BALANCED_TEST | 1.200% | 345 | 16 | -2.1020% | -2.5903% | 131 | 5 |
| LOW_HURDLE_CONTROL | 0.500% | 1119 | 27 | -2.0504% | -2.5390% | 494 | 5 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 264 | 132821 | 101120 | 98 | 60 | -2.1178% | 72.549% |
| COST_AWARE | 320 | 132730 | 99720 | 126 | 76 | -2.0756% | 79.876% |
| BALANCED_TEST | 1341 | 130667 | 99720 | 595 | 345 | -2.1020% | 99.936% |
| LOW_HURDLE_CONTROL | 5143 | 119767 | 98239 | 2294 | 1119 | -2.0504% | 100.000% |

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
| BALANCED_TEST | 4h | 214 | 55 | -1.703% | +0.171% |
| BALANCED_TEST | 24h | 73 | 12 | -2.678% | -0.904% |
| LOW_HURDLE_CONTROL | 4h | 592 | 95 | -1.967% | +0.107% |
| LOW_HURDLE_CONTROL | 24h | 147 | 13 | -3.640% | -1.413% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
