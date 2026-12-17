# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797540300; captured candles: 11841.
Missed fills: 121; censored exits: 51.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 61 | 6 | -1.9344% | -2.4235% | 22 | 0 |
| COST_AWARE | 2.172% | 74 | 7 | -1.9143% | -2.4035% | 26 | 0 |
| BALANCED_TEST | 1.200% | 329 | 14 | -2.0761% | -2.5645% | 134 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1136 | 28 | -2.0527% | -2.5412% | 507 | 2 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 254 | 116445 | 88682 | 90 | 61 | -1.9344% | 69.914% |
| COST_AWARE | 305 | 116359 | 87469 | 113 | 74 | -1.9143% | 76.321% |
| BALANCED_TEST | 1221 | 114459 | 87469 | 536 | 329 | -2.0761% | 99.902% |
| LOW_HURDLE_CONTROL | 4607 | 104594 | 86143 | 2041 | 1136 | -2.0527% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 42 | 16 | -2.262% | -0.645% |
| V4_TAKER_STRICT | 24h | 19 | 7 | -7.079% | -5.054% |
| COST_AWARE | 4h | 51 | 22 | -2.232% | -0.303% |
| COST_AWARE | 24h | 23 | 9 | -6.246% | -4.250% |
| BALANCED_TEST | 4h | 220 | 55 | -1.511% | +0.382% |
| BALANCED_TEST | 24h | 84 | 13 | -3.060% | -0.806% |
| LOW_HURDLE_CONTROL | 4h | 628 | 100 | -2.174% | -0.045% |
| LOW_HURDLE_CONTROL | 24h | 163 | 15 | -2.760% | -0.496% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
