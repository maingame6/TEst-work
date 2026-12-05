# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796438700; captured candles: 8456.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 59 | 4 | -1.9718% | -2.4607% | 22 | 0 |
| COST_AWARE | 2.172% | 72 | 4 | -2.0426% | -2.5311% | 25 | 0 |
| BALANCED_TEST | 1.200% | 293 | 9 | -2.1479% | -2.6360% | 110 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1176 | 20 | -2.0894% | -2.5777% | 502 | 0 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 188 | 83727 | 63937 | 64 | 59 | -1.9718% | 69.349% |
| COST_AWARE | 225 | 83665 | 63055 | 80 | 72 | -2.0426% | 77.555% |
| BALANCED_TEST | 801 | 82419 | 63055 | 347 | 292 | -2.1451% | 99.831% |
| LOW_HURDLE_CONTROL | 3015 | 75889 | 62097 | 1369 | 1167 | -2.0855% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 33 | 14 | -2.131% | +0.050% |
| V4_TAKER_STRICT | 24h | 15 | 5 | -3.550% | -1.360% |
| COST_AWARE | 4h | 38 | 16 | -1.809% | +0.375% |
| COST_AWARE | 24h | 17 | 6 | -3.180% | -1.065% |
| BALANCED_TEST | 4h | 177 | 47 | -1.627% | +0.438% |
| BALANCED_TEST | 24h | 59 | 10 | -1.650% | +0.489% |
| LOW_HURDLE_CONTROL | 4h | 563 | 96 | -2.426% | -0.230% |
| LOW_HURDLE_CONTROL | 24h | 144 | 14 | -4.113% | -1.746% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
