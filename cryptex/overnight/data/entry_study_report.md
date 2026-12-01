# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796093700; captured candles: 7309.
Missed fills: 120; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 32 | 2 | -1.9156% | -2.4048% | 13 | 0 |
| COST_AWARE | 2.172% | 40 | 2 | -2.0523% | -2.5408% | 14 | 0 |
| BALANCED_TEST | 1.200% | 206 | 5 | -2.1377% | -2.6258% | 82 | 3 |
| LOW_HURDLE_CONTROL | 0.500% | 1028 | 12 | -2.0952% | -2.5835% | 449 | 3 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 123 | 70094 | 53507 | 36 | 31 | -1.8927% | 46.274% |
| COST_AWARE | 145 | 70064 | 52759 | 47 | 39 | -2.0376% | 56.503% |
| BALANCED_TEST | 534 | 69326 | 52759 | 242 | 184 | -2.0958% | 98.845% |
| LOW_HURDLE_CONTROL | 2375 | 64026 | 51954 | 1141 | 939 | -2.0789% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 19 | 9 | -2.248% | +0.191% |
| V4_TAKER_STRICT | 24h | 13 | 4 | -3.038% | -0.457% |
| COST_AWARE | 4h | 22 | 10 | -1.956% | +0.203% |
| COST_AWARE | 24h | 15 | 5 | -2.802% | -0.286% |
| BALANCED_TEST | 4h | 127 | 36 | -1.575% | +0.446% |
| BALANCED_TEST | 24h | 53 | 8 | -2.464% | -0.627% |
| LOW_HURDLE_CONTROL | 4h | 463 | 77 | -2.231% | -0.048% |
| LOW_HURDLE_CONTROL | 24h | 126 | 11 | -2.664% | -0.403% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
