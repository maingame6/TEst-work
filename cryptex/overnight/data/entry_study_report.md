# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796572500; captured candles: 8890.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 70 | 6 | -1.9164% | -2.4056% | 27 | 2 |
| COST_AWARE | 2.172% | 84 | 7 | -1.8915% | -2.3808% | 31 | 2 |
| BALANCED_TEST | 1.200% | 309 | 12 | -2.0443% | -2.5328% | 130 | 3 |
| LOW_HURDLE_CONTROL | 0.500% | 1137 | 29 | -2.0340% | -2.5226% | 508 | 1 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 238 | 89639 | 68344 | 80 | 70 | -1.9164% | 74.440% |
| COST_AWARE | 284 | 89563 | 67400 | 99 | 84 | -1.8915% | 80.100% |
| BALANCED_TEST | 979 | 87994 | 67400 | 412 | 309 | -2.0443% | 99.835% |
| LOW_HURDLE_CONTROL | 3531 | 80377 | 66365 | 1533 | 1137 | -2.0340% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 40 | 14 | -1.808% | -0.164% |
| V4_TAKER_STRICT | 24h | 17 | 6 | -5.981% | -3.564% |
| COST_AWARE | 4h | 46 | 17 | -1.591% | +0.098% |
| COST_AWARE | 24h | 20 | 7 | -5.317% | -2.997% |
| BALANCED_TEST | 4h | 183 | 43 | -1.435% | +0.466% |
| BALANCED_TEST | 24h | 70 | 10 | -3.203% | -0.889% |
| LOW_HURDLE_CONTROL | 4h | 535 | 84 | -2.340% | -0.149% |
| LOW_HURDLE_CONTROL | 24h | 146 | 12 | -3.945% | -1.614% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
