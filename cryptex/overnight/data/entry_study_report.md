# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796659500; captured candles: 9180.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 70 | 6 | -1.9153% | -2.4045% | 27 | 2 |
| COST_AWARE | 2.172% | 83 | 7 | -1.8844% | -2.3738% | 31 | 2 |
| BALANCED_TEST | 1.200% | 322 | 15 | -2.0132% | -2.5019% | 134 | 5 |
| LOW_HURDLE_CONTROL | 0.500% | 1125 | 31 | -2.0164% | -2.5051% | 510 | 4 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 240 | 93167 | 70990 | 82 | 70 | -1.9153% | 74.420% |
| COST_AWARE | 286 | 93090 | 70012 | 101 | 83 | -1.8844% | 79.594% |
| BALANCED_TEST | 1031 | 91444 | 70012 | 438 | 322 | -2.0132% | 99.861% |
| LOW_HURDLE_CONTROL | 3722 | 83427 | 68932 | 1610 | 1125 | -2.0164% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 46 | 15 | -1.822% | -0.136% |
| V4_TAKER_STRICT | 24h | 24 | 7 | -4.848% | -2.591% |
| COST_AWARE | 4h | 51 | 18 | -1.651% | +0.144% |
| COST_AWARE | 24h | 28 | 8 | -4.408% | -2.216% |
| BALANCED_TEST | 4h | 199 | 45 | -1.392% | +0.519% |
| BALANCED_TEST | 24h | 85 | 11 | -2.356% | -0.058% |
| LOW_HURDLE_CONTROL | 4h | 557 | 85 | -2.294% | -0.117% |
| LOW_HURDLE_CONTROL | 24h | 163 | 13 | -3.204% | -0.922% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
