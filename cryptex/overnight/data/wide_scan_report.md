# CRYPTEX — genuine five-exchange market test coverage

**These are historic, per-venue 5-minute candle evaluations; no real orders and no changes to the original $210 PAPER ledger.**

Last batch: 2026-12-28T01:00:04.325012+00:00; scanning cycles: 245.
Discovered: 4248 distinct venue/pair listings.
Selected in scan batches: **4248**.
Checked against exchange metadata: **4248**.
Real 5m OHLCV requests attempted: **4248**.
Validated recent closed-candle histories: **4179**.
Venue/pairs producing historical strategy samples: **258**.

| Venue | Discovered | Attempted | Valid OHLCV | Last attempts failed |
|---|---:|---:|---:|---:|
| kraken | 1197 | 1197 | 1197 | 0 |
| coinbase | 849 | 849 | 780 | 69 |
| bitstamp | 237 | 237 | 237 | 0 |
| okx | 1087 | 1087 | 1087 | 0 |
| kucoin | 878 | 878 | 878 | 0 |

| Hypothesis | Historical examples | Net winners | Gross winners turned into losses | Weighted average net % |
|---|---:|---:|---:|---:|
| momentum_05 | 468 | 50 | 135 | -2.32139% |
| cost_aware_momentum | 148 | 37 | 21 | -1.71554% |
| breakout | 451 | 39 | 136 | -2.29407% |
| dip_recovery | 146 | 27 | 50 | -1.68904% |

**Fees:** each venue's rate and source/status is machine-readable in wide_scan_report.json. All entries and exits subtract fees AND slippage each way.
**Caveat:** Coinbase and Bitstamp currently use high-cost unverified assumptions. OKX and KuCoin have varying jurisdictions/fee classes. No venue-specific profitability claim until tier/depth confirmed.
**No invented results:** an unavailable pair is marked unavailable, not validated. A validated pair with zero signals is not described as profitable.
**No lookahead:** signal closed bar N, hypothetical entry N+1, exit N+7; contiguous candles only. Historical testing is NOT prospective live paper trading.
