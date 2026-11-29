# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1795958400; captured candles: 6858.
Missed fills: 120; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 31 | 2 | -1.9572% | -2.4462% | 12 | 0 |
| COST_AWARE | 2.172% | 38 | 2 | -2.0981% | -2.5863% | 13 | 0 |
| BALANCED_TEST | 1.200% | 189 | 4 | -2.1625% | -2.6505% | 73 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 945 | 11 | -2.1069% | -2.5951% | 404 | 0 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 121 | 65909 | 50300 | 35 | 30 | -1.9349% | 45.935% |
| COST_AWARE | 142 | 65881 | 49584 | 46 | 37 | -2.0838% | 55.450% |
| BALANCED_TEST | 498 | 65201 | 49584 | 227 | 167 | -2.1196% | 98.409% |
| LOW_HURDLE_CONTROL | 2167 | 60309 | 48820 | 1060 | 856 | -2.0901% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 19 | 9 | -2.248% | +0.191% |
| V4_TAKER_STRICT | 24h | 13 | 4 | -3.038% | -0.457% |
| COST_AWARE | 4h | 21 | 9 | -1.883% | +0.266% |
| COST_AWARE | 24h | 14 | 4 | -3.038% | -0.457% |
| BALANCED_TEST | 4h | 112 | 32 | -1.751% | +0.244% |
| BALANCED_TEST | 24h | 44 | 7 | -2.794% | -1.037% |
| LOW_HURDLE_CONTROL | 4h | 411 | 70 | -2.256% | -0.080% |
| LOW_HURDLE_CONTROL | 24h | 112 | 10 | -2.554% | -0.332% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
