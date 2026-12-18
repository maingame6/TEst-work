# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797619800; captured candles: 12106.
Missed fills: 121; censored exits: 51.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 58 | 4 | -2.0708% | -2.5592% | 21 | 0 |
| COST_AWARE | 2.172% | 72 | 5 | -2.0230% | -2.5117% | 26 | 0 |
| BALANCED_TEST | 1.200% | 334 | 12 | -2.1164% | -2.6046% | 133 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1136 | 26 | -2.0446% | -2.5332% | 519 | 2 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 256 | 118829 | 90457 | 92 | 58 | -2.0708% | 70.542% |
| COST_AWARE | 308 | 118742 | 89217 | 116 | 72 | -2.0230% | 77.255% |
| BALANCED_TEST | 1244 | 116816 | 89217 | 546 | 334 | -2.1164% | 99.923% |
| LOW_HURDLE_CONTROL | 4714 | 106736 | 87860 | 2082 | 1136 | -2.0446% | 100.000% |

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
| BALANCED_TEST | 4h | 224 | 56 | -1.467% | +0.455% |
| BALANCED_TEST | 24h | 84 | 12 | -2.678% | -0.346% |
| LOW_HURDLE_CONTROL | 4h | 624 | 100 | -2.120% | +0.004% |
| LOW_HURDLE_CONTROL | 24h | 161 | 14 | -2.841% | -0.582% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
