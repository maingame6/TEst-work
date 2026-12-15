# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797324600; captured candles: 11185.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 66 | 6 | -1.9397% | -2.4288% | 24 | 0 |
| COST_AWARE | 2.172% | 79 | 7 | -1.8869% | -2.3762% | 29 | 0 |
| BALANCED_TEST | 1.200% | 328 | 15 | -2.0219% | -2.5106% | 141 | 1 |
| LOW_HURDLE_CONTROL | 0.500% | 1127 | 34 | -2.0149% | -2.5036% | 507 | 5 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 246 | 110120 | 83952 | 87 | 66 | -1.9397% | 72.809% |
| COST_AWARE | 296 | 110035 | 82809 | 109 | 79 | -1.8869% | 78.020% |
| BALANCED_TEST | 1137 | 108233 | 82809 | 495 | 328 | -2.0219% | 99.880% |
| LOW_HURDLE_CONTROL | 4300 | 98922 | 81566 | 1898 | 1127 | -2.0149% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 47 | 17 | -2.153% | -0.496% |
| V4_TAKER_STRICT | 24h | 24 | 7 | -5.805% | -3.609% |
| COST_AWARE | 4h | 56 | 22 | -2.099% | -0.282% |
| COST_AWARE | 24h | 29 | 9 | -5.255% | -3.126% |
| BALANCED_TEST | 4h | 220 | 52 | -1.472% | +0.386% |
| BALANCED_TEST | 24h | 87 | 13 | -2.899% | -0.717% |
| LOW_HURDLE_CONTROL | 4h | 626 | 101 | -2.227% | -0.130% |
| LOW_HURDLE_CONTROL | 24h | 173 | 15 | -3.180% | -0.859% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
