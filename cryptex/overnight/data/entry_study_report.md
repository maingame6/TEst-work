# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797441300; captured candles: 11511.
Missed fills: 121; censored exits: 51.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 62 | 6 | -1.9139% | -2.4031% | 23 | 0 |
| COST_AWARE | 2.172% | 77 | 7 | -1.8862% | -2.3756% | 28 | 0 |
| BALANCED_TEST | 1.200% | 331 | 15 | -2.0489% | -2.5374% | 137 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1130 | 30 | -2.0339% | -2.5225% | 511 | 1 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 248 | 113069 | 86122 | 88 | 62 | -1.9139% | 70.108% |
| COST_AWARE | 298 | 112984 | 84942 | 110 | 77 | -1.8862% | 77.154% |
| BALANCED_TEST | 1164 | 111147 | 84942 | 509 | 331 | -2.0489% | 99.897% |
| LOW_HURDLE_CONTROL | 4407 | 101636 | 83660 | 1954 | 1130 | -2.0339% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 43 | 17 | -2.164% | -0.525% |
| V4_TAKER_STRICT | 24h | 19 | 6 | -6.578% | -4.487% |
| COST_AWARE | 4h | 54 | 23 | -2.132% | -0.284% |
| COST_AWARE | 24h | 26 | 9 | -5.255% | -3.126% |
| BALANCED_TEST | 4h | 220 | 55 | -1.409% | +0.518% |
| BALANCED_TEST | 24h | 79 | 12 | -2.555% | -0.236% |
| LOW_HURDLE_CONTROL | 4h | 626 | 102 | -2.161% | -0.045% |
| LOW_HURDLE_CONTROL | 24h | 161 | 16 | -2.905% | -0.566% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
