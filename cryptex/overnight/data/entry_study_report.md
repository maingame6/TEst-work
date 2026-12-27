# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1798373700; captured candles: 12885.
Missed fills: 132; censored exits: 53.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 59 | 4 | -2.0549% | -2.5434% | 22 | 0 |
| COST_AWARE | 2.172% | 74 | 5 | -2.0094% | -2.4981% | 28 | 0 |
| BALANCED_TEST | 1.200% | 339 | 13 | -2.1139% | -2.6021% | 135 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1128 | 26 | -2.0445% | -2.5330% | 513 | 2 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 259 | 125037 | 95201 | 94 | 59 | -2.0549% | 70.875% |
| COST_AWARE | 312 | 124949 | 93900 | 119 | 74 | -2.0094% | 77.940% |
| BALANCED_TEST | 1272 | 122980 | 93900 | 560 | 339 | -2.1139% | 99.930% |
| LOW_HURDLE_CONTROL | 4866 | 112604 | 92501 | 2171 | 1128 | -2.0445% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 40 | 16 | -1.937% | -0.440% |
| V4_TAKER_STRICT | 24h | 17 | 7 | -6.632% | -4.488% |
| COST_AWARE | 4h | 51 | 22 | -1.996% | -0.154% |
| COST_AWARE | 24h | 22 | 9 | -5.609% | -3.567% |
| BALANCED_TEST | 4h | 223 | 54 | -1.469% | +0.401% |
| BALANCED_TEST | 24h | 85 | 12 | -2.273% | -0.174% |
| LOW_HURDLE_CONTROL | 4h | 607 | 100 | -2.047% | +0.065% |
| LOW_HURDLE_CONTROL | 24h | 160 | 13 | -3.214% | -0.981% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
