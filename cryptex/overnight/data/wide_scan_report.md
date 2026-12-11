# CRYPTEX — genuine five-exchange market test coverage

**These are historic, per-venue 5-minute candle evaluations; no real orders and no changes to the original $210 PAPER ledger.**

Last batch: 2026-12-11T03:07:24.571326+00:00; scanning cycles: 191.
Discovered: 4239 distinct venue/pair listings.
Selected in scan batches: **4237**.
Checked against exchange metadata: **4237**.
Real 5m OHLCV requests attempted: **4237**.
Validated recent closed-candle histories: **4143**.
Venue/pairs producing historical strategy samples: **252**.

| Venue | Discovered | Attempted | Valid OHLCV | Last attempts failed |
|---|---:|---:|---:|---:|
| kraken | 1192 | 1192 | 1192 | 0 |
| coinbase | 850 | 850 | 756 | 94 |
| bitstamp | 239 | 237 | 237 | 0 |
| okx | 1084 | 1084 | 1084 | 0 |
| kucoin | 874 | 874 | 874 | 0 |

| Hypothesis | Historical examples | Net winners | Gross winners turned into losses | Weighted average net % |
|---|---:|---:|---:|---:|
| momentum_05 | 437 | 42 | 126 | -2.57277% |
| cost_aware_momentum | 127 | 30 | 18 | -2.24784% |
| breakout | 425 | 38 | 132 | -2.26710% |
| dip_recovery | 146 | 20 | 53 | -2.36175% |

**Fees:** each venue's rate and source/status is machine-readable in wide_scan_report.json. All entries and exits subtract fees AND slippage each way.
**Caveat:** Coinbase and Bitstamp currently use high-cost unverified assumptions. OKX and KuCoin have varying jurisdictions/fee classes. No venue-specific profitability claim until tier/depth confirmed.
**No invented results:** an unavailable pair is marked unavailable, not validated. A validated pair with zero signals is not described as profitable.
**No lookahead:** signal closed bar N, hypothetical entry N+1, exit N+7; contiguous candles only. Historical testing is NOT prospective live paper trading.
