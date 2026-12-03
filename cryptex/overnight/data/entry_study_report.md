# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796332200; captured candles: 8103.
Missed fills: 120; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 45 | 3 | -1.8158% | -2.3055% | 20 | 0 |
| COST_AWARE | 2.172% | 56 | 3 | -1.9343% | -2.4234% | 23 | 0 |
| BALANCED_TEST | 1.200% | 259 | 7 | -2.0715% | -2.5600% | 109 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1155 | 14 | -2.0811% | -2.5694% | 509 | 5 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 149 | 78579 | 60021 | 49 | 44 | -1.7973% | 56.305% |
| COST_AWARE | 178 | 78536 | 59199 | 63 | 55 | -1.9217% | 66.649% |
| BALANCED_TEST | 658 | 77514 | 59199 | 292 | 237 | -2.0329% | 99.564% |
| LOW_HURDLE_CONTROL | 2709 | 71552 | 58303 | 1270 | 1066 | -2.0655% | 100.000% |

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
