# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796336700; captured candles: 8118.
Missed fills: 120; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 50 | 3 | -1.9059% | -2.3952% | 21 | 0 |
| COST_AWARE | 2.172% | 61 | 3 | -1.9985% | -2.4873% | 24 | 0 |
| BALANCED_TEST | 1.200% | 264 | 7 | -2.0945% | -2.5828% | 109 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1165 | 17 | -2.0713% | -2.5597% | 514 | 3 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 171 | 78821 | 60223 | 54 | 49 | -1.8912% | 61.929% |
| COST_AWARE | 203 | 78774 | 59398 | 68 | 60 | -1.9880% | 70.942% |
| BALANCED_TEST | 699 | 77732 | 59398 | 297 | 242 | -2.0587% | 99.631% |
| LOW_HURDLE_CONTROL | 2760 | 71726 | 58501 | 1280 | 1076 | -2.0550% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 26 | 12 | -2.065% | +0.005% |
| V4_TAKER_STRICT | 24h | 15 | 5 | -3.550% | -1.360% |
| COST_AWARE | 4h | 30 | 14 | -1.884% | +0.136% |
| COST_AWARE | 24h | 17 | 6 | -3.180% | -1.065% |
| BALANCED_TEST | 4h | 159 | 43 | -1.540% | +0.423% |
| BALANCED_TEST | 24h | 62 | 10 | -1.650% | +0.489% |
| LOW_HURDLE_CONTROL | 4h | 537 | 90 | -2.217% | -0.041% |
| LOW_HURDLE_CONTROL | 24h | 150 | 13 | -2.557% | -0.295% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
