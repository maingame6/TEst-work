# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1798452600; captured candles: 13148.
Missed fills: 132; censored exits: 53.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 59 | 4 | -2.0549% | -2.5434% | 22 | 0 |
| COST_AWARE | 2.172% | 74 | 5 | -2.0094% | -2.4981% | 28 | 0 |
| BALANCED_TEST | 1.200% | 340 | 13 | -2.1153% | -2.6036% | 135 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1127 | 26 | -2.0481% | -2.5366% | 506 | 0 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 259 | 127107 | 96810 | 94 | 59 | -2.0549% | 70.875% |
| COST_AWARE | 312 | 127019 | 95487 | 119 | 74 | -2.0094% | 77.940% |
| BALANCED_TEST | 1273 | 125049 | 95487 | 561 | 340 | -2.1153% | 99.932% |
| LOW_HURDLE_CONTROL | 4890 | 114581 | 94068 | 2192 | 1127 | -2.0481% | 100.000% |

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
| BALANCED_TEST | 4h | 225 | 56 | -1.513% | +0.368% |
| BALANCED_TEST | 24h | 86 | 13 | -2.716% | -0.647% |
| LOW_HURDLE_CONTROL | 4h | 608 | 96 | -2.005% | +0.110% |
| LOW_HURDLE_CONTROL | 24h | 156 | 14 | -3.194% | -1.024% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
