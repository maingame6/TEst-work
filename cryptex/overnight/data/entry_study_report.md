# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797011400; captured candles: 10289.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 66 | 6 | -1.9397% | -2.4288% | 24 | 0 |
| COST_AWARE | 2.172% | 77 | 7 | -1.8765% | -2.3659% | 29 | 1 |
| BALANCED_TEST | 1.200% | 328 | 15 | -2.0322% | -2.5208% | 138 | 1 |
| LOW_HURDLE_CONTROL | 0.500% | 1129 | 34 | -2.0181% | -2.5068% | 511 | 4 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 246 | 103428 | 78812 | 87 | 66 | -1.9397% | 72.809% |
| COST_AWARE | 295 | 103345 | 77740 | 108 | 77 | -1.8765% | 76.979% |
| BALANCED_TEST | 1127 | 101560 | 77740 | 486 | 328 | -2.0322% | 99.884% |
| LOW_HURDLE_CONTROL | 4165 | 92549 | 76552 | 1814 | 1129 | -2.0181% | 100.000% |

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
| BALANCED_TEST | 4h | 221 | 52 | -1.591% | +0.321% |
| BALANCED_TEST | 24h | 93 | 14 | -3.214% | -0.867% |
| LOW_HURDLE_CONTROL | 4h | 625 | 96 | -2.244% | -0.103% |
| LOW_HURDLE_CONTROL | 24h | 185 | 15 | -4.023% | -1.651% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
