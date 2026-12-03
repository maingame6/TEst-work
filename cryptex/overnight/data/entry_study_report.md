# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796293500; captured candles: 7974.
Missed fills: 120; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 34 | 2 | -1.8299% | -2.3195% | 15 | 0 |
| COST_AWARE | 2.172% | 42 | 2 | -1.9764% | -2.4653% | 16 | 1 |
| BALANCED_TEST | 1.200% | 227 | 6 | -2.1394% | -2.6275% | 89 | 2 |
| LOW_HURDLE_CONTROL | 0.500% | 1105 | 13 | -2.0987% | -2.5870% | 478 | 5 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 130 | 76385 | 58313 | 38 | 33 | -1.8057% | 46.766% |
| COST_AWARE | 153 | 76351 | 57521 | 50 | 41 | -1.9605% | 56.901% |
| BALANCED_TEST | 563 | 75533 | 57521 | 262 | 205 | -2.1020% | 99.270% |
| LOW_HURDLE_CONTROL | 2516 | 69913 | 56653 | 1220 | 1016 | -2.0838% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 22 | 11 | -2.449% | -0.334% |
| V4_TAKER_STRICT | 24h | 15 | 5 | -3.550% | -1.360% |
| COST_AWARE | 4h | 25 | 12 | -2.118% | -0.252% |
| COST_AWARE | 24h | 17 | 6 | -3.180% | -1.065% |
| BALANCED_TEST | 4h | 144 | 42 | -1.692% | +0.239% |
| BALANCED_TEST | 24h | 62 | 10 | -1.650% | +0.489% |
| LOW_HURDLE_CONTROL | 4h | 515 | 88 | -2.239% | -0.063% |
| LOW_HURDLE_CONTROL | 24h | 150 | 13 | -2.557% | -0.295% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
