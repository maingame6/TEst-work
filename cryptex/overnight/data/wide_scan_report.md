# CRYPTEX — genuine five-exchange market test coverage

**These are historic, per-venue 5-minute candle evaluations; no real orders and no changes to the original $210 PAPER ledger.**

Last batch: 2026-12-01T10:50:03.753933+00:00; scanning cycles: 161.
Discovered: 4256 distinct venue/pair listings.
Selected in scan batches: **4256**.
Checked against exchange metadata: **4256**.
Real 5m OHLCV requests attempted: **4256**.
Validated recent closed-candle histories: **4083**.
Venue/pairs producing historical strategy samples: **246**.

| Venue | Discovered | Attempted | Valid OHLCV | Last attempts failed |
|---|---:|---:|---:|---:|
| kraken | 1211 | 1211 | 1211 | 0 |
| coinbase | 852 | 852 | 679 | 173 |
| bitstamp | 237 | 237 | 237 | 0 |
| okx | 1078 | 1078 | 1078 | 0 |
| kucoin | 878 | 878 | 878 | 0 |

| Hypothesis | Historical examples | Net winners | Gross winners turned into losses | Weighted average net % |
|---|---:|---:|---:|---:|
| momentum_05 | 450 | 37 | 150 | -2.54224% |
| cost_aware_momentum | 115 | 23 | 19 | -2.45067% |
| breakout | 475 | 37 | 175 | -2.21534% |
| dip_recovery | 111 | 14 | 46 | -2.46108% |

**Fees:** each venue's rate and source/status is machine-readable in wide_scan_report.json. All entries and exits subtract fees AND slippage each way.
**Caveat:** Coinbase and Bitstamp currently use high-cost unverified assumptions. OKX and KuCoin have varying jurisdictions/fee classes. No venue-specific profitability claim until tier/depth confirmed.
**No invented results:** an unavailable pair is marked unavailable, not validated. A validated pair with zero signals is not described as profitable.
**No lookahead:** signal closed bar N, hypothetical entry N+1, exit N+7; contiguous candles only. Historical testing is NOT prospective live paper trading.
