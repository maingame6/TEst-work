# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796245200; captured candles: 7814.
Missed fills: 120; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 34 | 2 | -1.8299% | -2.3195% | 15 | 0 |
| COST_AWARE | 2.172% | 42 | 2 | -1.9764% | -2.4653% | 16 | 0 |
| BALANCED_TEST | 1.200% | 220 | 6 | -2.1210% | -2.6092% | 88 | 1 |
| LOW_HURDLE_CONTROL | 0.500% | 1092 | 13 | -2.0992% | -2.5875% | 472 | 1 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 130 | 74656 | 57031 | 38 | 33 | -1.8057% | 46.766% |
| COST_AWARE | 152 | 74626 | 56253 | 49 | 41 | -1.9605% | 56.901% |
| BALANCED_TEST | 554 | 73865 | 56253 | 254 | 198 | -2.0802% | 99.137% |
| LOW_HURDLE_CONTROL | 2492 | 68318 | 55401 | 1203 | 1003 | -2.0842% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 21 | 10 | -2.138% | +0.119% |
| V4_TAKER_STRICT | 24h | 15 | 5 | -3.550% | -1.360% |
| COST_AWARE | 4h | 24 | 11 | -1.806% | +0.167% |
| COST_AWARE | 24h | 17 | 6 | -3.180% | -1.065% |
| BALANCED_TEST | 4h | 139 | 39 | -1.564% | +0.456% |
| BALANCED_TEST | 24h | 62 | 10 | -1.650% | +0.489% |
| LOW_HURDLE_CONTROL | 4h | 507 | 85 | -2.221% | -0.056% |
| LOW_HURDLE_CONTROL | 24h | 146 | 13 | -2.557% | -0.295% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
