# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796514300; captured candles: 8696.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 67 | 6 | -1.8924% | -2.3817% | 26 | 0 |
| COST_AWARE | 2.172% | 82 | 7 | -1.9333% | -2.4224% | 29 | 0 |
| BALANCED_TEST | 1.200% | 306 | 12 | -2.0729% | -2.5613% | 121 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1145 | 27 | -2.0550% | -2.5435% | 496 | 0 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 223 | 87235 | 66568 | 73 | 67 | -1.8924% | 72.465% |
| COST_AWARE | 264 | 87162 | 65644 | 92 | 82 | -1.9333% | 80.047% |
| BALANCED_TEST | 910 | 85669 | 65644 | 389 | 306 | -2.0729% | 99.840% |
| LOW_HURDLE_CONTROL | 3286 | 78490 | 64634 | 1460 | 1145 | -2.0550% | 100.000% |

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
| BALANCED_TEST | 4h | 185 | 44 | -1.389% | +0.443% |
| BALANCED_TEST | 24h | 71 | 11 | -2.954% | -0.695% |
| LOW_HURDLE_CONTROL | 4h | 551 | 91 | -2.463% | -0.274% |
| LOW_HURDLE_CONTROL | 24h | 157 | 14 | -4.113% | -1.746% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
