# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796506200; captured candles: 8669.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 66 | 6 | -1.9014% | -2.3907% | 25 | 1 |
| COST_AWARE | 2.172% | 81 | 7 | -1.9412% | -2.4303% | 28 | 1 |
| BALANCED_TEST | 1.200% | 309 | 12 | -2.0878% | -2.5762% | 121 | 1 |
| LOW_HURDLE_CONTROL | 0.500% | 1144 | 27 | -2.0593% | -2.5478% | 493 | 5 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 223 | 86905 | 66327 | 73 | 66 | -1.9014% | 72.103% |
| COST_AWARE | 263 | 86833 | 65406 | 91 | 81 | -1.9412% | 79.785% |
| BALANCED_TEST | 906 | 85345 | 65406 | 386 | 309 | -2.0878% | 99.856% |
| LOW_HURDLE_CONTROL | 3273 | 78205 | 64399 | 1451 | 1144 | -2.0593% | 100.000% |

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
| BALANCED_TEST | 4h | 190 | 45 | -1.428% | +0.417% |
| BALANCED_TEST | 24h | 71 | 11 | -2.954% | -0.695% |
| LOW_HURDLE_CONTROL | 4h | 556 | 92 | -2.473% | -0.288% |
| LOW_HURDLE_CONTROL | 24h | 157 | 14 | -4.113% | -1.746% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
