# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797606900; captured candles: 12063.
Missed fills: 121; censored exits: 51.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 56 | 4 | -2.1007% | -2.5890% | 19 | 2 |
| COST_AWARE | 2.172% | 69 | 5 | -2.0478% | -2.5363% | 23 | 3 |
| BALANCED_TEST | 1.200% | 332 | 12 | -2.1198% | -2.6080% | 131 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1143 | 26 | -2.0551% | -2.5436% | 514 | 0 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 256 | 118330 | 90065 | 92 | 56 | -2.1007% | 69.801% |
| COST_AWARE | 308 | 118243 | 88826 | 116 | 69 | -2.0478% | 76.233% |
| BALANCED_TEST | 1242 | 116319 | 88826 | 544 | 332 | -2.1198% | 99.921% |
| LOW_HURDLE_CONTROL | 4670 | 106346 | 87474 | 2063 | 1143 | -2.0551% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 37 | 15 | -2.065% | -0.429% |
| V4_TAKER_STRICT | 24h | 16 | 7 | -6.815% | -4.456% |
| COST_AWARE | 4h | 46 | 21 | -2.090% | -0.133% |
| COST_AWARE | 24h | 20 | 9 | -5.751% | -3.542% |
| BALANCED_TEST | 4h | 219 | 55 | -1.482% | +0.427% |
| BALANCED_TEST | 24h | 84 | 12 | -2.678% | -0.346% |
| LOW_HURDLE_CONTROL | 4h | 637 | 102 | -2.171% | -0.030% |
| LOW_HURDLE_CONTROL | 24h | 167 | 15 | -3.151% | -0.854% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
