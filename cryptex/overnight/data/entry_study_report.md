# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797224400; captured candles: 10852.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 66 | 6 | -1.9397% | -2.4288% | 24 | 0 |
| COST_AWARE | 2.172% | 78 | 7 | -1.8841% | -2.3735% | 29 | 0 |
| BALANCED_TEST | 1.200% | 327 | 15 | -2.0228% | -2.5115% | 140 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1129 | 34 | -2.0203% | -2.5089% | 504 | 0 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 246 | 107198 | 81734 | 87 | 66 | -1.9397% | 72.809% |
| COST_AWARE | 295 | 107115 | 80613 | 108 | 78 | -1.8841% | 77.548% |
| BALANCED_TEST | 1134 | 105317 | 80613 | 492 | 327 | -2.0228% | 99.878% |
| LOW_HURDLE_CONTROL | 4246 | 96137 | 79392 | 1864 | 1129 | -2.0203% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 47 | 17 | -2.153% | -0.496% |
| V4_TAKER_STRICT | 24h | 24 | 7 | -5.805% | -3.609% |
| COST_AWARE | 4h | 55 | 21 | -1.995% | -0.191% |
| COST_AWARE | 24h | 29 | 9 | -5.255% | -3.126% |
| BALANCED_TEST | 4h | 218 | 51 | -1.514% | +0.340% |
| BALANCED_TEST | 24h | 85 | 12 | -2.898% | -0.648% |
| LOW_HURDLE_CONTROL | 4h | 630 | 100 | -2.231% | -0.108% |
| LOW_HURDLE_CONTROL | 24h | 177 | 15 | -3.493% | -1.090% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
