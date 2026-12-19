# CRYPTEX — genuine five-exchange market test coverage

**These are historic, per-venue 5-minute candle evaluations; no real orders and no changes to the original $210 PAPER ledger.**

Last batch: 2026-12-19T17:15:43.161275+00:00; scanning cycles: 230.
Discovered: 4243 distinct venue/pair listings.
Selected in scan batches: **4243**.
Checked against exchange metadata: **4243**.
Real 5m OHLCV requests attempted: **4243**.
Validated recent closed-candle histories: **4172**.
Venue/pairs producing historical strategy samples: **253**.

| Venue | Discovered | Attempted | Valid OHLCV | Last attempts failed |
|---|---:|---:|---:|---:|
| kraken | 1195 | 1195 | 1195 | 0 |
| coinbase | 850 | 850 | 779 | 77 |
| bitstamp | 237 | 237 | 237 | 0 |
| okx | 1084 | 1084 | 1084 | 0 |
| kucoin | 877 | 877 | 877 | 0 |

| Hypothesis | Historical examples | Net winners | Gross winners turned into losses | Weighted average net % |
|---|---:|---:|---:|---:|
| momentum_05 | 452 | 47 | 129 | -2.45335% |
| cost_aware_momentum | 141 | 34 | 18 | -2.00447% |
| breakout | 452 | 39 | 148 | -2.29535% |
| dip_recovery | 144 | 26 | 49 | -1.74196% |

**Fees:** each venue's rate and source/status is machine-readable in wide_scan_report.json. All entries and exits subtract fees AND slippage each way.
**Caveat:** Coinbase and Bitstamp currently use high-cost unverified assumptions. OKX and KuCoin have varying jurisdictions/fee classes. No venue-specific profitability claim until tier/depth confirmed.
**No invented results:** an unavailable pair is marked unavailable, not validated. A validated pair with zero signals is not described as profitable.
**No lookahead:** signal closed bar N, hypothetical entry N+1, exit N+7; contiguous candles only. Historical testing is NOT prospective live paper trading.
