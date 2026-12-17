# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797480600; captured candles: 11642.
Missed fills: 121; censored exits: 51.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 62 | 6 | -1.9139% | -2.4031% | 23 | 0 |
| COST_AWARE | 2.172% | 75 | 7 | -1.8803% | -2.3697% | 27 | 0 |
| BALANCED_TEST | 1.200% | 334 | 14 | -2.0576% | -2.5461% | 141 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1129 | 28 | -2.0437% | -2.5323% | 512 | 2 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 248 | 114379 | 87121 | 88 | 62 | -1.9139% | 70.108% |
| COST_AWARE | 299 | 114293 | 85922 | 111 | 75 | -1.8803% | 76.157% |
| BALANCED_TEST | 1184 | 112429 | 85922 | 523 | 334 | -2.0576% | 99.906% |
| LOW_HURDLE_CONTROL | 4494 | 102759 | 84624 | 1985 | 1129 | -2.0437% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 43 | 17 | -2.164% | -0.525% |
| V4_TAKER_STRICT | 24h | 20 | 7 | -6.698% | -4.546% |
| COST_AWARE | 4h | 51 | 22 | -2.177% | -0.325% |
| COST_AWARE | 24h | 25 | 10 | -5.527% | -3.426% |
| BALANCED_TEST | 4h | 219 | 55 | -1.475% | +0.428% |
| BALANCED_TEST | 24h | 85 | 13 | -2.940% | -0.591% |
| LOW_HURDLE_CONTROL | 4h | 624 | 102 | -2.153% | -0.054% |
| LOW_HURDLE_CONTROL | 24h | 166 | 15 | -3.132% | -0.840% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
