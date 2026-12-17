# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797482100; captured candles: 11647.
Missed fills: 121; censored exits: 51.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 61 | 6 | -1.8887% | -2.3781% | 23 | 0 |
| COST_AWARE | 2.172% | 75 | 7 | -1.8803% | -2.3697% | 27 | 0 |
| BALANCED_TEST | 1.200% | 333 | 14 | -2.0606% | -2.5491% | 140 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1131 | 28 | -2.0439% | -2.5324% | 512 | 1 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 248 | 114441 | 87173 | 88 | 61 | -1.8887% | 69.040% |
| COST_AWARE | 299 | 114355 | 85974 | 111 | 75 | -1.8803% | 76.157% |
| BALANCED_TEST | 1184 | 112491 | 85974 | 523 | 333 | -2.0606% | 99.905% |
| LOW_HURDLE_CONTROL | 4496 | 102816 | 84676 | 1987 | 1131 | -2.0439% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 42 | 17 | -2.260% | -0.713% |
| V4_TAKER_STRICT | 24h | 20 | 7 | -6.698% | -4.546% |
| COST_AWARE | 4h | 51 | 22 | -2.177% | -0.325% |
| COST_AWARE | 24h | 25 | 10 | -5.527% | -3.426% |
| BALANCED_TEST | 4h | 221 | 56 | -1.458% | +0.440% |
| BALANCED_TEST | 24h | 85 | 13 | -2.940% | -0.591% |
| LOW_HURDLE_CONTROL | 4h | 628 | 102 | -2.153% | -0.054% |
| LOW_HURDLE_CONTROL | 24h | 166 | 15 | -3.132% | -0.840% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
