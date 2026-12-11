# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796962800; captured candles: 10127.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 64 | 6 | -1.9544% | -2.4434% | 22 | 1 |
| COST_AWARE | 2.172% | 75 | 7 | -1.8790% | -2.3684% | 27 | 1 |
| BALANCED_TEST | 1.200% | 328 | 14 | -2.0397% | -2.5282% | 138 | 3 |
| LOW_HURDLE_CONTROL | 0.500% | 1133 | 32 | -2.0139% | -2.5026% | 521 | 5 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 244 | 101907 | 77676 | 85 | 64 | -1.9544% | 71.992% |
| COST_AWARE | 292 | 101827 | 76618 | 105 | 75 | -1.8790% | 76.135% |
| BALANCED_TEST | 1112 | 100064 | 76618 | 476 | 328 | -2.0397% | 99.887% |
| LOW_HURDLE_CONTROL | 4093 | 91255 | 75446 | 1773 | 1133 | -2.0139% | 100.000% |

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
| BALANCED_TEST | 4h | 223 | 51 | -1.505% | +0.387% |
| BALANCED_TEST | 24h | 99 | 13 | -2.591% | -0.326% |
| LOW_HURDLE_CONTROL | 4h | 630 | 97 | -2.246% | -0.094% |
| LOW_HURDLE_CONTROL | 24h | 191 | 15 | -3.218% | -0.908% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
