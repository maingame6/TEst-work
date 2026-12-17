# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797520200; captured candles: 11774.
Missed fills: 121; censored exits: 51.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 61 | 6 | -1.9177% | -2.4069% | 22 | 1 |
| COST_AWARE | 2.172% | 74 | 7 | -1.9005% | -2.3898% | 26 | 1 |
| BALANCED_TEST | 1.200% | 328 | 14 | -2.0641% | -2.5526% | 138 | 5 |
| LOW_HURDLE_CONTROL | 0.500% | 1137 | 28 | -2.0432% | -2.5318% | 516 | 5 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 254 | 115668 | 88085 | 90 | 61 | -1.9177% | 69.596% |
| COST_AWARE | 305 | 115582 | 86880 | 113 | 74 | -1.9005% | 76.071% |
| BALANCED_TEST | 1217 | 113688 | 86880 | 532 | 328 | -2.0641% | 99.896% |
| LOW_HURDLE_CONTROL | 4573 | 103905 | 85571 | 2024 | 1137 | -2.0432% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 41 | 16 | -2.126% | -0.600% |
| V4_TAKER_STRICT | 24h | 20 | 7 | -6.698% | -4.546% |
| COST_AWARE | 4h | 50 | 22 | -2.133% | -0.271% |
| COST_AWARE | 24h | 24 | 9 | -5.950% | -3.854% |
| BALANCED_TEST | 4h | 222 | 57 | -1.574% | +0.323% |
| BALANCED_TEST | 24h | 82 | 13 | -3.509% | -1.197% |
| LOW_HURDLE_CONTROL | 4h | 632 | 102 | -2.145% | -0.037% |
| LOW_HURDLE_CONTROL | 24h | 163 | 15 | -3.612% | -1.400% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
