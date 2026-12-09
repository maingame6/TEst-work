# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796853600; captured candles: 9763.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 69 | 6 | -1.9205% | -2.4097% | 27 | 0 |
| COST_AWARE | 2.172% | 80 | 7 | -1.8545% | -2.3440% | 32 | 0 |
| BALANCED_TEST | 1.200% | 332 | 15 | -2.0189% | -2.5076% | 142 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1119 | 33 | -1.9958% | -2.4846% | 531 | 0 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 243 | 98903 | 75363 | 84 | 69 | -1.9205% | 74.013% |
| COST_AWARE | 290 | 98824 | 74333 | 104 | 80 | -1.8545% | 77.856% |
| BALANCED_TEST | 1105 | 97069 | 74333 | 472 | 332 | -2.0189% | 99.891% |
| LOW_HURDLE_CONTROL | 4027 | 88461 | 73193 | 1726 | 1119 | -1.9958% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 46 | 16 | -2.027% | -0.369% |
| V4_TAKER_STRICT | 24h | 25 | 8 | -5.384% | -3.161% |
| COST_AWARE | 4h | 53 | 20 | -1.886% | -0.106% |
| COST_AWARE | 24h | 29 | 9 | -4.934% | -2.764% |
| BALANCED_TEST | 4h | 221 | 49 | -1.444% | +0.396% |
| BALANCED_TEST | 24h | 92 | 12 | -2.669% | -0.377% |
| LOW_HURDLE_CONTROL | 4h | 598 | 92 | -2.217% | -0.081% |
| LOW_HURDLE_CONTROL | 24h | 177 | 14 | -3.162% | -0.872% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
