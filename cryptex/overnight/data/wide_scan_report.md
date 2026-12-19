# CRYPTEX — genuine five-exchange market test coverage

**These are historic, per-venue 5-minute candle evaluations; no real orders and no changes to the original $210 PAPER ledger.**

Last batch: 2026-12-19T07:49:47.309881+00:00; scanning cycles: 227.
Discovered: 4244 distinct venue/pair listings.
Selected in scan batches: **4244**.
Checked against exchange metadata: **4244**.
Real 5m OHLCV requests attempted: **4244**.
Validated recent closed-candle histories: **4173**.
Venue/pairs producing historical strategy samples: **259**.

| Venue | Discovered | Attempted | Valid OHLCV | Last attempts failed |
|---|---:|---:|---:|---:|
| kraken | 1196 | 1196 | 1196 | 0 |
| coinbase | 850 | 850 | 779 | 71 |
| bitstamp | 237 | 237 | 237 | 0 |
| okx | 1084 | 1084 | 1084 | 0 |
| kucoin | 877 | 877 | 877 | 0 |

| Hypothesis | Historical examples | Net winners | Gross winners turned into losses | Weighted average net % |
|---|---:|---:|---:|---:|
| momentum_05 | 505 | 50 | 168 | -2.35211% |
| cost_aware_momentum | 153 | 34 | 22 | -1.96752% |
| breakout | 490 | 42 | 173 | -2.23453% |
| dip_recovery | 148 | 26 | 49 | -1.74781% |

**Fees:** each venue's rate and source/status is machine-readable in wide_scan_report.json. All entries and exits subtract fees AND slippage each way.
**Caveat:** Coinbase and Bitstamp currently use high-cost unverified assumptions. OKX and KuCoin have varying jurisdictions/fee classes. No venue-specific profitability claim until tier/depth confirmed.
**No invented results:** an unavailable pair is marked unavailable, not validated. A validated pair with zero signals is not described as profitable.
**No lookahead:** signal closed bar N, hypothetical entry N+1, exit N+7; contiguous candles only. Historical testing is NOT prospective live paper trading.
