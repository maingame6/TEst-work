# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796985600; captured candles: 10203.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 65 | 6 | -1.9409% | -2.4300% | 23 | 0 |
| COST_AWARE | 2.172% | 77 | 7 | -1.8837% | -2.3731% | 28 | 0 |
| BALANCED_TEST | 1.200% | 329 | 14 | -2.0369% | -2.5255% | 138 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1129 | 33 | -2.0159% | -2.5046% | 512 | 1 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 245 | 102583 | 78199 | 86 | 65 | -1.9409% | 72.294% |
| COST_AWARE | 293 | 102503 | 77137 | 106 | 77 | -1.8837% | 77.109% |
| BALANCED_TEST | 1116 | 100735 | 77137 | 478 | 329 | -2.0369% | 99.888% |
| LOW_HURDLE_CONTROL | 4110 | 91867 | 75956 | 1786 | 1129 | -2.0159% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 46 | 16 | -2.224% | -0.580% |
| V4_TAKER_STRICT | 24h | 24 | 7 | -5.805% | -3.609% |
| COST_AWARE | 4h | 54 | 21 | -1.941% | -0.112% |
| COST_AWARE | 24h | 30 | 10 | -4.974% | -2.816% |
| BALANCED_TEST | 4h | 225 | 52 | -1.617% | +0.294% |
| BALANCED_TEST | 24h | 98 | 13 | -2.794% | -0.465% |
| LOW_HURDLE_CONTROL | 4h | 632 | 97 | -2.330% | -0.182% |
| LOW_HURDLE_CONTROL | 24h | 185 | 16 | -3.743% | -1.356% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
