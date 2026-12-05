# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796432700; captured candles: 8436.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 54 | 4 | -1.8357% | -2.3253% | 22 | 0 |
| COST_AWARE | 2.172% | 67 | 4 | -1.9382% | -2.4273% | 25 | 0 |
| BALANCED_TEST | 1.200% | 295 | 9 | -2.1149% | -2.6031% | 114 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1184 | 20 | -2.0785% | -2.5669% | 509 | 1 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 177 | 83409 | 63680 | 59 | 54 | -1.8357% | 63.483% |
| COST_AWARE | 212 | 83351 | 62800 | 75 | 67 | -1.9382% | 73.260% |
| BALANCED_TEST | 783 | 82128 | 62800 | 342 | 286 | -2.1056% | 99.822% |
| LOW_HURDLE_CONTROL | 2989 | 75637 | 61846 | 1360 | 1159 | -2.0730% | 100.000% |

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
| BALANCED_TEST | 4h | 182 | 47 | -1.627% | +0.438% |
| BALANCED_TEST | 24h | 59 | 10 | -1.650% | +0.489% |
| LOW_HURDLE_CONTROL | 4h | 568 | 96 | -2.426% | -0.230% |
| LOW_HURDLE_CONTROL | 24h | 143 | 13 | -2.557% | -0.295% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
