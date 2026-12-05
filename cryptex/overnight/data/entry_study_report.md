# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796493900; captured candles: 8640.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 66 | 6 | -1.9014% | -2.3907% | 25 | 0 |
| COST_AWARE | 2.172% | 81 | 7 | -1.9412% | -2.4303% | 28 | 0 |
| BALANCED_TEST | 1.200% | 306 | 12 | -2.0897% | -2.5781% | 119 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1147 | 27 | -2.0644% | -2.5528% | 491 | 1 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 220 | 86508 | 66018 | 72 | 66 | -1.9014% | 72.103% |
| COST_AWARE | 260 | 86436 | 65103 | 90 | 81 | -1.9412% | 79.785% |
| BALANCED_TEST | 897 | 84963 | 65103 | 381 | 306 | -2.0897% | 99.848% |
| LOW_HURDLE_CONTROL | 3229 | 77915 | 64101 | 1440 | 1147 | -2.0644% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 41 | 15 | -1.630% | +0.026% |
| V4_TAKER_STRICT | 24h | 17 | 6 | -5.981% | -3.564% |
| COST_AWARE | 4h | 47 | 18 | -1.423% | +0.334% |
| COST_AWARE | 24h | 20 | 7 | -5.317% | -2.997% |
| BALANCED_TEST | 4h | 188 | 46 | -1.393% | +0.468% |
| BALANCED_TEST | 24h | 71 | 11 | -2.954% | -0.695% |
| LOW_HURDLE_CONTROL | 4h | 560 | 92 | -2.483% | -0.288% |
| LOW_HURDLE_CONTROL | 24h | 157 | 14 | -4.113% | -1.746% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
