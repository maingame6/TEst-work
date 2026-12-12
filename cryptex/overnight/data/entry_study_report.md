# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797085200; captured candles: 10388.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 66 | 6 | -1.9397% | -2.4288% | 24 | 0 |
| COST_AWARE | 2.172% | 78 | 7 | -1.8841% | -2.3735% | 29 | 0 |
| BALANCED_TEST | 1.200% | 329 | 15 | -2.0273% | -2.5159% | 139 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1127 | 34 | -2.0191% | -2.5078% | 506 | 1 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 246 | 104172 | 79392 | 87 | 66 | -1.9397% | 72.809% |
| COST_AWARE | 295 | 104089 | 78312 | 108 | 78 | -1.8841% | 77.548% |
| BALANCED_TEST | 1129 | 102302 | 78312 | 488 | 329 | -2.0273% | 99.885% |
| LOW_HURDLE_CONTROL | 4176 | 93258 | 77121 | 1821 | 1127 | -2.0191% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 47 | 17 | -2.153% | -0.496% |
| V4_TAKER_STRICT | 24h | 24 | 7 | -5.805% | -3.609% |
| COST_AWARE | 4h | 55 | 21 | -1.995% | -0.191% |
| COST_AWARE | 24h | 29 | 9 | -5.255% | -3.126% |
| BALANCED_TEST | 4h | 222 | 51 | -1.531% | +0.345% |
| BALANCED_TEST | 24h | 91 | 13 | -3.256% | -0.955% |
| LOW_HURDLE_CONTROL | 4h | 629 | 96 | -2.285% | -0.135% |
| LOW_HURDLE_CONTROL | 24h | 181 | 15 | -3.620% | -1.253% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
