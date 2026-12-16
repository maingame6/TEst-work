# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797384600; captured candles: 11322.
Missed fills: 121; censored exits: 51.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 66 | 6 | -1.9397% | -2.4288% | 24 | 0 |
| COST_AWARE | 2.172% | 79 | 7 | -1.8869% | -2.3762% | 29 | 0 |
| BALANCED_TEST | 1.200% | 333 | 15 | -2.0338% | -2.5225% | 140 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1122 | 34 | -2.0212% | -2.5098% | 501 | 2 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 246 | 111392 | 84902 | 87 | 66 | -1.9397% | 72.809% |
| COST_AWARE | 296 | 111307 | 83744 | 109 | 79 | -1.8869% | 78.020% |
| BALANCED_TEST | 1158 | 109477 | 83744 | 504 | 333 | -2.0338% | 99.896% |
| LOW_HURDLE_CONTROL | 4365 | 100062 | 82485 | 1924 | 1122 | -2.0212% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 47 | 17 | -2.153% | -0.496% |
| V4_TAKER_STRICT | 24h | 24 | 7 | -5.805% | -3.609% |
| COST_AWARE | 4h | 56 | 22 | -2.099% | -0.282% |
| COST_AWARE | 24h | 29 | 9 | -5.255% | -3.126% |
| BALANCED_TEST | 4h | 223 | 53 | -1.423% | +0.451% |
| BALANCED_TEST | 24h | 84 | 13 | -2.893% | -0.664% |
| LOW_HURDLE_CONTROL | 4h | 622 | 100 | -2.172% | -0.066% |
| LOW_HURDLE_CONTROL | 24h | 164 | 15 | -3.109% | -0.721% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
