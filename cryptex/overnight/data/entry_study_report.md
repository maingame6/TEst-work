# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797575400; captured candles: 11958.
Missed fills: 121; censored exits: 51.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 56 | 4 | -2.1007% | -2.5890% | 19 | 0 |
| COST_AWARE | 2.172% | 70 | 6 | -2.0101% | -2.4989% | 23 | 0 |
| BALANCED_TEST | 1.200% | 332 | 14 | -2.0768% | -2.5652% | 134 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1142 | 28 | -2.0511% | -2.5396% | 511 | 1 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 254 | 117505 | 89483 | 90 | 56 | -2.1007% | 69.801% |
| COST_AWARE | 305 | 117419 | 88253 | 113 | 70 | -2.0101% | 76.233% |
| BALANCED_TEST | 1225 | 115512 | 88253 | 539 | 332 | -2.0768% | 99.908% |
| LOW_HURDLE_CONTROL | 4633 | 105578 | 86914 | 2053 | 1142 | -2.0511% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 37 | 15 | -2.065% | -0.429% |
| V4_TAKER_STRICT | 24h | 14 | 6 | -6.985% | -4.843% |
| COST_AWARE | 4h | 47 | 22 | -2.197% | -0.355% |
| COST_AWARE | 24h | 20 | 9 | -6.246% | -4.462% |
| BALANCED_TEST | 4h | 224 | 56 | -1.549% | +0.350% |
| BALANCED_TEST | 24h | 87 | 13 | -3.060% | -0.806% |
| LOW_HURDLE_CONTROL | 4h | 635 | 100 | -2.188% | -0.061% |
| LOW_HURDLE_CONTROL | 24h | 165 | 15 | -3.106% | -0.994% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
