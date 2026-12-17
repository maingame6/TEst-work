# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797529200; captured candles: 11804.
Missed fills: 121; censored exits: 51.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 61 | 6 | -1.9344% | -2.4235% | 22 | 0 |
| COST_AWARE | 2.172% | 75 | 7 | -1.9183% | -2.4074% | 26 | 0 |
| BALANCED_TEST | 1.200% | 334 | 14 | -2.0753% | -2.5637% | 138 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1130 | 28 | -2.0515% | -2.5400% | 505 | 2 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 254 | 116032 | 88366 | 90 | 61 | -1.9344% | 69.914% |
| COST_AWARE | 305 | 115946 | 87157 | 113 | 75 | -1.9183% | 76.845% |
| BALANCED_TEST | 1221 | 114046 | 87157 | 536 | 334 | -2.0753% | 99.912% |
| LOW_HURDLE_CONTROL | 4599 | 104198 | 85843 | 2034 | 1130 | -2.0515% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 41 | 16 | -2.262% | -0.645% |
| V4_TAKER_STRICT | 24h | 19 | 7 | -7.079% | -5.054% |
| COST_AWARE | 4h | 51 | 23 | -2.247% | -0.306% |
| COST_AWARE | 24h | 24 | 9 | -5.950% | -3.854% |
| BALANCED_TEST | 4h | 220 | 55 | -1.525% | +0.343% |
| BALANCED_TEST | 24h | 81 | 12 | -3.042% | -0.676% |
| LOW_HURDLE_CONTROL | 4h | 622 | 99 | -2.163% | -0.033% |
| LOW_HURDLE_CONTROL | 24h | 160 | 14 | -3.311% | -0.933% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
