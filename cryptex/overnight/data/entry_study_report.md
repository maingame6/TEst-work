# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1798686600; captured candles: 13843.
Missed fills: 134; censored exits: 56.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 61 | 4 | -2.1247% | -2.6128% | 21 | 0 |
| COST_AWARE | 2.172% | 78 | 5 | -2.0807% | -2.5691% | 28 | 0 |
| BALANCED_TEST | 1.200% | 346 | 16 | -2.1011% | -2.5894% | 131 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1115 | 27 | -2.0456% | -2.5342% | 495 | 0 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 264 | 133152 | 101416 | 98 | 61 | -2.1247% | 73.246% |
| COST_AWARE | 320 | 133061 | 100013 | 126 | 78 | -2.0807% | 80.780% |
| BALANCED_TEST | 1341 | 130997 | 100013 | 595 | 346 | -2.1011% | 99.937% |
| LOW_HURDLE_CONTROL | 5146 | 120080 | 98530 | 2295 | 1115 | -2.0456% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 40 | 17 | -2.074% | -0.346% |
| V4_TAKER_STRICT | 24h | 15 | 6 | -6.805% | -4.408% |
| COST_AWARE | 4h | 52 | 22 | -2.110% | -0.100% |
| COST_AWARE | 24h | 19 | 7 | -6.222% | -3.934% |
| BALANCED_TEST | 4h | 216 | 55 | -1.727% | +0.131% |
| BALANCED_TEST | 24h | 71 | 12 | -2.634% | -0.933% |
| LOW_HURDLE_CONTROL | 4h | 593 | 95 | -1.914% | +0.153% |
| LOW_HURDLE_CONTROL | 24h | 147 | 13 | -3.605% | -1.424% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
