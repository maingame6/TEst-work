# CRYPTEX — genuine five-exchange market test coverage

**These are historic, per-venue 5-minute candle evaluations; no real orders and no changes to the original $210 PAPER ledger.**

Last batch: 2026-12-26T23:30:04.924065+00:00; scanning cycles: 239.
Discovered: 4248 distinct venue/pair listings.
Selected in scan batches: **4242**.
Checked against exchange metadata: **4242**.
Real 5m OHLCV requests attempted: **4242**.
Validated recent closed-candle histories: **4173**.
Venue/pairs producing historical strategy samples: **256**.

| Venue | Discovered | Attempted | Valid OHLCV | Last attempts failed |
|---|---:|---:|---:|---:|
| kraken | 1197 | 1196 | 1196 | 0 |
| coinbase | 849 | 849 | 780 | 69 |
| bitstamp | 237 | 237 | 237 | 0 |
| okx | 1087 | 1083 | 1083 | 0 |
| kucoin | 878 | 877 | 877 | 0 |

| Hypothesis | Historical examples | Net winners | Gross winners turned into losses | Weighted average net % |
|---|---:|---:|---:|---:|
| momentum_05 | 462 | 47 | 128 | -2.43181% |
| cost_aware_momentum | 141 | 34 | 18 | -2.00447% |
| breakout | 458 | 39 | 141 | -2.28212% |
| dip_recovery | 144 | 26 | 49 | -1.74196% |

**Fees:** each venue's rate and source/status is machine-readable in wide_scan_report.json. All entries and exits subtract fees AND slippage each way.
**Caveat:** Coinbase and Bitstamp currently use high-cost unverified assumptions. OKX and KuCoin have varying jurisdictions/fee classes. No venue-specific profitability claim until tier/depth confirmed.
**No invented results:** an unavailable pair is marked unavailable, not validated. A validated pair with zero signals is not described as profitable.
**No lookahead:** signal closed bar N, hypothetical entry N+1, exit N+7; contiguous candles only. Historical testing is NOT prospective live paper trading.
