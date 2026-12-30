# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1798674300; captured candles: 13802.
Missed fills: 134; censored exits: 56.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 60 | 4 | -2.1111% | -2.5994% | 21 | 0 |
| COST_AWARE | 2.172% | 76 | 5 | -2.0704% | -2.5588% | 27 | 0 |
| BALANCED_TEST | 1.200% | 342 | 14 | -2.1204% | -2.6086% | 130 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1122 | 27 | -2.0560% | -2.5445% | 490 | 1 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 262 | 132556 | 100971 | 96 | 60 | -2.1111% | 72.439% |
| COST_AWARE | 317 | 132466 | 99572 | 123 | 76 | -2.0704% | 79.795% |
| BALANCED_TEST | 1319 | 130433 | 99572 | 585 | 342 | -2.1204% | 99.936% |
| LOW_HURDLE_CONTROL | 5070 | 119627 | 98094 | 2283 | 1122 | -2.0560% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 40 | 17 | -2.264% | -0.700% |
| V4_TAKER_STRICT | 24h | 16 | 7 | -7.368% | -5.282% |
| COST_AWARE | 4h | 50 | 22 | -2.256% | -0.374% |
| COST_AWARE | 24h | 20 | 8 | -6.788% | -4.758% |
| BALANCED_TEST | 4h | 214 | 55 | -1.756% | +0.072% |
| BALANCED_TEST | 24h | 72 | 11 | -3.741% | -1.798% |
| LOW_HURDLE_CONTROL | 4h | 597 | 96 | -1.965% | +0.103% |
| LOW_HURDLE_CONTROL | 24h | 148 | 14 | -3.610% | -1.472% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
