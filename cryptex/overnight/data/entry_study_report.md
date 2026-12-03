# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796277600; captured candles: 7921.
Missed fills: 120; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 34 | 2 | -1.8299% | -2.3195% | 15 | 0 |
| COST_AWARE | 2.172% | 42 | 2 | -1.9764% | -2.4653% | 16 | 0 |
| BALANCED_TEST | 1.200% | 224 | 6 | -2.1298% | -2.6180% | 89 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1099 | 13 | -2.0986% | -2.5869% | 476 | 0 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 130 | 75607 | 57732 | 38 | 33 | -1.8057% | 46.766% |
| COST_AWARE | 152 | 75577 | 56944 | 49 | 41 | -1.9605% | 56.901% |
| BALANCED_TEST | 557 | 74813 | 56944 | 257 | 202 | -2.0908% | 99.204% |
| LOW_HURDLE_CONTROL | 2503 | 69244 | 56083 | 1209 | 1010 | -2.0837% | 100.000% |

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
