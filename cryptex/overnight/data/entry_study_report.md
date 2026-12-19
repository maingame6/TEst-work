# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797699000; captured candles: 12340.
Missed fills: 121; censored exits: 52.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 60 | 4 | -2.0685% | -2.5570% | 22 | 0 |
| COST_AWARE | 2.172% | 75 | 5 | -2.0209% | -2.5096% | 28 | 0 |
| BALANCED_TEST | 1.200% | 334 | 13 | -2.1172% | -2.6054% | 130 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1131 | 26 | -2.0455% | -2.5341% | 509 | 0 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 259 | 121226 | 92301 | 94 | 60 | -2.0685% | 71.711% |
| COST_AWARE | 312 | 121138 | 91029 | 119 | 75 | -2.0209% | 78.573% |
| BALANCED_TEST | 1257 | 119189 | 91029 | 554 | 334 | -2.1172% | 99.923% |
| LOW_HURDLE_CONTROL | 4800 | 108938 | 89655 | 2127 | 1131 | -2.0455% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 41 | 17 | -1.965% | -0.387% |
| V4_TAKER_STRICT | 24h | 16 | 7 | -6.815% | -4.456% |
| COST_AWARE | 4h | 52 | 23 | -2.014% | -0.127% |
| COST_AWARE | 24h | 20 | 9 | -5.751% | -3.542% |
| BALANCED_TEST | 4h | 224 | 55 | -1.483% | +0.394% |
| BALANCED_TEST | 24h | 79 | 11 | -2.629% | -0.157% |
| LOW_HURDLE_CONTROL | 4h | 617 | 98 | -2.049% | +0.058% |
| LOW_HURDLE_CONTROL | 24h | 154 | 13 | -3.312% | -1.075% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
