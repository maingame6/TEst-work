# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796990700; captured candles: 10220.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 65 | 6 | -1.9409% | -2.4300% | 23 | 0 |
| COST_AWARE | 2.172% | 76 | 7 | -1.8767% | -2.3661% | 28 | 0 |
| BALANCED_TEST | 1.200% | 328 | 14 | -2.0366% | -2.5252% | 138 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1131 | 33 | -2.0163% | -2.5050% | 512 | 0 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 245 | 102700 | 78291 | 86 | 65 | -1.9409% | 72.294% |
| COST_AWARE | 293 | 102620 | 77229 | 106 | 76 | -1.8767% | 76.543% |
| BALANCED_TEST | 1117 | 100850 | 77229 | 479 | 328 | -2.0366% | 99.886% |
| LOW_HURDLE_CONTROL | 4114 | 91971 | 76048 | 1790 | 1131 | -2.0163% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 46 | 16 | -2.224% | -0.580% |
| V4_TAKER_STRICT | 24h | 24 | 7 | -5.805% | -3.609% |
| COST_AWARE | 4h | 53 | 20 | -2.043% | -0.243% |
| COST_AWARE | 24h | 29 | 9 | -5.255% | -3.126% |
| BALANCED_TEST | 4h | 223 | 52 | -1.625% | +0.280% |
| BALANCED_TEST | 24h | 97 | 14 | -3.202% | -0.875% |
| LOW_HURDLE_CONTROL | 4h | 632 | 97 | -2.330% | -0.182% |
| LOW_HURDLE_CONTROL | 24h | 187 | 16 | -3.743% | -1.356% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
