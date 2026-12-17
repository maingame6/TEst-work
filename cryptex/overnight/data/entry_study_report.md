# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1797510600; captured candles: 11742.
Missed fills: 121; censored exits: 51.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 61 | 6 | -1.9177% | -2.4069% | 22 | 0 |
| COST_AWARE | 2.172% | 74 | 7 | -1.9005% | -2.3898% | 26 | 0 |
| BALANCED_TEST | 1.200% | 330 | 14 | -2.0647% | -2.5531% | 139 | 0 |
| LOW_HURDLE_CONTROL | 0.500% | 1135 | 28 | -2.0428% | -2.5314% | 514 | 2 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 251 | 115326 | 87845 | 89 | 61 | -1.9177% | 69.596% |
| COST_AWARE | 302 | 115240 | 86641 | 112 | 74 | -1.9005% | 76.071% |
| BALANCED_TEST | 1193 | 113370 | 86641 | 527 | 330 | -2.0647% | 99.900% |
| LOW_HURDLE_CONTROL | 4544 | 103604 | 85336 | 2017 | 1135 | -2.0428% | 100.000% |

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
| BALANCED_TEST | 4h | 222 | 56 | -1.553% | +0.354% |
| BALANCED_TEST | 24h | 81 | 13 | -3.509% | -1.197% |
| LOW_HURDLE_CONTROL | 4h | 625 | 101 | -2.160% | -0.057% |
| LOW_HURDLE_CONTROL | 24h | 164 | 15 | -3.539% | -1.307% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
