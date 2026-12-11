# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796976600; captured candles: 10173.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 66 | 6 | -1.9481% | -2.4371% | 23 | 0 |
| COST_AWARE | 2.172% | 77 | 7 | -1.8837% | -2.3731% | 28 | 0 |
| BALANCED_TEST | 1.200% | 330 | 14 | -2.0341% | -2.5227% | 139 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1127 | 33 | -2.0134% | -2.5021% | 514 | 0 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 245 | 102271 | 77942 | 86 | 66 | -1.9481% | 72.963% |
| COST_AWARE | 293 | 102191 | 76882 | 106 | 77 | -1.8837% | 77.109% |
| BALANCED_TEST | 1115 | 100425 | 76882 | 477 | 330 | -2.0341% | 99.890% |
| LOW_HURDLE_CONTROL | 4099 | 91601 | 75704 | 1776 | 1127 | -2.0134% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 46 | 16 | -2.027% | -0.369% |
| V4_TAKER_STRICT | 24h | 25 | 8 | -5.384% | -3.161% |
| COST_AWARE | 4h | 53 | 20 | -1.886% | -0.106% |
| COST_AWARE | 24h | 30 | 10 | -4.974% | -2.816% |
| BALANCED_TEST | 4h | 224 | 52 | -1.519% | +0.377% |
| BALANCED_TEST | 24h | 99 | 13 | -2.591% | -0.326% |
| LOW_HURDLE_CONTROL | 4h | 635 | 98 | -2.298% | -0.144% |
| LOW_HURDLE_CONTROL | 24h | 190 | 16 | -3.705% | -1.365% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
