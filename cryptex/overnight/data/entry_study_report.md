# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796286600; captured candles: 7951.
Missed fills: 120; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 34 | 2 | -1.8299% | -2.3195% | 15 | 0 |
| COST_AWARE | 2.172% | 42 | 2 | -1.9764% | -2.4653% | 16 | 0 |
| BALANCED_TEST | 1.200% | 227 | 6 | -2.1394% | -2.6275% | 89 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1104 | 13 | -2.0998% | -2.5881% | 477 | 1 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 130 | 76046 | 58095 | 38 | 33 | -1.8057% | 46.766% |
| COST_AWARE | 152 | 76013 | 57305 | 49 | 41 | -1.9605% | 56.901% |
| BALANCED_TEST | 561 | 75214 | 57305 | 260 | 205 | -2.1020% | 99.270% |
| LOW_HURDLE_CONTROL | 2511 | 69625 | 56439 | 1215 | 1015 | -2.0851% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 22 | 11 | -2.449% | -0.334% |
| V4_TAKER_STRICT | 24h | 15 | 5 | -3.550% | -1.360% |
| COST_AWARE | 4h | 25 | 12 | -2.118% | -0.252% |
| COST_AWARE | 24h | 17 | 6 | -3.180% | -1.065% |
| BALANCED_TEST | 4h | 141 | 41 | -1.573% | +0.339% |
| BALANCED_TEST | 24h | 62 | 10 | -1.650% | +0.489% |
| LOW_HURDLE_CONTROL | 4h | 512 | 87 | -2.189% | -0.020% |
| LOW_HURDLE_CONTROL | 24h | 150 | 13 | -2.557% | -0.295% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
