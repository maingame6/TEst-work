# CRYPTEX — genuine five-exchange market test coverage

**These are historic, per-venue 5-minute candle evaluations; no real orders and no changes to the original $210 PAPER ledger.**

Last batch: 2026-12-30T00:28:27.071145+00:00; scanning cycles: 254.
Discovered: 4247 distinct venue/pair listings.
Selected in scan batches: **4247**.
Checked against exchange metadata: **4247**.
Real 5m OHLCV requests attempted: **4247**.
Validated recent closed-candle histories: **4182**.
Venue/pairs producing historical strategy samples: **255**.

| Venue | Discovered | Attempted | Valid OHLCV | Last attempts failed |
|---|---:|---:|---:|---:|
| kraken | 1197 | 1197 | 1197 | 0 |
| coinbase | 849 | 849 | 784 | 65 |
| bitstamp | 237 | 237 | 237 | 0 |
| okx | 1086 | 1086 | 1086 | 0 |
| kucoin | 878 | 878 | 878 | 0 |

| Hypothesis | Historical examples | Net winners | Gross winners turned into losses | Weighted average net % |
|---|---:|---:|---:|---:|
| momentum_05 | 463 | 50 | 128 | -2.34339% |
| cost_aware_momentum | 148 | 37 | 21 | -1.71554% |
| breakout | 450 | 39 | 135 | -2.28856% |
| dip_recovery | 147 | 27 | 49 | -1.69624% |

**Fees:** each venue's rate and source/status is machine-readable in wide_scan_report.json. All entries and exits subtract fees AND slippage each way.
**Caveat:** Coinbase and Bitstamp currently use high-cost unverified assumptions. OKX and KuCoin have varying jurisdictions/fee classes. No venue-specific profitability claim until tier/depth confirmed.
**No invented results:** an unavailable pair is marked unavailable, not validated. A validated pair with zero signals is not described as profitable.
**No lookahead:** signal closed bar N, hypothetical entry N+1, exit N+7; contiguous candles only. Historical testing is NOT prospective live paper trading.
