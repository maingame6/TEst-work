# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796526300; captured candles: 8736.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 67 | 6 | -1.8924% | -2.3817% | 26 | 0 |
| COST_AWARE | 2.172% | 83 | 7 | -1.9266% | -2.4158% | 30 | 0 |
| BALANCED_TEST | 1.200% | 310 | 12 | -2.0692% | -2.5577% | 125 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1140 | 27 | -2.0499% | -2.5384% | 502 | 2 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 223 | 87694 | 66911 | 73 | 67 | -1.8924% | 72.465% |
| COST_AWARE | 264 | 87621 | 65983 | 92 | 83 | -1.9266% | 80.323% |
| BALANCED_TEST | 916 | 86115 | 65983 | 392 | 310 | -2.0692% | 99.851% |
| LOW_HURDLE_CONTROL | 3323 | 78832 | 64968 | 1477 | 1140 | -2.0499% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 42 | 16 | -1.690% | -0.057% |
| V4_TAKER_STRICT | 24h | 17 | 6 | -5.981% | -3.564% |
| COST_AWARE | 4h | 48 | 19 | -1.485% | +0.248% |
| COST_AWARE | 24h | 20 | 7 | -5.317% | -2.997% |
| BALANCED_TEST | 4h | 190 | 45 | -1.349% | +0.489% |
| BALANCED_TEST | 24h | 71 | 11 | -2.954% | -0.695% |
| LOW_HURDLE_CONTROL | 4h | 549 | 88 | -2.413% | -0.244% |
| LOW_HURDLE_CONTROL | 24h | 151 | 13 | -4.140% | -1.806% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
