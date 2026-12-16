# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797448500; captured candles: 11535.
Missed fills: 121; censored exits: 51.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 62 | 6 | -1.9139% | -2.4031% | 23 | 0 |
| COST_AWARE | 2.172% | 75 | 7 | -1.8628% | -2.3522% | 28 | 0 |
| BALANCED_TEST | 1.200% | 329 | 15 | -2.0461% | -2.5347% | 137 | 5 |
| LOW_HURDLE_CONTROL | 0.500% | 1134 | 30 | -2.0302% | -2.5188% | 517 | 2 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 248 | 113352 | 86327 | 88 | 62 | -1.9139% | 70.108% |
| COST_AWARE | 298 | 113266 | 85143 | 110 | 75 | -1.8628% | 75.836% |
| BALANCED_TEST | 1175 | 111415 | 85143 | 514 | 329 | -2.0461% | 99.892% |
| LOW_HURDLE_CONTROL | 4437 | 101849 | 83855 | 1961 | 1134 | -2.0302% | 100.000% |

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
| BALANCED_TEST | 24h | 84 | 13 | -2.940% | -0.591% |
| LOW_HURDLE_CONTROL | 4h | 628 | 102 | -2.161% | -0.045% |
| LOW_HURDLE_CONTROL | 24h | 166 | 16 | -2.905% | -0.566% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
