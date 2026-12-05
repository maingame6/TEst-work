# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796444400; captured candles: 8475.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 59 | 4 | -1.9718% | -2.4607% | 22 | 0 |
| COST_AWARE | 2.172% | 72 | 4 | -2.0426% | -2.5311% | 25 | 0 |
| BALANCED_TEST | 1.200% | 296 | 9 | -2.1279% | -2.6160% | 115 | 3 |
| LOW_HURDLE_CONTROL | 0.500% | 1173 | 20 | -2.0821% | -2.5705% | 504 | 5 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 188 | 84019 | 64160 | 64 | 59 | -1.9718% | 69.349% |
| COST_AWARE | 225 | 83956 | 63275 | 80 | 72 | -2.0426% | 77.555% |
| BALANCED_TEST | 814 | 82678 | 63275 | 355 | 296 | -2.1279% | 99.832% |
| LOW_HURDLE_CONTROL | 3048 | 76073 | 62313 | 1381 | 1173 | -2.0821% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 36 | 15 | -1.630% | +0.026% |
| V4_TAKER_STRICT | 24h | 15 | 5 | -3.550% | -1.360% |
| COST_AWARE | 4h | 42 | 17 | -1.386% | +0.335% |
| COST_AWARE | 24h | 17 | 6 | -3.180% | -1.065% |
| BALANCED_TEST | 4h | 180 | 47 | -1.497% | +0.384% |
| BALANCED_TEST | 24h | 59 | 10 | -1.650% | +0.489% |
| LOW_HURDLE_CONTROL | 4h | 563 | 95 | -2.459% | -0.252% |
| LOW_HURDLE_CONTROL | 24h | 147 | 14 | -4.113% | -1.746% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
