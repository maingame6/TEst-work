# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797554400; captured candles: 11888.
Missed fills: 121; censored exits: 51.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 58 | 5 | -2.0410% | -2.5295% | 20 | 0 |
| COST_AWARE | 2.172% | 74 | 7 | -1.9143% | -2.4035% | 26 | 0 |
| BALANCED_TEST | 1.200% | 330 | 14 | -2.0764% | -2.5648% | 134 | 2 |
| LOW_HURDLE_CONTROL | 0.500% | 1138 | 28 | -2.0515% | -2.5400% | 508 | 0 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 254 | 116992 | 89092 | 90 | 58 | -2.0410% | 70.026% |
| COST_AWARE | 305 | 116906 | 87872 | 113 | 74 | -1.9143% | 76.321% |
| BALANCED_TEST | 1225 | 114999 | 87872 | 539 | 330 | -2.0764% | 99.904% |
| LOW_HURDLE_CONTROL | 4626 | 105081 | 86540 | 2048 | 1138 | -2.0515% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 39 | 16 | -2.262% | -0.645% |
| V4_TAKER_STRICT | 24h | 16 | 7 | -7.079% | -5.054% |
| COST_AWARE | 4h | 51 | 22 | -2.232% | -0.303% |
| COST_AWARE | 24h | 23 | 9 | -6.246% | -4.250% |
| BALANCED_TEST | 4h | 221 | 55 | -1.511% | +0.382% |
| BALANCED_TEST | 24h | 86 | 13 | -3.060% | -0.806% |
| LOW_HURDLE_CONTROL | 4h | 629 | 100 | -2.188% | -0.061% |
| LOW_HURDLE_CONTROL | 24h | 164 | 15 | -3.106% | -0.994% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
