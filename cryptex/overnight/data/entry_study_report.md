# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796769300; captured candles: 9482.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 72 | 6 | -1.9796% | -2.4685% | 27 | 0 |
| COST_AWARE | 2.172% | 83 | 7 | -1.9153% | -2.4045% | 31 | 0 |
| BALANCED_TEST | 1.200% | 326 | 15 | -2.0213% | -2.5100% | 136 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1119 | 31 | -2.0142% | -2.5029% | 514 | 0 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 243 | 96104 | 73254 | 84 | 72 | -1.9796% | 76.531% |
| COST_AWARE | 289 | 96027 | 72249 | 103 | 83 | -1.9153% | 80.124% |
| BALANCED_TEST | 1057 | 94346 | 72249 | 454 | 326 | -2.0213% | 99.875% |
| LOW_HURDLE_CONTROL | 3868 | 86033 | 71141 | 1678 | 1119 | -2.0142% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 46 | 16 | -2.027% | -0.369% |
| V4_TAKER_STRICT | 24h | 24 | 7 | -4.848% | -2.591% |
| COST_AWARE | 4h | 52 | 19 | -1.833% | -0.067% |
| COST_AWARE | 24h | 28 | 8 | -4.408% | -2.216% |
| BALANCED_TEST | 4h | 208 | 47 | -1.458% | +0.381% |
| BALANCED_TEST | 24h | 85 | 11 | -2.356% | -0.058% |
| LOW_HURDLE_CONTROL | 4h | 573 | 87 | -2.244% | -0.099% |
| LOW_HURDLE_CONTROL | 24h | 163 | 13 | -3.204% | -0.922% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
