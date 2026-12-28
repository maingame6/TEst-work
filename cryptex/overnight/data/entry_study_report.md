# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1798475700; captured candles: 13225.
Missed fills: 132; censored exits: 53.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 59 | 4 | -2.0549% | -2.5434% | 22 | 0 |
| COST_AWARE | 2.172% | 73 | 5 | -2.0060% | -2.4948% | 28 | 0 |
| BALANCED_TEST | 1.200% | 337 | 13 | -2.1144% | -2.6026% | 134 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1131 | 26 | -2.0495% | -2.5380% | 505 | 0 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 259 | 127739 | 97283 | 94 | 59 | -2.0549% | 70.875% |
| COST_AWARE | 312 | 127651 | 95950 | 119 | 73 | -2.0060% | 77.431% |
| BALANCED_TEST | 1273 | 125680 | 95950 | 561 | 337 | -2.1144% | 99.927% |
| LOW_HURDLE_CONTROL | 4907 | 115183 | 94524 | 2201 | 1131 | -2.0495% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 40 | 16 | -1.937% | -0.440% |
| V4_TAKER_STRICT | 24h | 17 | 7 | -6.632% | -4.488% |
| COST_AWARE | 4h | 50 | 21 | -1.966% | -0.144% |
| COST_AWARE | 24h | 21 | 8 | -6.078% | -4.063% |
| BALANCED_TEST | 4h | 222 | 56 | -1.545% | +0.334% |
| BALANCED_TEST | 24h | 83 | 13 | -2.906% | -0.844% |
| LOW_HURDLE_CONTROL | 4h | 611 | 97 | -2.040% | +0.070% |
| LOW_HURDLE_CONTROL | 24h | 159 | 14 | -3.492% | -1.248% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
