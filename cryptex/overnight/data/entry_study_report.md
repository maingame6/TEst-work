# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796099400; captured candles: 7328.
Missed fills: 120; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 33 | 2 | -1.8643% | -2.3538% | 14 | 0 |
| COST_AWARE | 2.172% | 41 | 2 | -2.0077% | -2.4964% | 15 | 0 |
| BALANCED_TEST | 1.200% | 211 | 5 | -2.1213% | -2.6095% | 87 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1035 | 12 | -2.0926% | -2.5809% | 454 | 1 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 125 | 70304 | 53685 | 37 | 32 | -1.8405% | 46.394% |
| COST_AWARE | 147 | 70274 | 52937 | 48 | 40 | -1.9922% | 56.600% |
| BALANCED_TEST | 538 | 69532 | 52937 | 244 | 189 | -2.0786% | 98.926% |
| LOW_HURDLE_CONTROL | 2384 | 64218 | 52127 | 1147 | 946 | -2.0760% | 100.000% |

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
| LOW_HURDLE_CONTROL | 4h | 465 | 78 | -2.205% | -0.030% |
| LOW_HURDLE_CONTROL | 24h | 126 | 11 | -2.664% | -0.403% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
