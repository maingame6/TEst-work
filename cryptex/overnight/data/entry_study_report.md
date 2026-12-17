# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797533700; captured candles: 11819.
Missed fills: 121; censored exits: 51.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 61 | 6 | -1.9344% | -2.4235% | 22 | 0 |
| COST_AWARE | 2.172% | 74 | 7 | -1.9143% | -2.4035% | 26 | 0 |
| BALANCED_TEST | 1.200% | 330 | 14 | -2.0760% | -2.5644% | 135 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1135 | 28 | -2.0523% | -2.5408% | 507 | 1 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 254 | 116212 | 88502 | 90 | 61 | -1.9344% | 69.914% |
| COST_AWARE | 305 | 116126 | 87293 | 113 | 74 | -1.9143% | 76.321% |
| BALANCED_TEST | 1221 | 114226 | 87293 | 536 | 330 | -2.0760% | 99.904% |
| LOW_HURDLE_CONTROL | 4602 | 104373 | 85971 | 2037 | 1135 | -2.0523% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 42 | 16 | -2.262% | -0.645% |
| V4_TAKER_STRICT | 24h | 19 | 7 | -7.079% | -5.054% |
| COST_AWARE | 4h | 51 | 22 | -2.232% | -0.303% |
| COST_AWARE | 24h | 23 | 9 | -6.246% | -4.250% |
| BALANCED_TEST | 4h | 221 | 56 | -1.512% | +0.384% |
| BALANCED_TEST | 24h | 85 | 13 | -2.467% | -0.159% |
| LOW_HURDLE_CONTROL | 4h | 627 | 99 | -2.163% | -0.033% |
| LOW_HURDLE_CONTROL | 24h | 162 | 15 | -2.760% | -0.496% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
