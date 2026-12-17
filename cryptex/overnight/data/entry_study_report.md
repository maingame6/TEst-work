# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797513300; captured candles: 11751.
Missed fills: 121; censored exits: 51.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 61 | 6 | -1.9177% | -2.4069% | 22 | 0 |
| COST_AWARE | 2.172% | 74 | 7 | -1.9005% | -2.3898% | 26 | 0 |
| BALANCED_TEST | 1.200% | 329 | 14 | -2.0636% | -2.5521% | 139 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1136 | 28 | -2.0422% | -2.5308% | 516 | 1 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 251 | 115426 | 87917 | 89 | 61 | -1.9177% | 69.596% |
| COST_AWARE | 302 | 115340 | 86713 | 112 | 74 | -1.9005% | 76.071% |
| BALANCED_TEST | 1193 | 113470 | 86713 | 527 | 329 | -2.0636% | 99.898% |
| LOW_HURDLE_CONTROL | 4547 | 103698 | 85408 | 2019 | 1136 | -2.0422% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 41 | 16 | -2.126% | -0.600% |
| V4_TAKER_STRICT | 24h | 20 | 7 | -6.698% | -4.546% |
| COST_AWARE | 4h | 50 | 22 | -2.133% | -0.271% |
| COST_AWARE | 24h | 24 | 9 | -5.950% | -3.854% |
| BALANCED_TEST | 4h | 221 | 56 | -1.557% | +0.349% |
| BALANCED_TEST | 24h | 82 | 13 | -3.509% | -1.197% |
| LOW_HURDLE_CONTROL | 4h | 625 | 101 | -2.160% | -0.057% |
| LOW_HURDLE_CONTROL | 24h | 163 | 15 | -3.612% | -1.400% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
