# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1798663200; captured candles: 13765.
Missed fills: 134; censored exits: 56.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 61 | 4 | -2.0868% | -2.5752% | 22 | 0 |
| COST_AWARE | 2.172% | 75 | 5 | -2.0333% | -2.5219% | 28 | 0 |
| BALANCED_TEST | 1.200% | 341 | 15 | -2.1048% | -2.5931% | 132 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1123 | 27 | -2.0507% | -2.5393% | 492 | 0 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 262 | 132178 | 100685 | 96 | 61 | -2.0868% | 72.612% |
| COST_AWARE | 315 | 132090 | 99291 | 121 | 75 | -2.0333% | 78.777% |
| BALANCED_TEST | 1301 | 130083 | 99291 | 579 | 341 | -2.1048% | 99.932% |
| LOW_HURDLE_CONTROL | 5027 | 119327 | 97817 | 2268 | 1123 | -2.0507% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 41 | 17 | -2.090% | -0.502% |
| V4_TAKER_STRICT | 24h | 17 | 7 | -6.632% | -4.488% |
| COST_AWARE | 4h | 51 | 22 | -2.083% | -0.205% |
| COST_AWARE | 24h | 21 | 8 | -6.078% | -4.063% |
| BALANCED_TEST | 4h | 219 | 55 | -1.661% | +0.148% |
| BALANCED_TEST | 24h | 76 | 11 | -3.805% | -2.064% |
| LOW_HURDLE_CONTROL | 4h | 601 | 96 | -2.003% | +0.061% |
| LOW_HURDLE_CONTROL | 24h | 147 | 14 | -3.516% | -1.383% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
