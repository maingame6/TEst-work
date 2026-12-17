# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797493200; captured candles: 11684.
Missed fills: 121; censored exits: 51.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 60 | 6 | -1.8886% | -2.3779% | 22 | 0 |
| COST_AWARE | 2.172% | 73 | 7 | -1.8764% | -2.3658% | 26 | 0 |
| BALANCED_TEST | 1.200% | 331 | 14 | -2.0573% | -2.5458% | 141 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1136 | 28 | -2.0408% | -2.5294% | 517 | 1 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 248 | 114828 | 87476 | 88 | 60 | -1.8886% | 68.441% |
| COST_AWARE | 299 | 114742 | 86274 | 111 | 73 | -1.8764% | 75.162% |
| BALANCED_TEST | 1188 | 112874 | 86274 | 525 | 331 | -2.0573% | 99.900% |
| LOW_HURDLE_CONTROL | 4512 | 103167 | 84973 | 1996 | 1136 | -2.0408% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 41 | 16 | -2.126% | -0.600% |
| V4_TAKER_STRICT | 24h | 20 | 7 | -6.698% | -4.546% |
| COST_AWARE | 4h | 50 | 22 | -2.133% | -0.271% |
| COST_AWARE | 24h | 24 | 9 | -5.950% | -3.854% |
| BALANCED_TEST | 4h | 222 | 55 | -1.444% | +0.449% |
| BALANCED_TEST | 24h | 83 | 13 | -3.287% | -1.048% |
| LOW_HURDLE_CONTROL | 4h | 632 | 103 | -2.142% | -0.031% |
| LOW_HURDLE_CONTROL | 24h | 166 | 15 | -3.132% | -0.840% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
