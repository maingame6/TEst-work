# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797529500; captured candles: 11805.
Missed fills: 121; censored exits: 51.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 61 | 6 | -1.9344% | -2.4235% | 22 | 0 |
| COST_AWARE | 2.172% | 74 | 7 | -1.9143% | -2.4035% | 26 | 0 |
| BALANCED_TEST | 1.200% | 334 | 14 | -2.0753% | -2.5637% | 138 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1131 | 28 | -2.0517% | -2.5402% | 505 | 2 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 254 | 116047 | 88380 | 90 | 61 | -1.9344% | 69.914% |
| COST_AWARE | 305 | 115961 | 87171 | 113 | 74 | -1.9143% | 76.321% |
| BALANCED_TEST | 1221 | 114061 | 87171 | 536 | 334 | -2.0753% | 99.912% |
| LOW_HURDLE_CONTROL | 4599 | 104213 | 85857 | 2034 | 1131 | -2.0517% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 41 | 16 | -2.262% | -0.645% |
| V4_TAKER_STRICT | 24h | 19 | 7 | -7.079% | -5.054% |
| COST_AWARE | 4h | 50 | 22 | -2.232% | -0.303% |
| COST_AWARE | 24h | 23 | 9 | -6.246% | -4.250% |
| BALANCED_TEST | 4h | 220 | 55 | -1.525% | +0.343% |
| BALANCED_TEST | 24h | 81 | 12 | -3.042% | -0.676% |
| LOW_HURDLE_CONTROL | 4h | 622 | 99 | -2.163% | -0.033% |
| LOW_HURDLE_CONTROL | 24h | 160 | 14 | -3.311% | -0.933% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
