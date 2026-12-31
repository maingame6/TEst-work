# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1798677900; captured candles: 13814.
Missed fills: 134; censored exits: 56.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 60 | 4 | -2.1111% | -2.5994% | 21 | 1 |
| COST_AWARE | 2.172% | 76 | 5 | -2.0704% | -2.5588% | 27 | 1 |
| BALANCED_TEST | 1.200% | 341 | 14 | -2.1222% | -2.6104% | 129 | 5 |
| LOW_HURDLE_CONTROL | 0.500% | 1123 | 27 | -2.0538% | -2.5423% | 492 | 5 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 263 | 132719 | 101062 | 97 | 60 | -2.1111% | 72.439% |
| COST_AWARE | 318 | 132629 | 99662 | 124 | 76 | -2.0704% | 79.795% |
| BALANCED_TEST | 1326 | 130587 | 99662 | 590 | 341 | -2.1222% | 99.935% |
| LOW_HURDLE_CONTROL | 5107 | 119730 | 98181 | 2289 | 1123 | -2.0538% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 41 | 18 | -2.187% | -0.543% |
| V4_TAKER_STRICT | 24h | 16 | 7 | -7.368% | -5.282% |
| COST_AWARE | 4h | 51 | 23 | -2.197% | -0.265% |
| COST_AWARE | 24h | 20 | 8 | -6.788% | -4.758% |
| BALANCED_TEST | 4h | 215 | 56 | -1.746% | +0.098% |
| BALANCED_TEST | 24h | 73 | 12 | -2.678% | -0.904% |
| LOW_HURDLE_CONTROL | 4h | 597 | 96 | -1.982% | +0.082% |
| LOW_HURDLE_CONTROL | 24h | 148 | 14 | -3.610% | -1.472% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
