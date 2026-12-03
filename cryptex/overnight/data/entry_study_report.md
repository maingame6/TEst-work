# CRYPTEX — prospective entry threshold research

**PAPER ONLY; isolated shadow measurement, not the $210 portfolio.**

Last observed closed candle: 1796305200; captured candles: 8013.
Missed fills: 120; censored exits: 50.

Base cost: **0.80% Kraken Tier-1 taker fee + 0.25% estimated slippage per side**; stress: 0.80% fee + 0.50% slippage per side.

| Gate | Signal threshold | Closed | Net wins | Mean net | Stress mean net | Gross winners that became net losers | Active |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 2.322% | 35 | 2 | -1.8228% | -2.3124% | 16 | 0 |
| COST_AWARE | 2.172% | 44 | 2 | -1.9695% | -2.4585% | 18 | 0 |
| BALANCED_TEST | 1.200% | 235 | 6 | -2.1309% | -2.6191% | 94 | 2 |
| LOW_HURDLE_CONTROL | 0.500% | 1120 | 13 | -2.1019% | -2.5902% | 484 | 2 |

## V4 gate diagnostics (from instrumentation onward; never reconstructed)
| Gate | Qualified candidates | Below move threshold | Below volume threshold | Queued signals | Heldout closes | Heldout avg net | Max drawdown (unit-stake) |
|---|---:|---:|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 132 | 77063 | 58862 | 39 | 34 | -1.7991% | 47.607% |
| COST_AWARE | 155 | 77028 | 58063 | 51 | 43 | -1.9543% | 58.461% |
| BALANCED_TEST | 574 | 76145 | 58063 | 272 | 213 | -2.0940% | 99.374% |
| LOW_HURDLE_CONTROL | 2545 | 70453 | 57188 | 1235 | 1031 | -2.0876% | 100.000% |

## Fixed-duration counterfactual research (30m versus 4h and 24h)
Only exact same-signal pairs are eligible; heldout begins at the frozen +72h timestamp.
Trading costs and slippage are charged at both endpoints for each hypothetical exit.
Gaps censor long holds. Figures below are not independent across correlated symbols.

| Gate | Hold | Matched (all) | Independent heldout | Heldout avg net | Versus paired 30m |
|---|---:|---:|---:|---:|---:|
| V4_TAKER_STRICT | 4h | 22 | 11 | -2.449% | -0.334% |
| V4_TAKER_STRICT | 24h | 15 | 5 | -3.550% | -1.360% |
| COST_AWARE | 4h | 25 | 12 | -2.118% | -0.252% |
| COST_AWARE | 24h | 17 | 6 | -3.180% | -1.065% |
| BALANCED_TEST | 4h | 144 | 42 | -1.692% | +0.239% |
| BALANCED_TEST | 24h | 62 | 10 | -1.650% | +0.489% |
| LOW_HURDLE_CONTROL | 4h | 517 | 88 | -2.239% | -0.063% |
| LOW_HURDLE_CONTROL | 24h | 150 | 13 | -2.557% | -0.295% |

A gate only places a *research candidate*, entered on a later observed candle.
No trade or price is backfilled. No automatic rollout to real or $210 paper strategies.
Six-candle exits are evaluation windows, not validated exit strategies.
