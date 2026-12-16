# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797403200; captured candles: 11384.
Missed fills: 121; censored exits: 51.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 67 | 6 | -1.9483% | -2.4373% | 24 | 0 |
| COST_AWARE | 2.172% | 80 | 7 | -1.8948% | -2.3841% | 29 | 0 |
| BALANCED_TEST | 1.200% | 331 | 15 | -2.0378% | -2.5264% | 138 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1122 | 35 | -2.0159% | -2.5046% | 501 | 0 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 248 | 111799 | 85204 | 88 | 67 | -1.9483% | 73.493% |
| COST_AWARE | 298 | 111714 | 84044 | 110 | 80 | -1.8948% | 78.573% |
| BALANCED_TEST | 1161 | 109881 | 84044 | 506 | 331 | -2.0378% | 99.893% |
| LOW_HURDLE_CONTROL | 4380 | 100439 | 82780 | 1934 | 1122 | -2.0159% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 48 | 18 | -2.191% | -0.487% |
| V4_TAKER_STRICT | 24h | 24 | 7 | -5.805% | -3.609% |
| COST_AWARE | 4h | 57 | 23 | -2.132% | -0.284% |
| COST_AWARE | 24h | 29 | 9 | -5.255% | -3.126% |
| BALANCED_TEST | 4h | 220 | 53 | -1.353% | +0.522% |
| BALANCED_TEST | 24h | 81 | 13 | -2.640% | -0.542% |
| LOW_HURDLE_CONTROL | 4h | 620 | 100 | -2.131% | -0.021% |
| LOW_HURDLE_CONTROL | 24h | 162 | 15 | -3.003% | -0.670% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
