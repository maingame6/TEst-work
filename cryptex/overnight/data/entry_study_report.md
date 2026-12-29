# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1798572600; captured candles: 13463.
Missed fills: 134; censored exits: 56.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 59 | 4 | -2.0549% | -2.5434% | 22 | 0 |
| COST_AWARE | 2.172% | 73 | 5 | -2.0060% | -2.4948% | 28 | 0 |
| BALANCED_TEST | 1.200% | 335 | 14 | -2.1170% | -2.6052% | 130 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1133 | 26 | -2.0536% | -2.5421% | 499 | 1 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 259 | 129606 | 98724 | 94 | 59 | -2.0549% | 70.875% |
| COST_AWARE | 312 | 129518 | 97369 | 119 | 73 | -2.0060% | 77.431% |
| BALANCED_TEST | 1280 | 127536 | 97369 | 566 | 335 | -2.1170% | 99.925% |
| LOW_HURDLE_CONTROL | 4942 | 116953 | 95923 | 2230 | 1133 | -2.0536% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 40 | 16 | -1.937% | -0.440% |
| V4_TAKER_STRICT | 24h | 17 | 7 | -6.632% | -4.488% |
| COST_AWARE | 4h | 50 | 21 | -1.966% | -0.144% |
| COST_AWARE | 24h | 21 | 8 | -6.078% | -4.063% |
| BALANCED_TEST | 4h | 216 | 55 | -1.542% | +0.330% |
| BALANCED_TEST | 24h | 79 | 12 | -3.681% | -1.933% |
| LOW_HURDLE_CONTROL | 4h | 604 | 97 | -2.015% | +0.081% |
| LOW_HURDLE_CONTROL | 24h | 156 | 13 | -3.431% | -1.250% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
