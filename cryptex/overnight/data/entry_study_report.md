# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797757800; captured candles: 12536.
Missed fills: 121; censored exits: 52.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 59 | 4 | -2.0549% | -2.5434% | 22 | 0 |
| COST_AWARE | 2.172% | 74 | 5 | -2.0094% | -2.4981% | 28 | 0 |
| BALANCED_TEST | 1.200% | 334 | 13 | -2.1172% | -2.6054% | 130 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1133 | 26 | -2.0443% | -2.5329% | 512 | 0 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 259 | 122688 | 93398 | 94 | 59 | -2.0549% | 70.875% |
| COST_AWARE | 312 | 122600 | 92116 | 119 | 74 | -2.0094% | 77.940% |
| BALANCED_TEST | 1257 | 120650 | 92116 | 554 | 334 | -2.1172% | 99.923% |
| LOW_HURDLE_CONTROL | 4820 | 110360 | 90736 | 2142 | 1133 | -2.0443% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 40 | 16 | -1.937% | -0.440% |
| V4_TAKER_STRICT | 24h | 17 | 7 | -6.632% | -4.488% |
| COST_AWARE | 4h | 51 | 22 | -1.996% | -0.154% |
| COST_AWARE | 24h | 22 | 9 | -5.609% | -3.567% |
| BALANCED_TEST | 4h | 224 | 55 | -1.483% | +0.394% |
| BALANCED_TEST | 24h | 85 | 12 | -2.273% | -0.174% |
| LOW_HURDLE_CONTROL | 4h | 620 | 100 | -2.077% | +0.039% |
| LOW_HURDLE_CONTROL | 24h | 165 | 14 | -3.443% | -1.230% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
