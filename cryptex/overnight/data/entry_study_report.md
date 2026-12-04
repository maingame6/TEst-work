# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796348700; captured candles: 8156.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 50 | 3 | -1.9059% | -2.3952% | 21 | 0 |
| COST_AWARE | 2.172% | 61 | 3 | -1.9985% | -2.4873% | 24 | 0 |
| BALANCED_TEST | 1.200% | 270 | 7 | -2.1026% | -2.5908% | 111 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1178 | 17 | -2.0772% | -2.5655% | 515 | 0 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 171 | 79315 | 60590 | 54 | 49 | -1.8912% | 61.929% |
| COST_AWARE | 203 | 79268 | 59763 | 68 | 60 | -1.9880% | 70.942% |
| BALANCED_TEST | 706 | 78216 | 59763 | 303 | 248 | -2.0684% | 99.682% |
| LOW_HURDLE_CONTROL | 2787 | 72156 | 58861 | 1290 | 1089 | -2.0615% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 31 | 13 | -1.976% | +0.099% |
| V4_TAKER_STRICT | 24h | 15 | 5 | -3.550% | -1.360% |
| COST_AWARE | 4h | 35 | 15 | -1.653% | +0.440% |
| COST_AWARE | 24h | 17 | 6 | -3.180% | -1.065% |
| BALANCED_TEST | 4h | 164 | 44 | -1.457% | +0.523% |
| BALANCED_TEST | 24h | 62 | 10 | -1.650% | +0.489% |
| LOW_HURDLE_CONTROL | 4h | 546 | 91 | -2.209% | -0.038% |
| LOW_HURDLE_CONTROL | 24h | 150 | 13 | -2.557% | -0.295% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
