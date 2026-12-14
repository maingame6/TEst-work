# CRYPTEX — genuine five-exchange market test coverage

**These are historic, per-venue 5-minute candle evaluations; no real orders and no changes to the original $210 PAPER ledger.**

Last batch: 2026-12-14T07:47:18.968903+00:00; scanning cycles: 202.
Discovered: 4236 distinct venue/pair listings.
Selected in scan batches: **4236**.
Checked against exchange metadata: **4236**.
Real 5m OHLCV requests attempted: **4236**.
Validated recent closed-candle histories: **4149**.
Venue/pairs producing historical strategy samples: **251**.

| Venue | Discovered | Attempted | Valid OHLCV | Last attempts failed |
|---|---:|---:|---:|---:|
| kraken | 1193 | 1193 | 1193 | 0 |
| coinbase | 850 | 850 | 763 | 87 |
| bitstamp | 239 | 239 | 239 | 0 |
| okx | 1081 | 1081 | 1081 | 0 |
| kucoin | 873 | 873 | 873 | 0 |

| Hypothesis | Historical examples | Net winners | Gross winners turned into losses | Weighted average net % |
|---|---:|---:|---:|---:|
| momentum_05 | 455 | 42 | 144 | -2.53783% |
| cost_aware_momentum | 129 | 30 | 19 | -2.24800% |
| breakout | 446 | 38 | 143 | -2.24690% |
| dip_recovery | 136 | 21 | 48 | -2.33614% |

**Fees:** each venue's rate and source/status is machine-readable in wide_scan_report.json. All entries and exits subtract fees AND slippage each way.
**Caveat:** Coinbase and Bitstamp currently use high-cost unverified assumptions. OKX and KuCoin have varying jurisdictions/fee classes. No venue-specific profitability claim until tier/depth confirmed.
**No invented results:** an unavailable pair is marked unavailable, not validated. A validated pair with zero signals is not described as profitable.
**No lookahead:** signal closed bar N, hypothetical entry N+1, exit N+7; contiguous candles only. Historical testing is NOT prospective live paper trading.
