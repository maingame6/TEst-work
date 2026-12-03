# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796313300; captured candles: 8040.
Missed fills: 120; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 40 | 3 | -1.8089% | -2.2986% | 17 | 0 |
| COST_AWARE | 2.172% | 50 | 3 | -1.9173% | -2.4065% | 20 | 0 |
| BALANCED_TEST | 1.200% | 252 | 7 | -2.0725% | -2.5610% | 106 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1137 | 14 | -2.0863% | -2.5747% | 496 | 5 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 139 | 77537 | 59204 | 44 | 39 | -1.7879% | 51.974% |
| COST_AWARE | 163 | 77499 | 58396 | 57 | 49 | -1.9028% | 62.169% |
| BALANCED_TEST | 628 | 76518 | 58396 | 285 | 230 | -2.0328% | 99.497% |
| LOW_HURDLE_CONTROL | 2644 | 70687 | 57512 | 1252 | 1048 | -2.0709% | 100.000% |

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
| BALANCED_TEST | 4h | 147 | 43 | -1.540% | +0.423% |
| BALANCED_TEST | 24h | 62 | 10 | -1.650% | +0.489% |
| LOW_HURDLE_CONTROL | 4h | 523 | 89 | -2.187% | -0.004% |
| LOW_HURDLE_CONTROL | 24h | 150 | 13 | -2.557% | -0.295% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
