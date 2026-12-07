# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796633100; captured candles: 9092.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 70 | 6 | -1.9153% | -2.4045% | 27 | 0 |
| COST_AWARE | 2.172% | 84 | 7 | -1.8905% | -2.3799% | 31 | 0 |
| BALANCED_TEST | 1.200% | 318 | 12 | -2.0503% | -2.5388% | 131 | 1 |
| LOW_HURDLE_CONTROL | 0.500% | 1128 | 29 | -2.0227% | -2.5114% | 510 | 3 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 238 | 91997 | 70115 | 80 | 70 | -1.9153% | 74.420% |
| COST_AWARE | 284 | 91921 | 69148 | 99 | 84 | -1.8905% | 80.084% |
| BALANCED_TEST | 1003 | 90318 | 69148 | 427 | 318 | -2.0503% | 99.866% |
| LOW_HURDLE_CONTROL | 3668 | 82395 | 68079 | 1593 | 1128 | -2.0227% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 46 | 15 | -1.822% | -0.136% |
| V4_TAKER_STRICT | 24h | 18 | 7 | -4.848% | -2.591% |
| COST_AWARE | 4h | 52 | 18 | -1.615% | +0.107% |
| COST_AWARE | 24h | 22 | 8 | -4.408% | -2.216% |
| BALANCED_TEST | 4h | 200 | 45 | -1.503% | +0.379% |
| BALANCED_TEST | 24h | 78 | 11 | -2.356% | -0.058% |
| LOW_HURDLE_CONTROL | 4h | 556 | 85 | -2.270% | -0.098% |
| LOW_HURDLE_CONTROL | 24h | 160 | 13 | -3.204% | -0.922% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
