# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1798678500; captured candles: 13816.
Missed fills: 134; censored exits: 56.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 59 | 4 | -2.1431% | -2.6312% | 20 | 1 |
| COST_AWARE | 2.172% | 75 | 5 | -2.0950% | -2.5833% | 26 | 1 |
| BALANCED_TEST | 1.200% | 340 | 14 | -2.1278% | -2.6159% | 128 | 5 |
| LOW_HURDLE_CONTROL | 0.500% | 1126 | 27 | -2.0531% | -2.5417% | 495 | 2 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 263 | 132753 | 101082 | 97 | 59 | -2.1431% | 72.378% |
| COST_AWARE | 318 | 132663 | 99682 | 124 | 75 | -2.0950% | 79.750% |
| BALANCED_TEST | 1328 | 130618 | 99682 | 590 | 340 | -2.1278% | 99.935% |
| LOW_HURDLE_CONTROL | 5120 | 119743 | 98201 | 2293 | 1126 | -2.0531% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 40 | 17 | -2.074% | -0.346% |
| V4_TAKER_STRICT | 24h | 15 | 6 | -6.805% | -4.408% |
| COST_AWARE | 4h | 50 | 22 | -2.110% | -0.100% |
| COST_AWARE | 24h | 19 | 7 | -6.222% | -3.934% |
| BALANCED_TEST | 4h | 214 | 55 | -1.703% | +0.171% |
| BALANCED_TEST | 24h | 73 | 12 | -2.678% | -0.904% |
| LOW_HURDLE_CONTROL | 4h | 597 | 96 | -1.982% | +0.082% |
| LOW_HURDLE_CONTROL | 24h | 148 | 14 | -3.610% | -1.472% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
