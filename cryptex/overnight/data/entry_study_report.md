# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796562000; captured candles: 8855.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 66 | 6 | -1.8781% | -2.3674% | 26 | 5 |
| COST_AWARE | 2.172% | 80 | 7 | -1.8593% | -2.3487% | 30 | 5 |
| BALANCED_TEST | 1.200% | 311 | 12 | -2.0350% | -2.5236% | 130 | 1 |
| LOW_HURDLE_CONTROL | 0.500% | 1143 | 29 | -2.0284% | -2.5170% | 512 | 5 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 236 | 89120 | 67936 | 78 | 66 | -1.8781% | 71.661% |
| COST_AWARE | 282 | 89044 | 66996 | 97 | 80 | -1.8593% | 77.948% |
| BALANCED_TEST | 967 | 87495 | 66996 | 404 | 311 | -2.0350% | 99.837% |
| LOW_HURDLE_CONTROL | 3484 | 79992 | 65965 | 1519 | 1143 | -2.0284% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 41 | 15 | -1.520% | +0.033% |
| V4_TAKER_STRICT | 24h | 17 | 6 | -5.981% | -3.564% |
| COST_AWARE | 4h | 47 | 18 | -1.363% | +0.248% |
| COST_AWARE | 24h | 20 | 7 | -5.317% | -2.997% |
| BALANCED_TEST | 4h | 186 | 45 | -1.318% | +0.534% |
| BALANCED_TEST | 24h | 70 | 10 | -3.203% | -0.889% |
| LOW_HURDLE_CONTROL | 4h | 543 | 85 | -2.383% | -0.178% |
| LOW_HURDLE_CONTROL | 24h | 146 | 12 | -3.945% | -1.614% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
