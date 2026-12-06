# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796593200; captured candles: 8959.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 71 | 6 | -1.9308% | -2.4199% | 27 | 0 |
| COST_AWARE | 2.172% | 85 | 7 | -1.9037% | -2.3930% | 31 | 0 |
| BALANCED_TEST | 1.200% | 312 | 12 | -2.0486% | -2.5371% | 129 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1132 | 29 | -2.0337% | -2.5223% | 503 | 1 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 238 | 90488 | 68986 | 80 | 71 | -1.9308% | 75.190% |
| COST_AWARE | 284 | 90412 | 68033 | 99 | 85 | -1.9037% | 80.683% |
| BALANCED_TEST | 986 | 88835 | 68033 | 417 | 312 | -2.0486% | 99.847% |
| LOW_HURDLE_CONTROL | 3575 | 81137 | 66986 | 1552 | 1132 | -2.0337% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 46 | 15 | -1.822% | -0.136% |
| V4_TAKER_STRICT | 24h | 18 | 7 | -4.848% | -2.591% |
| COST_AWARE | 4h | 52 | 18 | -1.615% | +0.107% |
| COST_AWARE | 24h | 21 | 8 | -4.408% | -2.216% |
| BALANCED_TEST | 4h | 194 | 44 | -1.459% | +0.442% |
| BALANCED_TEST | 24h | 74 | 11 | -2.356% | -0.058% |
| LOW_HURDLE_CONTROL | 4h | 545 | 84 | -2.319% | -0.134% |
| LOW_HURDLE_CONTROL | 24h | 156 | 13 | -3.204% | -0.922% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
