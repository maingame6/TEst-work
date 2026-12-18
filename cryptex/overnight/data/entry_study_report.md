# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797601500; captured candles: 12045.
Missed fills: 121; censored exits: 51.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 56 | 4 | -2.1007% | -2.5890% | 19 | 0 |
| COST_AWARE | 2.172% | 69 | 5 | -2.0478% | -2.5363% | 23 | 0 |
| BALANCED_TEST | 1.200% | 327 | 12 | -2.1075% | -2.5957% | 131 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1148 | 28 | -2.0512% | -2.5398% | 515 | 0 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 254 | 118163 | 89952 | 90 | 56 | -2.1007% | 69.801% |
| COST_AWARE | 305 | 118077 | 88713 | 113 | 69 | -2.0478% | 76.233% |
| BALANCED_TEST | 1225 | 116170 | 88713 | 539 | 327 | -2.1075% | 99.908% |
| LOW_HURDLE_CONTROL | 4640 | 106220 | 87365 | 2058 | 1148 | -2.0512% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 37 | 15 | -2.065% | -0.429% |
| V4_TAKER_STRICT | 24h | 15 | 7 | -6.815% | -4.456% |
| COST_AWARE | 4h | 46 | 21 | -2.090% | -0.133% |
| COST_AWARE | 24h | 19 | 8 | -6.072% | -3.991% |
| BALANCED_TEST | 4h | 219 | 55 | -1.482% | +0.427% |
| BALANCED_TEST | 24h | 83 | 12 | -2.678% | -0.346% |
| LOW_HURDLE_CONTROL | 4h | 640 | 101 | -2.191% | -0.066% |
| LOW_HURDLE_CONTROL | 24h | 169 | 15 | -3.106% | -0.994% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
