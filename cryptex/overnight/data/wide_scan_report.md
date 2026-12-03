# CRYPTEX — genuine five-exchange market test coverage

**These are historic, per-venue 5-minute candle evaluations; no real orders and no changes to the original $210 PAPER ledger.**

Last batch: 2026-12-03T16:47:12.194975+00:00; scanning cycles: 166.
Discovered: 4264 distinct venue/pair listings.
Selected in scan batches: **4264**.
Checked against exchange metadata: **4264**.
Real 5m OHLCV requests attempted: **4264**.
Validated recent closed-candle histories: **4105**.
Venue/pairs producing historical strategy samples: **251**.

| Venue | Discovered | Attempted | Valid OHLCV | Last attempts failed |
|---|---:|---:|---:|---:|
| kraken | 1208 | 1208 | 1208 | 0 |
| coinbase | 852 | 852 | 696 | 156 |
| bitstamp | 237 | 237 | 237 | 0 |
| okx | 1083 | 1083 | 1080 | 3 |
| kucoin | 884 | 884 | 884 | 0 |

| Hypothesis | Historical examples | Net winners | Gross winners turned into losses | Weighted average net % |
|---|---:|---:|---:|---:|
| momentum_05 | 486 | 43 | 159 | -2.50389% |
| cost_aware_momentum | 126 | 30 | 20 | -2.25163% |
| breakout | 470 | 41 | 161 | -2.23444% |
| dip_recovery | 193 | 16 | 59 | -2.66439% |

**Fees:** each venue's rate and source/status is machine-readable in wide_scan_report.json. All entries and exits subtract fees AND slippage each way.
**Caveat:** Coinbase and Bitstamp currently use high-cost unverified assumptions. OKX and KuCoin have varying jurisdictions/fee classes. No venue-specific profitability claim until tier/depth confirmed.
**No invented results:** an unavailable pair is marked unavailable, not validated. A validated pair with zero signals is not described as profitable.
**No lookahead:** signal closed bar N, hypothetical entry N+1, exit N+7; contiguous candles only. Historical testing is NOT prospective live paper trading.
