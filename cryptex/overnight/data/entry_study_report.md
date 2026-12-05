# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796484900; captured candles: 8610.
Missed fills: 121; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 59 | 4 | -2.0183% | -2.5070% | 22 | 0 |
| COST_AWARE | 2.172% | 73 | 4 | -2.0848% | -2.5732% | 25 | 0 |
| BALANCED_TEST | 1.200% | 301 | 10 | -2.1328% | -2.6209% | 114 | 1 |
| LOW_HURDLE_CONTROL | 0.500% | 1167 | 22 | -2.0771% | -2.5655% | 499 | 5 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 189 | 86061 | 65673 | 65 | 59 | -2.0183% | 70.211% |
| COST_AWARE | 227 | 85991 | 64762 | 82 | 73 | -2.0848% | 78.706% |
| BALANCED_TEST | 842 | 84585 | 64762 | 371 | 301 | -2.1328% | 99.852% |
| LOW_HURDLE_CONTROL | 3153 | 77605 | 63766 | 1428 | 1167 | -2.0771% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 41 | 15 | -1.630% | +0.026% |
| V4_TAKER_STRICT | 24h | 17 | 6 | -5.981% | -3.564% |
| COST_AWARE | 4h | 47 | 18 | -1.423% | +0.334% |
| COST_AWARE | 24h | 20 | 7 | -5.317% | -2.997% |
| BALANCED_TEST | 4h | 189 | 46 | -1.550% | +0.347% |
| BALANCED_TEST | 24h | 71 | 11 | -2.954% | -0.695% |
| LOW_HURDLE_CONTROL | 4h | 570 | 95 | -2.414% | -0.242% |
| LOW_HURDLE_CONTROL | 24h | 156 | 14 | -4.113% | -1.746% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
