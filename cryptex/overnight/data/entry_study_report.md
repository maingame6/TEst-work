# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796491200; captured candles: 8631.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 60 | 5 | -1.9359% | -2.4250% | 22 | 1 |
| COST_AWARE | 2.172% | 75 | 6 | -1.9720% | -2.4609% | 25 | 1 |
| BALANCED_TEST | 1.200% | 306 | 12 | -2.0954% | -2.5837% | 117 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1159 | 25 | -2.0708% | -2.5592% | 494 | 2 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 208 | 86368 | 65877 | 71 | 60 | -1.9359% | 70.211% |
| COST_AWARE | 247 | 86296 | 64963 | 89 | 75 | -1.9720% | 78.706% |
| BALANCED_TEST | 884 | 84835 | 64963 | 381 | 306 | -2.0954% | 99.855% |
| LOW_HURDLE_CONTROL | 3210 | 77812 | 63961 | 1438 | 1159 | -2.0708% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 41 | 15 | -1.630% | +0.026% |
| V4_TAKER_STRICT | 24h | 17 | 6 | -5.981% | -3.564% |
| COST_AWARE | 4h | 47 | 18 | -1.423% | +0.334% |
| COST_AWARE | 24h | 20 | 7 | -5.317% | -2.997% |
| BALANCED_TEST | 4h | 188 | 45 | -1.482% | +0.401% |
| BALANCED_TEST | 24h | 71 | 11 | -2.954% | -0.695% |
| LOW_HURDLE_CONTROL | 4h | 561 | 92 | -2.438% | -0.261% |
| LOW_HURDLE_CONTROL | 24h | 157 | 14 | -4.113% | -1.746% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
