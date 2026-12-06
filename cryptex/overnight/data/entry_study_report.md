# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796571900; captured candles: 8888.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 71 | 6 | -1.8934% | -2.3828% | 28 | 2 |
| COST_AWARE | 2.172% | 85 | 7 | -1.8725% | -2.3620% | 32 | 2 |
| BALANCED_TEST | 1.200% | 308 | 12 | -2.0366% | -2.5252% | 130 | 5 |
| LOW_HURDLE_CONTROL | 0.500% | 1136 | 29 | -2.0295% | -2.5182% | 508 | 4 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 238 | 89613 | 68323 | 80 | 71 | -1.8934% | 74.513% |
| COST_AWARE | 284 | 89537 | 67379 | 99 | 85 | -1.8725% | 80.156% |
| BALANCED_TEST | 979 | 87968 | 67379 | 412 | 308 | -2.0366% | 99.828% |
| LOW_HURDLE_CONTROL | 3531 | 80351 | 66344 | 1533 | 1136 | -2.0295% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 41 | 15 | -1.520% | +0.033% |
| V4_TAKER_STRICT | 24h | 17 | 6 | -5.981% | -3.564% |
| COST_AWARE | 4h | 47 | 18 | -1.363% | +0.248% |
| COST_AWARE | 24h | 20 | 7 | -5.317% | -2.997% |
| BALANCED_TEST | 4h | 184 | 44 | -1.345% | +0.519% |
| BALANCED_TEST | 24h | 70 | 10 | -3.203% | -0.889% |
| LOW_HURDLE_CONTROL | 4h | 538 | 84 | -2.314% | -0.148% |
| LOW_HURDLE_CONTROL | 24h | 146 | 12 | -3.945% | -1.614% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
