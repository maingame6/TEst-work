# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797528300; captured candles: 11801.
Missed fills: 121; censored exits: 51.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 62 | 6 | -1.9389% | -2.4280% | 22 | 0 |
| COST_AWARE | 2.172% | 75 | 7 | -1.9183% | -2.4074% | 26 | 0 |
| BALANCED_TEST | 1.200% | 330 | 14 | -2.0744% | -2.5628% | 137 | 4 |
| LOW_HURDLE_CONTROL | 0.500% | 1133 | 28 | -2.0465% | -2.5350% | 510 | 3 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 254 | 115989 | 88331 | 90 | 62 | -1.9389% | 70.580% |
| COST_AWARE | 305 | 115903 | 87122 | 113 | 75 | -1.9183% | 76.845% |
| BALANCED_TEST | 1221 | 114003 | 87122 | 536 | 330 | -2.0744% | 99.904% |
| LOW_HURDLE_CONTROL | 4597 | 104160 | 85808 | 2032 | 1133 | -2.0465% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 42 | 17 | -2.280% | -0.629% |
| V4_TAKER_STRICT | 24h | 20 | 7 | -6.698% | -4.546% |
| COST_AWARE | 4h | 51 | 23 | -2.247% | -0.306% |
| COST_AWARE | 24h | 24 | 9 | -5.950% | -3.854% |
| BALANCED_TEST | 4h | 220 | 55 | -1.525% | +0.343% |
| BALANCED_TEST | 24h | 81 | 12 | -3.042% | -0.676% |
| LOW_HURDLE_CONTROL | 4h | 627 | 100 | -2.154% | -0.036% |
| LOW_HURDLE_CONTROL | 24h | 161 | 14 | -3.194% | -0.928% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
