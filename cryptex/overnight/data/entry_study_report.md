# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796325000; captured candles: 8079.
Missed fills: 120; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 40 | 3 | -1.8089% | -2.2986% | 17 | 0 |
| COST_AWARE | 2.172% | 50 | 3 | -1.9173% | -2.4065% | 20 | 1 |
| BALANCED_TEST | 1.200% | 253 | 7 | -2.0750% | -2.5634% | 106 | 1 |
| LOW_HURDLE_CONTROL | 0.500% | 1147 | 14 | -2.0841% | -2.5724% | 503 | 1 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 139 | 78188 | 59705 | 44 | 39 | -1.7879% | 51.974% |
| COST_AWARE | 164 | 78149 | 58889 | 58 | 49 | -1.9028% | 62.169% |
| BALANCED_TEST | 631 | 77162 | 58889 | 287 | 231 | -2.0356% | 99.510% |
| LOW_HURDLE_CONTROL | 2667 | 71256 | 57996 | 1258 | 1058 | -2.0686% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 25 | 12 | -2.065% | +0.005% |
| V4_TAKER_STRICT | 24h | 15 | 5 | -3.550% | -1.360% |
| COST_AWARE | 4h | 29 | 14 | -1.884% | +0.136% |
| COST_AWARE | 24h | 17 | 6 | -3.180% | -1.065% |
| BALANCED_TEST | 4h | 157 | 43 | -1.540% | +0.423% |
| BALANCED_TEST | 24h | 62 | 10 | -1.650% | +0.489% |
| LOW_HURDLE_CONTROL | 4h | 535 | 89 | -2.187% | -0.004% |
| LOW_HURDLE_CONTROL | 24h | 150 | 13 | -2.557% | -0.295% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
