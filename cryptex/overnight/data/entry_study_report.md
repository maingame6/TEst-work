# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796699700; captured candles: 9250.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 70 | 6 | -1.9652% | -2.4541% | 26 | 0 |
| COST_AWARE | 2.172% | 83 | 7 | -1.9264% | -2.4156% | 30 | 0 |
| BALANCED_TEST | 1.200% | 323 | 15 | -2.0446% | -2.5331% | 130 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1124 | 31 | -2.0285% | -2.5171% | 500 | 0 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 240 | 93962 | 71611 | 82 | 70 | -1.9652% | 75.320% |
| COST_AWARE | 286 | 93885 | 70629 | 101 | 83 | -1.9264% | 80.311% |
| BALANCED_TEST | 1038 | 92227 | 70629 | 443 | 323 | -2.0446% | 99.877% |
| LOW_HURDLE_CONTROL | 3770 | 84107 | 69542 | 1628 | 1124 | -2.0285% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 44 | 14 | -1.740% | -0.200% |
| V4_TAKER_STRICT | 24h | 24 | 7 | -4.848% | -2.591% |
| COST_AWARE | 4h | 50 | 17 | -1.573% | +0.108% |
| COST_AWARE | 24h | 28 | 8 | -4.408% | -2.216% |
| BALANCED_TEST | 4h | 199 | 45 | -1.351% | +0.489% |
| BALANCED_TEST | 24h | 85 | 11 | -2.356% | -0.058% |
| LOW_HURDLE_CONTROL | 4h | 553 | 85 | -2.294% | -0.115% |
| LOW_HURDLE_CONTROL | 24h | 163 | 13 | -3.204% | -0.922% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
