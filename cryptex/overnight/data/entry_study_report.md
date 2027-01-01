# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1798806000; captured candles: 14241.
Missed fills: 134; censored exits: 56.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 60 | 4 | -2.1485% | -2.6366% | 20 | 0 |
| COST_AWARE | 2.172% | 77 | 5 | -2.0987% | -2.5870% | 27 | 0 |
| BALANCED_TEST | 1.200% | 342 | 15 | -2.1037% | -2.5920% | 133 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1121 | 26 | -2.0431% | -2.5317% | 502 | 1 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 264 | 136739 | 104129 | 98 | 60 | -2.1485% | 73.059% |
| COST_AWARE | 320 | 136648 | 102680 | 126 | 77 | -2.0987% | 80.646% |
| BALANCED_TEST | 1345 | 134578 | 102680 | 598 | 342 | -2.1037% | 99.932% |
| LOW_HURDLE_CONTROL | 5231 | 123487 | 101154 | 2346 | 1121 | -2.0431% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 41 | 17 | -1.918% | -0.194% |
| V4_TAKER_STRICT | 24h | 19 | 7 | -5.791% | -3.301% |
| COST_AWARE | 4h | 54 | 22 | -1.989% | +0.017% |
| COST_AWARE | 24h | 26 | 8 | -5.407% | -3.025% |
| BALANCED_TEST | 4h | 218 | 54 | -1.759% | +0.129% |
| BALANCED_TEST | 24h | 81 | 12 | -3.233% | -1.705% |
| LOW_HURDLE_CONTROL | 4h | 599 | 94 | -1.943% | +0.122% |
| LOW_HURDLE_CONTROL | 24h | 157 | 13 | -3.247% | -1.102% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
