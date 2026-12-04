# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796415300; captured candles: 8378.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 52 | 3 | -1.9548% | -2.4438% | 21 | 0 |
| COST_AWARE | 2.172% | 64 | 3 | -2.0505% | -2.5391% | 24 | 0 |
| BALANCED_TEST | 1.200% | 293 | 7 | -2.1782% | -2.6661% | 111 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1191 | 16 | -2.1004% | -2.5887% | 511 | 0 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 174 | 82323 | 62833 | 56 | 51 | -1.9417% | 64.311% |
| COST_AWARE | 207 | 82274 | 61966 | 71 | 63 | -2.0414% | 73.569% |
| BALANCED_TEST | 769 | 81122 | 61966 | 331 | 276 | -2.1542% | 99.845% |
| LOW_HURDLE_CONTROL | 2938 | 74776 | 61022 | 1336 | 1136 | -2.0860% | 100.000% |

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
| BALANCED_TEST | 4h | 179 | 46 | -1.597% | +0.431% |
| BALANCED_TEST | 24h | 62 | 10 | -1.650% | +0.489% |
| LOW_HURDLE_CONTROL | 4h | 567 | 94 | -2.265% | -0.069% |
| LOW_HURDLE_CONTROL | 24h | 150 | 13 | -2.557% | -0.295% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
