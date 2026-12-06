# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796558400; captured candles: 8843.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 67 | 6 | -1.8924% | -2.3817% | 26 | 0 |
| COST_AWARE | 2.172% | 81 | 7 | -1.8714% | -2.3608% | 30 | 0 |
| BALANCED_TEST | 1.200% | 309 | 12 | -2.0434% | -2.5320% | 127 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1143 | 27 | -2.0381% | -2.5267% | 510 | 1 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 223 | 88947 | 67842 | 73 | 67 | -1.8924% | 72.465% |
| COST_AWARE | 264 | 88873 | 66907 | 92 | 81 | -1.8714% | 78.574% |
| BALANCED_TEST | 924 | 87356 | 66907 | 399 | 309 | -2.0434% | 99.835% |
| LOW_HURDLE_CONTROL | 3411 | 79904 | 65881 | 1509 | 1143 | -2.0381% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 42 | 16 | -1.690% | -0.057% |
| V4_TAKER_STRICT | 24h | 17 | 6 | -5.981% | -3.564% |
| COST_AWARE | 4h | 47 | 18 | -1.363% | +0.248% |
| COST_AWARE | 24h | 20 | 7 | -5.317% | -2.997% |
| BALANCED_TEST | 4h | 186 | 45 | -1.395% | +0.432% |
| BALANCED_TEST | 24h | 70 | 10 | -3.203% | -0.889% |
| LOW_HURDLE_CONTROL | 4h | 542 | 85 | -2.365% | -0.165% |
| LOW_HURDLE_CONTROL | 24h | 146 | 12 | -3.945% | -1.614% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
