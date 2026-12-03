# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796307000; captured candles: 8019.
Missed fills: 120; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 35 | 2 | -1.8228% | -2.3124% | 16 | 1 |
| COST_AWARE | 2.172% | 44 | 2 | -1.9695% | -2.4585% | 18 | 2 |
| BALANCED_TEST | 1.200% | 237 | 6 | -2.1184% | -2.6066% | 96 | 5 |
| LOW_HURDLE_CONTROL | 0.500% | 1122 | 13 | -2.0994% | -2.5877% | 486 | 5 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 133 | 77165 | 58925 | 40 | 34 | -1.7991% | 47.607% |
| COST_AWARE | 157 | 77127 | 58125 | 53 | 43 | -1.9543% | 58.461% |
| BALANCED_TEST | 600 | 76196 | 58125 | 275 | 215 | -2.0806% | 99.382% |
| LOW_HURDLE_CONTROL | 2579 | 70481 | 57248 | 1237 | 1033 | -2.0848% | 100.000% |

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
