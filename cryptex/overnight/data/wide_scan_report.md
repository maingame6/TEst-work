# CRYPTEX — genuine five-exchange market test coverage

**These are historic, per-venue 5-minute candle evaluations; no real orders and no changes to the original $210 PAPER ledger.**

Last batch: 2026-12-04T07:51:35.832485+00:00; scanning cycles: 167.
Discovered: 4264 distinct venue/pair listings.
Selected in scan batches: **4264**.
Checked against exchange metadata: **4264**.
Real 5m OHLCV requests attempted: **4264**.
Validated recent closed-candle histories: **4118**.
Venue/pairs producing historical strategy samples: **250**.

| Venue | Discovered | Attempted | Valid OHLCV | Last attempts failed |
|---|---:|---:|---:|---:|
| kraken | 1208 | 1208 | 1208 | 0 |
| coinbase | 852 | 852 | 706 | 146 |
| bitstamp | 237 | 237 | 237 | 0 |
| okx | 1083 | 1083 | 1083 | 0 |
| kucoin | 884 | 884 | 884 | 0 |

| Hypothesis | Historical examples | Net winners | Gross winners turned into losses | Weighted average net % |
|---|---:|---:|---:|---:|
| momentum_05 | 498 | 39 | 150 | -2.59809% |
| cost_aware_momentum | 153 | 23 | 30 | -2.39688% |
| breakout | 471 | 34 | 150 | -2.34684% |
| dip_recovery | 158 | 19 | 56 | -2.44731% |

**Fees:** each venue's rate and source/status is machine-readable in wide_scan_report.json. All entries and exits subtract fees AND slippage each way.
**Caveat:** Coinbase and Bitstamp currently use high-cost unverified assumptions. OKX and KuCoin have varying jurisdictions/fee classes. No venue-specific profitability claim until tier/depth confirmed.
**No invented results:** an unavailable pair is marked unavailable, not validated. A validated pair with zero signals is not described as profitable.
**No lookahead:** signal closed bar N, hypothetical entry N+1, exit N+7; contiguous candles only. Historical testing is NOT prospective live paper trading.
