# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797160800; captured candles: 10640.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 66 | 6 | -1.9397% | -2.4288% | 24 | 0 |
| COST_AWARE | 2.172% | 78 | 7 | -1.8841% | -2.3735% | 29 | 0 |
| BALANCED_TEST | 1.200% | 331 | 15 | -2.0276% | -2.5163% | 140 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1125 | 34 | -2.0215% | -2.5102% | 501 | 0 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 246 | 105976 | 80792 | 87 | 66 | -1.9397% | 72.809% |
| COST_AWARE | 295 | 105893 | 79691 | 108 | 78 | -1.8841% | 77.548% |
| BALANCED_TEST | 1132 | 104098 | 79691 | 490 | 331 | -2.0276% | 99.889% |
| LOW_HURDLE_CONTROL | 4221 | 94979 | 78481 | 1848 | 1125 | -2.0215% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 47 | 17 | -2.153% | -0.496% |
| V4_TAKER_STRICT | 24h | 24 | 7 | -5.805% | -3.609% |
| COST_AWARE | 4h | 55 | 21 | -1.995% | -0.191% |
| COST_AWARE | 24h | 29 | 9 | -5.255% | -3.126% |
| BALANCED_TEST | 4h | 224 | 52 | -1.571% | +0.296% |
| BALANCED_TEST | 24h | 91 | 13 | -3.256% | -0.955% |
| LOW_HURDLE_CONTROL | 4h | 626 | 97 | -2.200% | -0.075% |
| LOW_HURDLE_CONTROL | 24h | 174 | 15 | -3.675% | -1.408% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
