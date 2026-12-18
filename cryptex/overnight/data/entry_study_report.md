# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797564300; captured candles: 11921.
Missed fills: 121; censored exits: 51.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 56 | 4 | -2.1007% | -2.5890% | 19 | 0 |
| COST_AWARE | 2.172% | 74 | 7 | -1.9143% | -2.4035% | 26 | 0 |
| BALANCED_TEST | 1.200% | 332 | 14 | -2.0768% | -2.5652% | 134 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1138 | 28 | -2.0515% | -2.5400% | 508 | 1 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 254 | 117304 | 89334 | 90 | 56 | -2.1007% | 69.801% |
| COST_AWARE | 305 | 117218 | 88106 | 113 | 74 | -1.9143% | 76.321% |
| BALANCED_TEST | 1225 | 115311 | 88106 | 539 | 332 | -2.0768% | 99.908% |
| LOW_HURDLE_CONTROL | 4627 | 105385 | 86767 | 2049 | 1138 | -2.0515% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 37 | 15 | -2.065% | -0.429% |
| V4_TAKER_STRICT | 24h | 14 | 6 | -6.985% | -4.843% |
| COST_AWARE | 4h | 51 | 22 | -2.232% | -0.303% |
| COST_AWARE | 24h | 24 | 9 | -6.246% | -4.250% |
| BALANCED_TEST | 4h | 221 | 55 | -1.511% | +0.382% |
| BALANCED_TEST | 24h | 87 | 13 | -3.060% | -0.806% |
| LOW_HURDLE_CONTROL | 4h | 631 | 100 | -2.188% | -0.061% |
| LOW_HURDLE_CONTROL | 24h | 165 | 15 | -3.106% | -0.994% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
