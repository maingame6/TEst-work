# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796301600; captured candles: 8001.
Missed fills: 120; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 34 | 2 | -1.8299% | -2.3195% | 15 | 0 |
| COST_AWARE | 2.172% | 43 | 2 | -1.9786% | -2.4675% | 17 | 0 |
| BALANCED_TEST | 1.200% | 230 | 6 | -2.1459% | -2.6340% | 90 | 3 |
| LOW_HURDLE_CONTROL | 0.500% | 1113 | 13 | -2.1041% | -2.5924% | 479 | 5 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 130 | 76849 | 58665 | 38 | 33 | -1.8057% | 46.766% |
| COST_AWARE | 153 | 76815 | 57870 | 50 | 42 | -1.9632% | 57.794% |
| BALANCED_TEST | 567 | 75971 | 57870 | 266 | 208 | -2.1097% | 99.327% |
| LOW_HURDLE_CONTROL | 2531 | 70302 | 56996 | 1228 | 1024 | -2.0898% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 22 | 11 | -2.449% | -0.334% |
| V4_TAKER_STRICT | 24h | 15 | 5 | -3.550% | -1.360% |
| COST_AWARE | 4h | 25 | 12 | -2.118% | -0.252% |
| COST_AWARE | 24h | 17 | 6 | -3.180% | -1.065% |
| BALANCED_TEST | 4h | 144 | 42 | -1.692% | +0.239% |
| BALANCED_TEST | 24h | 62 | 10 | -1.650% | +0.489% |
| LOW_HURDLE_CONTROL | 4h | 517 | 88 | -2.239% | -0.063% |
| LOW_HURDLE_CONTROL | 24h | 150 | 13 | -2.557% | -0.295% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
