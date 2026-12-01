# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796088900; captured candles: 7293.
Missed fills: 120; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 31 | 2 | -1.9572% | -2.4462% | 12 | 0 |
| COST_AWARE | 2.172% | 39 | 2 | -2.1021% | -2.5904% | 13 | 0 |
| BALANCED_TEST | 1.200% | 204 | 4 | -2.1561% | -2.6441% | 81 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1023 | 11 | -2.1021% | -2.5904% | 445 | 0 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 121 | 69944 | 53415 | 35 | 30 | -1.9349% | 45.935% |
| COST_AWARE | 142 | 69915 | 52668 | 46 | 38 | -2.0883% | 56.455% |
| BALANCED_TEST | 524 | 69192 | 52668 | 237 | 182 | -2.1160% | 98.838% |
| LOW_HURDLE_CONTROL | 2344 | 63927 | 51864 | 1133 | 934 | -2.0863% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 19 | 9 | -2.248% | +0.191% |
| V4_TAKER_STRICT | 24h | 13 | 4 | -3.038% | -0.457% |
| COST_AWARE | 4h | 22 | 10 | -1.956% | +0.203% |
| COST_AWARE | 24h | 15 | 5 | -2.802% | -0.286% |
| BALANCED_TEST | 4h | 127 | 36 | -1.575% | +0.446% |
| BALANCED_TEST | 24h | 53 | 8 | -2.464% | -0.627% |
| LOW_HURDLE_CONTROL | 4h | 461 | 77 | -2.231% | -0.048% |
| LOW_HURDLE_CONTROL | 24h | 126 | 11 | -2.664% | -0.403% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
