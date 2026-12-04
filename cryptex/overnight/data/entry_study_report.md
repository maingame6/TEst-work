# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796427600; captured candles: 8419.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 52 | 4 | -1.7949% | -2.2847% | 21 | 2 |
| COST_AWARE | 2.172% | 64 | 4 | -1.9206% | -2.4098% | 24 | 3 |
| BALANCED_TEST | 1.200% | 295 | 9 | -2.1109% | -2.5991% | 113 | 4 |
| LOW_HURDLE_CONTROL | 0.500% | 1189 | 20 | -2.0714% | -2.5598% | 512 | 3 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 177 | 83073 | 63386 | 59 | 52 | -1.7949% | 63.348% |
| COST_AWARE | 212 | 83015 | 62508 | 75 | 64 | -1.9206% | 72.856% |
| BALANCED_TEST | 782 | 81800 | 62508 | 341 | 282 | -2.0954% | 99.839% |
| LOW_HURDLE_CONTROL | 2978 | 75358 | 61557 | 1354 | 1151 | -2.0645% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 33 | 14 | -2.131% | +0.050% |
| V4_TAKER_STRICT | 24h | 15 | 5 | -3.550% | -1.360% |
| COST_AWARE | 4h | 38 | 16 | -1.809% | +0.375% |
| COST_AWARE | 24h | 17 | 6 | -3.180% | -1.065% |
| BALANCED_TEST | 4h | 183 | 47 | -1.627% | +0.438% |
| BALANCED_TEST | 24h | 62 | 10 | -1.650% | +0.489% |
| LOW_HURDLE_CONTROL | 4h | 574 | 95 | -2.293% | -0.097% |
| LOW_HURDLE_CONTROL | 24h | 148 | 13 | -2.557% | -0.295% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
