# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797382500; captured candles: 11315.
Missed fills: 121; censored exits: 51.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 66 | 6 | -1.9397% | -2.4288% | 24 | 0 |
| COST_AWARE | 2.172% | 79 | 7 | -1.8869% | -2.3762% | 29 | 0 |
| BALANCED_TEST | 1.200% | 334 | 15 | -2.0352% | -2.5238% | 140 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1121 | 34 | -2.0167% | -2.5054% | 503 | 3 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 246 | 111341 | 84864 | 87 | 66 | -1.9397% | 72.809% |
| COST_AWARE | 296 | 111256 | 83707 | 109 | 79 | -1.8869% | 78.020% |
| BALANCED_TEST | 1158 | 109426 | 83707 | 504 | 334 | -2.0352% | 99.899% |
| LOW_HURDLE_CONTROL | 4363 | 100015 | 82449 | 1922 | 1121 | -2.0167% | 100.000% |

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
| BALANCED_TEST | 4h | 224 | 53 | -1.423% | +0.451% |
| BALANCED_TEST | 24h | 85 | 13 | -2.893% | -0.664% |
| LOW_HURDLE_CONTROL | 4h | 623 | 100 | -2.169% | -0.079% |
| LOW_HURDLE_CONTROL | 24h | 164 | 15 | -3.109% | -0.721% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
