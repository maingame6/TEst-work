# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796967000; captured candles: 10141.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 65 | 6 | -1.9581% | -2.4471% | 22 | 0 |
| COST_AWARE | 2.172% | 76 | 7 | -1.8914% | -2.3808% | 27 | 0 |
| BALANCED_TEST | 1.200% | 329 | 14 | -2.0313% | -2.5199% | 139 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1130 | 32 | -2.0134% | -2.5022% | 520 | 0 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 244 | 102016 | 77767 | 85 | 65 | -1.9581% | 72.607% |
| COST_AWARE | 292 | 101936 | 76708 | 105 | 76 | -1.8914% | 76.808% |
| BALANCED_TEST | 1112 | 100173 | 76708 | 476 | 329 | -2.0313% | 99.886% |
| LOW_HURDLE_CONTROL | 4093 | 91360 | 75535 | 1773 | 1130 | -2.0134% | 100.000% |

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
| LOW_HURDLE_CONTROL | 4h | 635 | 97 | -2.246% | -0.094% |
| LOW_HURDLE_CONTROL | 24h | 191 | 15 | -3.218% | -0.908% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
