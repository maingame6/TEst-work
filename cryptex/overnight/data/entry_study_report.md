# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796308500; captured candles: 8024.
Missed fills: 120; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 36 | 3 | -1.7478% | -2.2378% | 16 | 1 |
| COST_AWARE | 2.172% | 46 | 3 | -1.8789% | -2.3683% | 19 | 1 |
| BALANCED_TEST | 1.200% | 242 | 7 | -2.0772% | -2.5657% | 100 | 5 |
| LOW_HURDLE_CONTROL | 0.500% | 1127 | 14 | -2.0909% | -2.5792% | 490 | 5 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 138 | 77245 | 58980 | 43 | 35 | -1.7227% | 47.607% |
| COST_AWARE | 162 | 77207 | 58175 | 56 | 45 | -1.8623% | 58.461% |
| BALANCED_TEST | 618 | 76251 | 58175 | 280 | 220 | -2.0362% | 99.387% |
| LOW_HURDLE_CONTROL | 2609 | 70517 | 57297 | 1242 | 1038 | -2.0757% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 22 | 11 | -2.449% | -0.334% |
| V4_TAKER_STRICT | 24h | 15 | 5 | -3.550% | -1.360% |
| COST_AWARE | 4h | 26 | 13 | -1.539% | +0.344% |
| COST_AWARE | 24h | 17 | 6 | -3.180% | -1.065% |
| BALANCED_TEST | 4h | 146 | 42 | -1.692% | +0.239% |
| BALANCED_TEST | 24h | 62 | 10 | -1.650% | +0.489% |
| LOW_HURDLE_CONTROL | 4h | 520 | 88 | -2.239% | -0.063% |
| LOW_HURDLE_CONTROL | 24h | 150 | 13 | -2.557% | -0.295% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
