# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796172900; captured candles: 7573.
Missed fills: 120; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 33 | 2 | -1.8643% | -2.3538% | 14 | 0 |
| COST_AWARE | 2.172% | 41 | 2 | -2.0077% | -2.4964% | 15 | 0 |
| BALANCED_TEST | 1.200% | 217 | 5 | -2.1367% | -2.6248% | 88 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1064 | 12 | -2.1006% | -2.5889% | 463 | 0 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 125 | 72701 | 55525 | 37 | 32 | -1.8405% | 46.394% |
| COST_AWARE | 147 | 72671 | 54760 | 48 | 40 | -1.9922% | 56.600% |
| BALANCED_TEST | 544 | 71915 | 54760 | 250 | 195 | -2.0971% | 99.088% |
| LOW_HURDLE_CONTROL | 2436 | 66465 | 53926 | 1175 | 975 | -2.0853% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 21 | 10 | -2.138% | +0.119% |
| V4_TAKER_STRICT | 24h | 13 | 4 | -3.038% | -0.457% |
| COST_AWARE | 4h | 24 | 11 | -1.806% | +0.167% |
| COST_AWARE | 24h | 15 | 5 | -2.802% | -0.286% |
| BALANCED_TEST | 4h | 138 | 38 | -1.525% | +0.462% |
| BALANCED_TEST | 24h | 55 | 9 | -1.525% | +0.456% |
| LOW_HURDLE_CONTROL | 4h | 486 | 81 | -2.218% | -0.052% |
| LOW_HURDLE_CONTROL | 24h | 139 | 12 | -2.418% | -0.187% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
