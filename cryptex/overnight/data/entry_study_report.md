# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796128800; captured candles: 7426.
Missed fills: 120; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 33 | 2 | -1.8643% | -2.3538% | 14 | 0 |
| COST_AWARE | 2.172% | 41 | 2 | -2.0077% | -2.4964% | 15 | 0 |
| BALANCED_TEST | 1.200% | 211 | 5 | -2.1213% | -2.6095% | 87 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1044 | 12 | -2.0943% | -2.5826% | 456 | 0 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 125 | 71094 | 54309 | 37 | 32 | -1.8405% | 46.394% |
| COST_AWARE | 147 | 71064 | 53555 | 48 | 40 | -1.9922% | 56.600% |
| BALANCED_TEST | 538 | 70321 | 53555 | 244 | 189 | -2.0786% | 98.926% |
| LOW_HURDLE_CONTROL | 2393 | 64988 | 52738 | 1154 | 955 | -2.0781% | 100.000% |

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
| BALANCED_TEST | 4h | 133 | 37 | -1.502% | +0.442% |
| BALANCED_TEST | 24h | 53 | 8 | -2.464% | -0.627% |
| LOW_HURDLE_CONTROL | 4h | 472 | 79 | -2.213% | -0.041% |
| LOW_HURDLE_CONTROL | 24h | 127 | 12 | -2.418% | -0.187% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
