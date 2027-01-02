# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1798878300; captured candles: 14391.
Missed fills: 134; censored exits: 57.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 60 | 4 | -2.1485% | -2.6366% | 20 | 0 |
| COST_AWARE | 2.172% | 76 | 5 | -2.0991% | -2.5873% | 26 | 0 |
| BALANCED_TEST | 1.200% | 338 | 15 | -2.0967% | -2.5850% | 131 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1126 | 26 | -2.0490% | -2.5376% | 501 | 1 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 264 | 138166 | 105197 | 98 | 60 | -2.1485% | 73.059% |
| COST_AWARE | 320 | 138075 | 103734 | 126 | 76 | -2.0991% | 80.237% |
| BALANCED_TEST | 1347 | 135999 | 103734 | 600 | 338 | -2.0967% | 99.924% |
| LOW_HURDLE_CONTROL | 5254 | 124834 | 102191 | 2363 | 1126 | -2.0490% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 41 | 17 | -1.918% | -0.194% |
| V4_TAKER_STRICT | 24h | 19 | 7 | -5.791% | -3.301% |
| COST_AWARE | 4h | 53 | 21 | -2.066% | -0.214% |
| COST_AWARE | 24h | 26 | 8 | -5.407% | -3.025% |
| BALANCED_TEST | 4h | 216 | 55 | -1.820% | +0.025% |
| BALANCED_TEST | 24h | 82 | 12 | -3.233% | -1.705% |
| LOW_HURDLE_CONTROL | 4h | 605 | 95 | -1.934% | +0.135% |
| LOW_HURDLE_CONTROL | 24h | 163 | 14 | -2.953% | -0.830% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
