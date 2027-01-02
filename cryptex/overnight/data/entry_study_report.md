# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1798894200; captured candles: 14444.
Missed fills: 134; censored exits: 57.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 60 | 4 | -2.1485% | -2.6366% | 20 | 0 |
| COST_AWARE | 2.172% | 76 | 5 | -2.0991% | -2.5873% | 26 | 0 |
| BALANCED_TEST | 1.200% | 337 | 15 | -2.0955% | -2.5838% | 131 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1127 | 26 | -2.0482% | -2.5368% | 501 | 1 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 264 | 138593 | 105533 | 98 | 60 | -2.1485% | 73.059% |
| COST_AWARE | 320 | 138502 | 104064 | 126 | 76 | -2.0991% | 80.237% |
| BALANCED_TEST | 1347 | 136426 | 104064 | 600 | 337 | -2.0955% | 99.922% |
| LOW_HURDLE_CONTROL | 5257 | 125246 | 102516 | 2366 | 1127 | -2.0482% | 100.000% |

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
| BALANCED_TEST | 4h | 215 | 54 | -1.719% | +0.163% |
| BALANCED_TEST | 24h | 82 | 12 | -3.233% | -1.705% |
| LOW_HURDLE_CONTROL | 4h | 605 | 96 | -1.876% | +0.191% |
| LOW_HURDLE_CONTROL | 24h | 163 | 14 | -2.953% | -0.830% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
