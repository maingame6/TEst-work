# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1798713600; captured candles: 13933.
Missed fills: 134; censored exits: 56.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 61 | 4 | -2.1247% | -2.6128% | 21 | 0 |
| COST_AWARE | 2.172% | 78 | 5 | -2.0807% | -2.5691% | 28 | 0 |
| BALANCED_TEST | 1.200% | 345 | 16 | -2.0999% | -2.5882% | 131 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1116 | 27 | -2.0455% | -2.5340% | 495 | 1 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 264 | 133884 | 101957 | 98 | 61 | -2.1247% | 73.246% |
| COST_AWARE | 320 | 133793 | 100541 | 126 | 78 | -2.0807% | 80.780% |
| BALANCED_TEST | 1341 | 131729 | 100541 | 595 | 345 | -2.0999% | 99.936% |
| LOW_HURDLE_CONTROL | 5158 | 120789 | 99049 | 2304 | 1116 | -2.0455% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 42 | 18 | -2.120% | -0.454% |
| V4_TAKER_STRICT | 24h | 15 | 6 | -6.805% | -4.408% |
| COST_AWARE | 4h | 55 | 23 | -2.144% | -0.195% |
| COST_AWARE | 24h | 19 | 7 | -6.222% | -3.934% |
| BALANCED_TEST | 4h | 220 | 56 | -1.748% | +0.088% |
| BALANCED_TEST | 24h | 75 | 12 | -2.634% | -0.933% |
| LOW_HURDLE_CONTROL | 4h | 600 | 96 | -1.946% | +0.119% |
| LOW_HURDLE_CONTROL | 24h | 146 | 13 | -3.660% | -1.472% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
