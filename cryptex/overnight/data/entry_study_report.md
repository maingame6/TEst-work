# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1798641300; captured candles: 13692.
Missed fills: 134; censored exits: 56.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 59 | 4 | -2.0549% | -2.5434% | 22 | 1 |
| COST_AWARE | 2.172% | 73 | 5 | -2.0060% | -2.4948% | 28 | 1 |
| BALANCED_TEST | 1.200% | 339 | 15 | -2.0945% | -2.5829% | 134 | 2 |
| LOW_HURDLE_CONTROL | 0.500% | 1129 | 27 | -2.0497% | -2.5383% | 495 | 5 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 261 | 131318 | 100002 | 95 | 59 | -2.0549% | 70.875% |
| COST_AWARE | 314 | 131230 | 98617 | 120 | 73 | -2.0060% | 77.431% |
| BALANCED_TEST | 1298 | 129225 | 98617 | 577 | 339 | -2.0945% | 99.926% |
| LOW_HURDLE_CONTROL | 5014 | 118528 | 97151 | 2260 | 1129 | -2.0497% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 40 | 16 | -1.937% | -0.440% |
| V4_TAKER_STRICT | 24h | 17 | 7 | -6.632% | -4.488% |
| COST_AWARE | 4h | 50 | 21 | -1.966% | -0.144% |
| COST_AWARE | 24h | 21 | 8 | -6.078% | -4.063% |
| BALANCED_TEST | 4h | 217 | 55 | -1.617% | +0.201% |
| BALANCED_TEST | 24h | 76 | 11 | -3.805% | -2.064% |
| LOW_HURDLE_CONTROL | 4h | 603 | 96 | -1.992% | +0.074% |
| LOW_HURDLE_CONTROL | 24h | 147 | 13 | -3.221% | -1.030% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
