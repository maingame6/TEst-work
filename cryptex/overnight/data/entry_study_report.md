# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796746200; captured candles: 9405.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 71 | 6 | -1.9655% | -2.4545% | 27 | 0 |
| COST_AWARE | 2.172% | 83 | 7 | -1.9197% | -2.4089% | 31 | 0 |
| BALANCED_TEST | 1.200% | 321 | 15 | -2.0221% | -2.5108% | 133 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1125 | 31 | -2.0210% | -2.5097% | 509 | 1 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 242 | 95296 | 72622 | 83 | 71 | -1.9655% | 75.810% |
| COST_AWARE | 288 | 95219 | 71623 | 102 | 83 | -1.9197% | 80.199% |
| BALANCED_TEST | 1045 | 93553 | 71623 | 448 | 321 | -2.0221% | 99.862% |
| LOW_HURDLE_CONTROL | 3822 | 85330 | 70523 | 1662 | 1125 | -2.0210% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 45 | 15 | -1.862% | -0.293% |
| V4_TAKER_STRICT | 24h | 24 | 7 | -4.848% | -2.591% |
| COST_AWARE | 4h | 51 | 18 | -1.684% | +0.014% |
| COST_AWARE | 24h | 28 | 8 | -4.408% | -2.216% |
| BALANCED_TEST | 4h | 202 | 46 | -1.466% | +0.370% |
| BALANCED_TEST | 24h | 85 | 11 | -2.356% | -0.058% |
| LOW_HURDLE_CONTROL | 4h | 562 | 86 | -2.259% | -0.110% |
| LOW_HURDLE_CONTROL | 24h | 163 | 13 | -3.204% | -0.922% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
