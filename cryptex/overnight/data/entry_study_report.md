# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796542500; captured candles: 8790.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 67 | 6 | -1.8924% | -2.3817% | 26 | 0 |
| COST_AWARE | 2.172% | 83 | 7 | -1.9266% | -2.4158% | 30 | 0 |
| BALANCED_TEST | 1.200% | 310 | 12 | -2.0712% | -2.5597% | 124 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1140 | 27 | -2.0474% | -2.5359% | 504 | 4 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 223 | 88321 | 67382 | 73 | 67 | -1.8924% | 72.465% |
| COST_AWARE | 264 | 88248 | 66451 | 92 | 83 | -1.9266% | 80.323% |
| BALANCED_TEST | 917 | 86740 | 66451 | 393 | 310 | -2.0712% | 99.852% |
| LOW_HURDLE_CONTROL | 3354 | 79379 | 65430 | 1487 | 1140 | -2.0474% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 42 | 16 | -1.690% | -0.057% |
| V4_TAKER_STRICT | 24h | 17 | 6 | -5.981% | -3.564% |
| COST_AWARE | 4h | 49 | 19 | -1.485% | +0.248% |
| COST_AWARE | 24h | 20 | 7 | -5.317% | -2.997% |
| BALANCED_TEST | 4h | 192 | 45 | -1.365% | +0.477% |
| BALANCED_TEST | 24h | 70 | 10 | -3.203% | -0.889% |
| LOW_HURDLE_CONTROL | 4h | 550 | 86 | -2.358% | -0.148% |
| LOW_HURDLE_CONTROL | 24h | 147 | 13 | -3.770% | -1.464% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
