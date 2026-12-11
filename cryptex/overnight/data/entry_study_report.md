# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796982600; captured candles: 10193.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 66 | 6 | -1.9481% | -2.4371% | 23 | 0 |
| COST_AWARE | 2.172% | 77 | 7 | -1.8837% | -2.3731% | 28 | 0 |
| BALANCED_TEST | 1.200% | 330 | 14 | -2.0376% | -2.5262% | 138 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1127 | 33 | -2.0162% | -2.5049% | 511 | 1 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 245 | 102498 | 78136 | 86 | 66 | -1.9481% | 72.963% |
| COST_AWARE | 293 | 102418 | 77074 | 106 | 77 | -1.8837% | 77.109% |
| BALANCED_TEST | 1116 | 100650 | 77074 | 478 | 330 | -2.0376% | 99.891% |
| LOW_HURDLE_CONTROL | 4107 | 91790 | 75896 | 1783 | 1127 | -2.0162% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 47 | 17 | -2.087% | -0.398% |
| V4_TAKER_STRICT | 24h | 25 | 8 | -5.384% | -3.161% |
| COST_AWARE | 4h | 54 | 21 | -1.941% | -0.112% |
| COST_AWARE | 24h | 30 | 10 | -4.974% | -2.816% |
| BALANCED_TEST | 4h | 225 | 52 | -1.617% | +0.294% |
| BALANCED_TEST | 24h | 98 | 13 | -2.794% | -0.465% |
| LOW_HURDLE_CONTROL | 4h | 632 | 98 | -2.305% | -0.148% |
| LOW_HURDLE_CONTROL | 24h | 186 | 16 | -3.792% | -1.438% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
