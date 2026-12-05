# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796471100; captured candles: 8564.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 58 | 4 | -1.9650% | -2.4539% | 22 | 0 |
| COST_AWARE | 2.172% | 72 | 4 | -2.0428% | -2.5314% | 25 | 0 |
| BALANCED_TEST | 1.200% | 297 | 9 | -2.1260% | -2.6141% | 114 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1173 | 20 | -2.0831% | -2.5715% | 501 | 1 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 188 | 85298 | 65142 | 64 | 58 | -1.9650% | 68.606% |
| COST_AWARE | 226 | 85234 | 64244 | 81 | 72 | -2.0428% | 77.559% |
| BALANCED_TEST | 825 | 83919 | 64244 | 364 | 297 | -2.1260% | 99.835% |
| LOW_HURDLE_CONTROL | 3114 | 77076 | 63261 | 1413 | 1173 | -2.0831% | 100.000% |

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
| BALANCED_TEST | 4h | 188 | 47 | -1.496% | +0.380% |
| BALANCED_TEST | 24h | 69 | 11 | -2.954% | -0.695% |
| LOW_HURDLE_CONTROL | 4h | 573 | 96 | -2.425% | -0.234% |
| LOW_HURDLE_CONTROL | 24h | 154 | 14 | -4.113% | -1.746% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
