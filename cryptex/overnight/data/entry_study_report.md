# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797478500; captured candles: 11635.
Missed fills: 121; censored exits: 51.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 62 | 6 | -1.9139% | -2.4031% | 23 | 0 |
| COST_AWARE | 2.172% | 76 | 7 | -1.8697% | -2.3591% | 28 | 0 |
| BALANCED_TEST | 1.200% | 333 | 14 | -2.0549% | -2.5434% | 141 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1129 | 30 | -2.0351% | -2.5237% | 512 | 1 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 248 | 114297 | 87060 | 88 | 62 | -1.9139% | 70.108% |
| COST_AWARE | 299 | 114211 | 85862 | 111 | 76 | -1.8697% | 76.414% |
| BALANCED_TEST | 1184 | 112348 | 85862 | 523 | 333 | -2.0549% | 99.903% |
| LOW_HURDLE_CONTROL | 4491 | 102684 | 84565 | 1983 | 1129 | -2.0351% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 43 | 17 | -2.164% | -0.525% |
| V4_TAKER_STRICT | 24h | 20 | 7 | -6.698% | -4.546% |
| COST_AWARE | 4h | 52 | 22 | -2.107% | -0.304% |
| COST_AWARE | 24h | 25 | 10 | -5.527% | -3.426% |
| BALANCED_TEST | 4h | 219 | 55 | -1.475% | +0.428% |
| BALANCED_TEST | 24h | 85 | 13 | -2.940% | -0.591% |
| LOW_HURDLE_CONTROL | 4h | 627 | 103 | -2.152% | -0.054% |
| LOW_HURDLE_CONTROL | 24h | 166 | 15 | -3.132% | -0.840% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
