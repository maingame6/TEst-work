# CRYPTEX — genuine five-exchange market test coverage

**These are historic, per-venue 5-minute candle evaluations; no real orders and no changes to the original $210 PAPER ledger.**

Last batch: 2026-12-01T17:19:51.685711+00:00; scanning cycles: 162.
Discovered: 4261 distinct venue/pair listings.
Selected in scan batches: **4256**.
Checked against exchange metadata: **4256**.
Real 5m OHLCV requests attempted: **4256**.
Validated recent closed-candle histories: **4085**.
Venue/pairs producing historical strategy samples: **247**.

| Venue | Discovered | Attempted | Valid OHLCV | Last attempts failed |
|---|---:|---:|---:|---:|
| kraken | 1211 | 1211 | 1211 | 0 |
| coinbase | 852 | 852 | 681 | 171 |
| bitstamp | 237 | 237 | 237 | 0 |
| okx | 1078 | 1078 | 1078 | 0 |
| kucoin | 883 | 878 | 878 | 0 |

| Hypothesis | Historical examples | Net winners | Gross winners turned into losses | Weighted average net % |
|---|---:|---:|---:|---:|
| momentum_05 | 431 | 35 | 127 | -2.62202% |
| cost_aware_momentum | 113 | 23 | 17 | -2.48355% |
| breakout | 457 | 34 | 158 | -2.27789% |
| dip_recovery | 113 | 14 | 47 | -2.45607% |

**Fees:** each venue's rate and source/status is machine-readable in wide_scan_report.json. All entries and exits subtract fees AND slippage each way.
**Caveat:** Coinbase and Bitstamp currently use high-cost unverified assumptions. OKX and KuCoin have varying jurisdictions/fee classes. No venue-specific profitability claim until tier/depth confirmed.
**No invented results:** an unavailable pair is marked unavailable, not validated. A validated pair with zero signals is not described as profitable.
**No lookahead:** signal closed bar N, hypothetical entry N+1, exit N+7; contiguous candles only. Historical testing is NOT prospective live paper trading.
