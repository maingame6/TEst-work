# CRYPTEX — genuine five-exchange market test coverage

**These are historic, per-venue 5-minute candle evaluations; no real orders and no changes to the original $210 PAPER ledger.**

Last batch: 2026-12-14T23:35:13.439408+00:00; scanning cycles: 203.
Discovered: 4234 distinct venue/pair listings.
Selected in scan batches: **4233**.
Checked against exchange metadata: **4233**.
Real 5m OHLCV requests attempted: **4233**.
Validated recent closed-candle histories: **4146**.
Venue/pairs producing historical strategy samples: **254**.

| Venue | Discovered | Attempted | Valid OHLCV | Last attempts failed |
|---|---:|---:|---:|---:|
| kraken | 1193 | 1193 | 1193 | 0 |
| coinbase | 850 | 850 | 763 | 87 |
| bitstamp | 239 | 239 | 239 | 0 |
| okx | 1077 | 1077 | 1077 | 0 |
| kucoin | 875 | 874 | 874 | 0 |

| Hypothesis | Historical examples | Net winners | Gross winners turned into losses | Weighted average net % |
|---|---:|---:|---:|---:|
| momentum_05 | 436 | 42 | 126 | -2.57151% |
| cost_aware_momentum | 128 | 30 | 18 | -2.25937% |
| breakout | 442 | 38 | 138 | -2.25602% |
| dip_recovery | 160 | 21 | 51 | -2.32712% |

**Fees:** each venue's rate and source/status is machine-readable in wide_scan_report.json. All entries and exits subtract fees AND slippage each way.
**Caveat:** Coinbase and Bitstamp currently use high-cost unverified assumptions. OKX and KuCoin have varying jurisdictions/fee classes. No venue-specific profitability claim until tier/depth confirmed.
**No invented results:** an unavailable pair is marked unavailable, not validated. A validated pair with zero signals is not described as profitable.
**No lookahead:** signal closed bar N, hypothetical entry N+1, exit N+7; contiguous candles only. Historical testing is NOT prospective live paper trading.
