# CRYPTEX — genuine five-exchange market test coverage

**These are historic, per-venue 5-minute candle evaluations; no real orders and no changes to the original $210 PAPER ledger.**

Last batch: 2026-12-09T05:40:28.444191+00:00; scanning cycles: 188.
Discovered: 4236 distinct venue/pair listings.
Selected in scan batches: **4236**.
Checked against exchange metadata: **4236**.
Real 5m OHLCV requests attempted: **4236**.
Validated recent closed-candle histories: **4132**.
Venue/pairs producing historical strategy samples: **248**.

| Venue | Discovered | Attempted | Valid OHLCV | Last attempts failed |
|---|---:|---:|---:|---:|
| kraken | 1191 | 1191 | 1191 | 0 |
| coinbase | 850 | 850 | 746 | 104 |
| bitstamp | 237 | 237 | 237 | 0 |
| okx | 1086 | 1086 | 1086 | 0 |
| kucoin | 872 | 872 | 872 | 0 |

| Hypothesis | Historical examples | Net winners | Gross winners turned into losses | Weighted average net % |
|---|---:|---:|---:|---:|
| momentum_05 | 456 | 37 | 156 | -2.53400% |
| cost_aware_momentum | 118 | 23 | 21 | -2.41442% |
| breakout | 459 | 36 | 171 | -2.23081% |
| dip_recovery | 119 | 14 | 48 | -2.43228% |

**Fees:** each venue's rate and source/status is machine-readable in wide_scan_report.json. All entries and exits subtract fees AND slippage each way.
**Caveat:** Coinbase and Bitstamp currently use high-cost unverified assumptions. OKX and KuCoin have varying jurisdictions/fee classes. No venue-specific profitability claim until tier/depth confirmed.
**No invented results:** an unavailable pair is marked unavailable, not validated. A validated pair with zero signals is not described as profitable.
**No lookahead:** signal closed bar N, hypothetical entry N+1, exit N+7; contiguous candles only. Historical testing is NOT prospective live paper trading.
