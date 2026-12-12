# CRYPTEX — morning paper-money report

**Paper accounts only. No real balance, profit or exchange execution.**

Checked: 2026-12-12T17:00:46.148235+00:00 (Europe/Dublin)

GitHub trigger: workflow_dispatch; independently scheduled trading CONFIRMED
Last genuine scheduled execution: 2026-12-12T10:10:29.385216+00:00

**Starting paper money $210.00 · Current estimated liquidation $194.1944 · P&L $-15.8056 (-7.53%)**

Realised $-15.8056; unrealised after estimated future sale costs $-0.0000.
Open: 0; queued: 0; closed: 200; paper fills in current JSON: 400.

Overnight status: LATE_MORNING_RECOVERY

## Full overnight intelligence briefing

Read **[the detailed morning debrief](morning_briefing.md)** for all 21 traders, highest/lowest completed trades, exit reasons, overnight price action, execution-cost attribution, public news, specialist-vote health and research distillation gates.
The extended [machine-readable briefing](morning_briefing.json) has the same independently auditable data; it is updated by each successful run but a missing briefing must never stop paper trading.

First observed overnight starting balance $194.1944 at 2026-12-11T21:00:46.719436+00:00 (NOT backdated to 21:00).
Overnight P&L $+0.0000 as of 2026-12-12T10:10:29.385190+00:00.
New paper fills since session started: 0.

## Price prediction versus trading costs

Estimated price move needed just to break even on a round trip: **2.122%** (0.80% Kraken Tier 1 taker fee + 0.25% estimated slippage **on each side**).
Gross-versus-net attribution available on 186 of 200 cached closed trades; earlier records are honestly marked unavailable.
Attributed gross market movement P&L: $-2.171344;
Attributed fees + slippage drag: $13.521005;
Attributed net profit/loss: $-15.692348.
Gross winners: 100; after-cost winners: 15; gross winners turned into losses by execution friction: 85.
Historical older fills were at lower assumed fees; aggregate lifetime return is mixed-policy. V4-only prospective sample is the primary evidence.
Stress scenario: 0.80% taker fee + 0.50% slippage EACH WAY; break even 2.634%.
The independent [cost-aware entry experiments](entry_study_report.md) compare four thresholds and NEVER execute real money.
Do not claim profitability until fresh after-cost trades demonstrate out-of-sample performance.

## Independent paper portfolios

| Portfolio | Start USD | Current USD | P&L USD | Realised USD | Closed | Open |
|---|---:|---:|---:|---:|---:|---:|
| Original ten traders | 100.00 | 84.7921 | -15.2079 | -15.2079 | 137 | 0 |
| Eleven maths/OSS traders | 110.00 | 109.4023 | -0.5977 | -0.5977 | 63 | 0 |

## Buy-and-hold benchmarks (not part of $210)

Three additional $10 paper references start at their FIRST verified mid-price and are never backfilled. Their hypothetical market entry and exit include the same cost assumptions.

| Asset | First observed UTC | Paper benchmark value | Benchmark after-cost P&L |
|---|---|---:|---:|
| BTC | 2026-10-30T22:21:37.361980+00:00 | $6.1718 | $-3.8282 |
| ETH | 2026-10-30T22:21:37.361980+00:00 | $6.4765 | $-3.5235 |
| SOL | 2026-10-30T22:21:37.361980+00:00 | $5.9848 | $-4.0152 |

## 21-agent leaderboard

| Rank | Agent | Portfolio | Equity USD | Paper P&L | Realised | Closed | Holding |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | LATTICE_ANALOG | research | 10.0000 | +0.0000 | +0.0000 | 0 | cash |
| 2 | HUMMINGBOT_FRICTION | research | 10.0000 | +0.0000 | +0.0000 | 0 | cash |
| 3 | SHOCKWAVE | main | 9.9510 | -0.0490 | -0.0490 | 8 | cash |
| 4 | FLUID_ADVECTION | research | 9.9503 | -0.0497 | -0.0497 | 5 | cash |
| 5 | GRAPH_COHERENCE | research | 9.9467 | -0.0533 | -0.0533 | 7 | cash |
| 6 | QLIB_STYLE | research | 9.9467 | -0.0533 | -0.0533 | 7 | cash |
| 7 | NAUTILUS_REGIME | research | 9.9430 | -0.0570 | -0.0570 | 8 | cash |
| 8 | GEOMETRIC_DIVERSITY | research | 9.9370 | -0.0630 | -0.0630 | 6 | cash |
| 9 | FLUID_VISCOSITY | research | 9.9312 | -0.0688 | -0.0688 | 4 | cash |
| 10 | LEAN_EVENT | research | 9.9242 | -0.0758 | -0.0758 | 8 | cash |
| 11 | FREQTRADE_STYLE | research | 9.9128 | -0.0872 | -0.0872 | 9 | cash |
| 12 | ERROR_CODE_CONSENSUS | research | 9.9105 | -0.0895 | -0.0895 | 9 | cash |
| 13 | MEME HUNTER | main | 9.6586 | -0.3414 | -0.3414 | 6 | cash |
| 14 | SPY | main | 9.4959 | -0.5041 | -0.5041 | 7 | cash |
| 15 | GAMBLER | main | 9.4785 | -0.5215 | -0.5215 | 5 | cash |
| 16 | HOUSE | main | 9.4463 | -0.5537 | -0.5537 | 10 | cash |
| 17 | BREAKOUT | main | 9.1568 | -0.8432 | -0.8432 | 7 | cash |
| 18 | CONTRARIAN | main | 9.1088 | -0.8912 | -0.8912 | 11 | cash |
| 19 | ROTATOR | main | 7.0471 | -2.9529 | -2.9529 | 10 | cash |
| 20 | FRACTAL | main | 6.4792 | -3.5208 | -3.5208 | 25 | cash |
| 21 | VORTEX | main | 4.9699 | -5.0301 | -5.0301 | 48 | cash |

## Reliability

Latest main/shadow candle timestamps: 1797094500 / 1797094500
Warnings: none
CURRENT COST MODEL: 0.80% taker fee and 0.25% assumed slippage EACH WAY; includes estimated liquidation on positions. Historical earlier fills retain V3 assumptions; overall P&L is MIXED-COST, not a V4-only backtest.
Source of truth: portfolio_report.json, combined_equity.csv, overnight_sessions.json, trades.csv, shadow_trades.csv.
