# CRYPTEX — genuine five-exchange market test coverage

**These are historic, per-venue 5-minute candle evaluations; no real orders and no changes to the original $210 PAPER ledger.**

Last batch: 2026-12-08T07:39:30.668133+00:00; scanning cycles: 184.
Discovered: 4235 distinct venue/pair listings.
Selected in scan batches: **4235**.
Checked against exchange metadata: **4235**.
Real 5m OHLCV requests attempted: **4235**.
Validated recent closed-candle histories: **4129**.
Venue/pairs producing historical strategy samples: **247**.

| Venue | Discovered | Attempted | Valid OHLCV | Last attempts failed |
|---|---:|---:|---:|---:|
| kraken | 1190 | 1190 | 1190 | 0 |
| coinbase | 850 | 850 | 744 | 106 |
| bitstamp | 237 | 237 | 237 | 0 |
| okx | 1086 | 1086 | 1086 | 0 |
| kucoin | 872 | 872 | 872 | 0 |

| Hypothesis | Historical examples | Net winners | Gross winners turned into losses | Weighted average net % |
|---|---:|---:|---:|---:|
| momentum_05 | 435 | 35 | 138 | -2.58366% |
| cost_aware_momentum | 113 | 23 | 17 | -2.48355% |
| breakout | 468 | 34 | 153 | -2.28285% |
| dip_recovery | 119 | 14 | 51 | -2.42577% |

**Fees:** each venue's rate and source/status is machine-readable in wide_scan_report.json. All entries and exits subtract fees AND slippage each way.
**Caveat:** Coinbase and Bitstamp currently use high-cost unverified assumptions. OKX and KuCoin have varying jurisdictions/fee classes. No venue-specific profitability claim until tier/depth confirmed.
**No invented results:** an unavailable pair is marked unavailable, not validated. A validated pair with zero signals is not described as profitable.
**No lookahead:** signal closed bar N, hypothetical entry N+1, exit N+7; contiguous candles only. Historical testing is NOT prospective live paper trading.
