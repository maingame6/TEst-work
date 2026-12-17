# CRYPTEX — genuine five-exchange market test coverage

**These are historic, per-venue 5-minute candle evaluations; no real orders and no changes to the original $210 PAPER ledger.**

Last batch: 2026-12-17T13:27:47.015410+00:00; scanning cycles: 215.
Discovered: 4239 distinct venue/pair listings.
Selected in scan batches: **4236**.
Checked against exchange metadata: **4236**.
Real 5m OHLCV requests attempted: **4236**.
Validated recent closed-candle histories: **4163**.
Venue/pairs producing historical strategy samples: **256**.

| Venue | Discovered | Attempted | Valid OHLCV | Last attempts failed |
|---|---:|---:|---:|---:|
| kraken | 1196 | 1196 | 1196 | 0 |
| coinbase | 850 | 850 | 777 | 73 |
| bitstamp | 237 | 237 | 237 | 0 |
| okx | 1080 | 1077 | 1077 | 0 |
| kucoin | 876 | 876 | 876 | 0 |

| Hypothesis | Historical examples | Net winners | Gross winners turned into losses | Weighted average net % |
|---|---:|---:|---:|---:|
| momentum_05 | 504 | 49 | 156 | -2.36249% |
| cost_aware_momentum | 142 | 34 | 18 | -2.00207% |
| breakout | 520 | 42 | 188 | -2.19562% |
| dip_recovery | 144 | 26 | 49 | -1.74196% |

**Fees:** each venue's rate and source/status is machine-readable in wide_scan_report.json. All entries and exits subtract fees AND slippage each way.
**Caveat:** Coinbase and Bitstamp currently use high-cost unverified assumptions. OKX and KuCoin have varying jurisdictions/fee classes. No venue-specific profitability claim until tier/depth confirmed.
**No invented results:** an unavailable pair is marked unavailable, not validated. A validated pair with zero signals is not described as profitable.
**No lookahead:** signal closed bar N, hypothetical entry N+1, exit N+7; contiguous candles only. Historical testing is NOT prospective live paper trading.
