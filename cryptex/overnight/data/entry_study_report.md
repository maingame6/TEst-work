# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797485400; captured candles: 11658.
Missed fills: 121; censored exits: 51.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 60 | 6 | -1.8886% | -2.3779% | 22 | 0 |
| COST_AWARE | 2.172% | 74 | 7 | -1.8801% | -2.3695% | 26 | 0 |
| BALANCED_TEST | 1.200% | 333 | 14 | -2.0606% | -2.5491% | 140 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1133 | 28 | -2.0442% | -2.5328% | 513 | 2 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 248 | 114572 | 87281 | 88 | 60 | -1.8886% | 68.441% |
| COST_AWARE | 299 | 114486 | 86081 | 111 | 74 | -1.8801% | 75.697% |
| BALANCED_TEST | 1184 | 112622 | 86081 | 523 | 333 | -2.0606% | 99.905% |
| LOW_HURDLE_CONTROL | 4498 | 102937 | 84782 | 1989 | 1133 | -2.0442% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 41 | 16 | -2.126% | -0.600% |
| V4_TAKER_STRICT | 24h | 20 | 7 | -6.698% | -4.546% |
| COST_AWARE | 4h | 50 | 22 | -2.177% | -0.325% |
| COST_AWARE | 24h | 25 | 10 | -5.527% | -3.426% |
| BALANCED_TEST | 4h | 223 | 56 | -1.458% | +0.440% |
| BALANCED_TEST | 24h | 85 | 13 | -2.940% | -0.591% |
| LOW_HURDLE_CONTROL | 4h | 629 | 102 | -2.153% | -0.054% |
| LOW_HURDLE_CONTROL | 24h | 166 | 15 | -3.132% | -0.840% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
