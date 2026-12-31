# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1798749000; captured candles: 14051.
Missed fills: 134; censored exits: 56.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 61 | 4 | -2.1247% | -2.6128% | 21 | 0 |
| COST_AWARE | 2.172% | 78 | 5 | -2.0807% | -2.5691% | 28 | 0 |
| BALANCED_TEST | 1.200% | 344 | 16 | -2.0964% | -2.5847% | 132 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1117 | 27 | -2.0458% | -2.5343% | 495 | 1 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 264 | 135244 | 102950 | 98 | 61 | -2.1247% | 73.246% |
| COST_AWARE | 320 | 135153 | 101517 | 126 | 78 | -2.0807% | 80.780% |
| BALANCED_TEST | 1342 | 133088 | 101517 | 596 | 344 | -2.0964% | 99.933% |
| LOW_HURDLE_CONTROL | 5192 | 122077 | 100010 | 2325 | 1117 | -2.0458% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 42 | 18 | -2.120% | -0.454% |
| V4_TAKER_STRICT | 24h | 17 | 7 | -5.791% | -3.301% |
| COST_AWARE | 4h | 55 | 23 | -2.144% | -0.195% |
| COST_AWARE | 24h | 21 | 8 | -5.407% | -3.025% |
| BALANCED_TEST | 4h | 220 | 56 | -1.802% | +0.016% |
| BALANCED_TEST | 24h | 75 | 11 | -2.669% | -1.058% |
| LOW_HURDLE_CONTROL | 4h | 598 | 94 | -1.944% | +0.127% |
| LOW_HURDLE_CONTROL | 24h | 148 | 13 | -3.247% | -1.102% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
