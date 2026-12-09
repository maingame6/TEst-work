# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796847000; captured candles: 9741.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 69 | 6 | -1.9205% | -2.4097% | 27 | 0 |
| COST_AWARE | 2.172% | 80 | 7 | -1.8545% | -2.3440% | 32 | 0 |
| BALANCED_TEST | 1.200% | 333 | 15 | -2.0171% | -2.5058% | 142 | 1 |
| LOW_HURDLE_CONTROL | 0.500% | 1118 | 33 | -2.0002% | -2.4890% | 527 | 0 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 243 | 98630 | 75158 | 84 | 69 | -1.9205% | 74.013% |
| COST_AWARE | 290 | 98551 | 74134 | 104 | 80 | -1.8545% | 77.856% |
| BALANCED_TEST | 1105 | 96796 | 74134 | 472 | 333 | -2.0171% | 99.890% |
| LOW_HURDLE_CONTROL | 4013 | 88240 | 72997 | 1721 | 1118 | -2.0002% | 100.000% |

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
| LOW_HURDLE_CONTROL | 4h | 597 | 91 | -2.206% | -0.071% |
| LOW_HURDLE_CONTROL | 24h | 177 | 14 | -3.162% | -0.872% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
