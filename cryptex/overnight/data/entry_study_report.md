# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797649200; captured candles: 12174.
Missed fills: 121; censored exits: 52.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 60 | 4 | -2.0685% | -2.5570% | 22 | 0 |
| COST_AWARE | 2.172% | 75 | 5 | -2.0209% | -2.5096% | 28 | 0 |
| BALANCED_TEST | 1.200% | 339 | 13 | -2.1054% | -2.5937% | 135 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1126 | 26 | -2.0370% | -2.5256% | 516 | 2 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 259 | 119641 | 91091 | 94 | 60 | -2.0685% | 71.711% |
| COST_AWARE | 312 | 119553 | 89841 | 119 | 75 | -2.0209% | 78.573% |
| BALANCED_TEST | 1256 | 117605 | 89841 | 553 | 339 | -2.1054% | 99.928% |
| LOW_HURDLE_CONTROL | 4775 | 107410 | 88479 | 2105 | 1126 | -2.0370% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 39 | 16 | -1.904% | -0.313% |
| V4_TAKER_STRICT | 24h | 16 | 7 | -6.815% | -4.456% |
| COST_AWARE | 4h | 49 | 22 | -1.972% | -0.062% |
| COST_AWARE | 24h | 20 | 9 | -5.751% | -3.542% |
| BALANCED_TEST | 4h | 223 | 55 | -1.469% | +0.469% |
| BALANCED_TEST | 24h | 84 | 12 | -2.678% | -0.346% |
| LOW_HURDLE_CONTROL | 4h | 607 | 99 | -2.048% | +0.064% |
| LOW_HURDLE_CONTROL | 24h | 161 | 14 | -2.841% | -0.582% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
