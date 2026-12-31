# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1798736400; captured candles: 14009.
Missed fills: 134; censored exits: 56.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 61 | 4 | -2.1247% | -2.6128% | 21 | 0 |
| COST_AWARE | 2.172% | 78 | 5 | -2.0807% | -2.5691% | 28 | 0 |
| BALANCED_TEST | 1.200% | 345 | 16 | -2.0969% | -2.5852% | 132 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1116 | 27 | -2.0451% | -2.5336% | 496 | 1 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 264 | 134743 | 102571 | 98 | 61 | -2.1247% | 73.246% |
| COST_AWARE | 320 | 134652 | 101141 | 126 | 78 | -2.0807% | 80.780% |
| BALANCED_TEST | 1342 | 132587 | 101141 | 596 | 345 | -2.0969% | 99.935% |
| LOW_HURDLE_CONTROL | 5184 | 121602 | 99638 | 2319 | 1116 | -2.0451% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 42 | 18 | -2.120% | -0.454% |
| V4_TAKER_STRICT | 24h | 16 | 7 | -5.791% | -3.301% |
| COST_AWARE | 4h | 55 | 23 | -2.144% | -0.195% |
| COST_AWARE | 24h | 20 | 8 | -5.407% | -3.025% |
| BALANCED_TEST | 4h | 220 | 56 | -1.802% | +0.016% |
| BALANCED_TEST | 24h | 75 | 11 | -2.669% | -1.058% |
| LOW_HURDLE_CONTROL | 4h | 599 | 95 | -1.958% | +0.119% |
| LOW_HURDLE_CONTROL | 24h | 145 | 12 | -3.591% | -1.398% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
