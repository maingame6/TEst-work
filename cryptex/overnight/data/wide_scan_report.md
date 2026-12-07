# CRYPTEX — genuine five-exchange market test coverage

**These are historic, per-venue 5-minute candle evaluations; no real orders and no changes to the original $210 PAPER ledger.**

Last batch: 2026-12-07T07:58:12.428092+00:00; scanning cycles: 180.
Discovered: 4266 distinct venue/pair listings.
Selected in scan batches: **4266**.
Checked against exchange metadata: **4266**.
Real 5m OHLCV requests attempted: **4266**.
Validated recent closed-candle histories: **4158**.
Venue/pairs producing historical strategy samples: **249**.

| Venue | Discovered | Attempted | Valid OHLCV | Last attempts failed |
|---|---:|---:|---:|---:|
| kraken | 1208 | 1208 | 1208 | 0 |
| coinbase | 852 | 852 | 744 | 108 |
| bitstamp | 237 | 237 | 237 | 0 |
| okx | 1086 | 1086 | 1086 | 0 |
| kucoin | 883 | 883 | 883 | 0 |

| Hypothesis | Historical examples | Net winners | Gross winners turned into losses | Weighted average net % |
|---|---:|---:|---:|---:|
| momentum_05 | 505 | 35 | 178 | -2.51257% |
| cost_aware_momentum | 121 | 23 | 21 | -2.37930% |
| breakout | 504 | 34 | 183 | -2.24590% |
| dip_recovery | 125 | 14 | 55 | -2.41916% |

**Fees:** each venue's rate and source/status is machine-readable in wide_scan_report.json. All entries and exits subtract fees AND slippage each way.
**Caveat:** Coinbase and Bitstamp currently use high-cost unverified assumptions. OKX and KuCoin have varying jurisdictions/fee classes. No venue-specific profitability claim until tier/depth confirmed.
**No invented results:** an unavailable pair is marked unavailable, not validated. A validated pair with zero signals is not described as profitable.
**No lookahead:** signal closed bar N, hypothetical entry N+1, exit N+7; contiguous candles only. Historical testing is NOT prospective live paper trading.
