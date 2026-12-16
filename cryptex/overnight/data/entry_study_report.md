# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797450900; captured candles: 11543.
Missed fills: 121; censored exits: 51.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 62 | 6 | -1.9139% | -2.4031% | 23 | 0 |
| COST_AWARE | 2.172% | 75 | 7 | -1.8628% | -2.3522% | 28 | 0 |
| BALANCED_TEST | 1.200% | 333 | 15 | -2.0459% | -2.5344% | 140 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1130 | 30 | -2.0286% | -2.5172% | 517 | 1 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 248 | 113456 | 86421 | 88 | 62 | -1.9139% | 70.108% |
| COST_AWARE | 298 | 113370 | 85237 | 110 | 75 | -1.8628% | 75.836% |
| BALANCED_TEST | 1175 | 111519 | 85237 | 514 | 333 | -2.0459% | 99.900% |
| LOW_HURDLE_CONTROL | 4439 | 101950 | 83949 | 1962 | 1130 | -2.0286% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 43 | 17 | -2.164% | -0.525% |
| V4_TAKER_STRICT | 24h | 19 | 6 | -6.578% | -4.487% |
| COST_AWARE | 4h | 52 | 22 | -2.107% | -0.304% |
| COST_AWARE | 24h | 24 | 9 | -5.317% | -3.262% |
| BALANCED_TEST | 4h | 218 | 54 | -1.433% | +0.479% |
| BALANCED_TEST | 24h | 85 | 13 | -2.940% | -0.591% |
| LOW_HURDLE_CONTROL | 4h | 626 | 102 | -2.163% | -0.072% |
| LOW_HURDLE_CONTROL | 24h | 166 | 16 | -3.258% | -1.036% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
