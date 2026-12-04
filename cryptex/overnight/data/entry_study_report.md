# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796426700; captured candles: 8416.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 51 | 3 | -1.9417% | -2.4307% | 21 | 2 |
| COST_AWARE | 2.172% | 63 | 3 | -2.0414% | -2.5300% | 24 | 3 |
| BALANCED_TEST | 1.200% | 294 | 7 | -2.1679% | -2.6559% | 113 | 4 |
| LOW_HURDLE_CONTROL | 0.500% | 1192 | 16 | -2.1005% | -2.5888% | 513 | 5 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 176 | 83012 | 63323 | 58 | 51 | -1.9417% | 63.348% |
| COST_AWARE | 211 | 82956 | 62446 | 75 | 63 | -2.0414% | 72.856% |
| BALANCED_TEST | 780 | 81763 | 62446 | 340 | 280 | -2.1533% | 99.843% |
| LOW_HURDLE_CONTROL | 2975 | 75344 | 61495 | 1352 | 1147 | -2.0926% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 33 | 14 | -2.131% | +0.050% |
| V4_TAKER_STRICT | 24h | 15 | 5 | -3.550% | -1.360% |
| COST_AWARE | 4h | 38 | 16 | -1.809% | +0.375% |
| COST_AWARE | 24h | 17 | 6 | -3.180% | -1.065% |
| BALANCED_TEST | 4h | 183 | 47 | -1.627% | +0.438% |
| BALANCED_TEST | 24h | 62 | 10 | -1.650% | +0.489% |
| LOW_HURDLE_CONTROL | 4h | 576 | 95 | -2.293% | -0.097% |
| LOW_HURDLE_CONTROL | 24h | 150 | 13 | -2.557% | -0.295% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
