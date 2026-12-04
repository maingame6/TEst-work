# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796375100; captured candles: 8244.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 51 | 3 | -1.9382% | -2.4273% | 21 | 0 |
| COST_AWARE | 2.172% | 62 | 3 | -2.0236% | -2.5122% | 24 | 0 |
| BALANCED_TEST | 1.200% | 280 | 7 | -2.1362% | -2.6243% | 112 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1193 | 17 | -2.0868% | -2.5751% | 518 | 2 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 173 | 80320 | 61346 | 55 | 50 | -1.9244% | 63.282% |
| COST_AWARE | 205 | 80273 | 60508 | 69 | 61 | -2.0137% | 71.974% |
| BALANCED_TEST | 722 | 79195 | 60508 | 313 | 258 | -2.1062% | 99.767% |
| LOW_HURDLE_CONTROL | 2831 | 73037 | 59589 | 1306 | 1104 | -2.0722% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 31 | 13 | -1.976% | +0.099% |
| V4_TAKER_STRICT | 24h | 15 | 5 | -3.550% | -1.360% |
| COST_AWARE | 4h | 35 | 15 | -1.653% | +0.440% |
| COST_AWARE | 24h | 17 | 6 | -3.180% | -1.065% |
| BALANCED_TEST | 4h | 164 | 44 | -1.457% | +0.523% |
| BALANCED_TEST | 24h | 62 | 10 | -1.650% | +0.489% |
| LOW_HURDLE_CONTROL | 4h | 550 | 92 | -2.275% | -0.087% |
| LOW_HURDLE_CONTROL | 24h | 150 | 13 | -2.557% | -0.295% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
