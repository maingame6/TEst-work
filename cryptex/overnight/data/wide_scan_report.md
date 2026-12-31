# CRYPTEX — genuine five-exchange market test coverage

**These are historic, per-venue 5-minute candle evaluations; no real orders and no changes to the original $210 PAPER ledger.**

Last batch: 2026-12-31T18:40:15.194399+00:00; scanning cycles: 266.
Discovered: 4248 distinct venue/pair listings.
Selected in scan batches: **4248**.
Checked against exchange metadata: **4248**.
Real 5m OHLCV requests attempted: **4248**.
Validated recent closed-candle histories: **4191**.
Venue/pairs producing historical strategy samples: **259**.

| Venue | Discovered | Attempted | Valid OHLCV | Last attempts failed |
|---|---:|---:|---:|---:|
| kraken | 1197 | 1197 | 1197 | 0 |
| coinbase | 849 | 849 | 792 | 57 |
| bitstamp | 237 | 237 | 237 | 0 |
| okx | 1086 | 1086 | 1086 | 0 |
| kucoin | 879 | 879 | 879 | 0 |

| Hypothesis | Historical examples | Net winners | Gross winners turned into losses | Weighted average net % |
|---|---:|---:|---:|---:|
| momentum_05 | 471 | 53 | 138 | -2.34611% |
| cost_aware_momentum | 154 | 41 | 22 | -1.53594% |
| breakout | 478 | 40 | 146 | -2.40361% |
| dip_recovery | 154 | 29 | 51 | -1.68144% |

**Fees:** each venue's rate and source/status is machine-readable in wide_scan_report.json. All entries and exits subtract fees AND slippage each way.
**Caveat:** Coinbase and Bitstamp currently use high-cost unverified assumptions. OKX and KuCoin have varying jurisdictions/fee classes. No venue-specific profitability claim until tier/depth confirmed.
**No invented results:** an unavailable pair is marked unavailable, not validated. A validated pair with zero signals is not described as profitable.
**No lookahead:** signal closed bar N, hypothetical entry N+1, exit N+7; contiguous candles only. Historical testing is NOT prospective live paper trading.
