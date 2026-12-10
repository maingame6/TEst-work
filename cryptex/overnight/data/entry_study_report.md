# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796868900; captured candles: 9814.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 67 | 6 | -1.9372% | -2.4263% | 25 | 0 |
| COST_AWARE | 2.172% | 80 | 7 | -1.8545% | -2.3440% | 32 | 0 |
| BALANCED_TEST | 1.200% | 331 | 14 | -2.0307% | -2.5194% | 142 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1122 | 32 | -2.0032% | -2.4920% | 530 | 3 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 243 | 99361 | 75733 | 84 | 67 | -1.9372% | 73.291% |
| COST_AWARE | 290 | 99282 | 74699 | 104 | 80 | -1.8545% | 77.856% |
| BALANCED_TEST | 1105 | 97527 | 74699 | 472 | 331 | -2.0307% | 99.891% |
| LOW_HURDLE_CONTROL | 4039 | 88882 | 73553 | 1735 | 1122 | -2.0032% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 46 | 16 | -2.027% | -0.369% |
| V4_TAKER_STRICT | 24h | 25 | 8 | -5.384% | -3.161% |
| COST_AWARE | 4h | 53 | 20 | -1.886% | -0.106% |
| COST_AWARE | 24h | 29 | 9 | -4.934% | -2.764% |
| BALANCED_TEST | 4h | 222 | 50 | -1.437% | +0.440% |
| BALANCED_TEST | 24h | 92 | 12 | -2.669% | -0.377% |
| LOW_HURDLE_CONTROL | 4h | 607 | 92 | -2.217% | -0.081% |
| LOW_HURDLE_CONTROL | 24h | 177 | 14 | -3.162% | -0.872% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
