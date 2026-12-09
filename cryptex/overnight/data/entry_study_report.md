# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796820000; captured candles: 9651.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 72 | 6 | -1.9796% | -2.4685% | 27 | 0 |
| COST_AWARE | 2.172% | 83 | 7 | -1.9153% | -2.4045% | 31 | 0 |
| BALANCED_TEST | 1.200% | 328 | 15 | -2.0309% | -2.5196% | 136 | 1 |
| LOW_HURDLE_CONTROL | 0.500% | 1117 | 31 | -2.0156% | -2.5043% | 515 | 5 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 243 | 97398 | 74256 | 84 | 72 | -1.9796% | 76.531% |
| COST_AWARE | 289 | 97321 | 73238 | 103 | 83 | -1.9153% | 80.124% |
| BALANCED_TEST | 1076 | 95611 | 73238 | 464 | 328 | -2.0309% | 99.884% |
| LOW_HURDLE_CONTROL | 3928 | 87203 | 72117 | 1701 | 1117 | -2.0156% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 46 | 16 | -2.027% | -0.369% |
| V4_TAKER_STRICT | 24h | 25 | 8 | -5.384% | -3.161% |
| COST_AWARE | 4h | 52 | 19 | -1.833% | -0.067% |
| COST_AWARE | 24h | 29 | 9 | -4.934% | -2.764% |
| BALANCED_TEST | 4h | 213 | 48 | -1.457% | +0.383% |
| BALANCED_TEST | 24h | 88 | 12 | -2.669% | -0.377% |
| LOW_HURDLE_CONTROL | 4h | 583 | 90 | -2.243% | -0.101% |
| LOW_HURDLE_CONTROL | 24h | 176 | 14 | -3.162% | -0.872% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
