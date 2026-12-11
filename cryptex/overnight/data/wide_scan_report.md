# CRYPTEX — genuine five-exchange market test coverage

**These are historic, per-venue 5-minute candle evaluations; no real orders and no changes to the original $210 PAPER ledger.**

Last batch: 2026-12-11T20:47:03.387954+00:00; scanning cycles: 194.
Discovered: 4238 distinct venue/pair listings.
Selected in scan batches: **4238**.
Checked against exchange metadata: **4238**.
Real 5m OHLCV requests attempted: **4238**.
Validated recent closed-candle histories: **4144**.
Venue/pairs producing historical strategy samples: **257**.

| Venue | Discovered | Attempted | Valid OHLCV | Last attempts failed |
|---|---:|---:|---:|---:|
| kraken | 1193 | 1193 | 1192 | 1 |
| coinbase | 850 | 850 | 757 | 93 |
| bitstamp | 239 | 239 | 239 | 0 |
| okx | 1081 | 1081 | 1081 | 0 |
| kucoin | 875 | 875 | 875 | 0 |

| Hypothesis | Historical examples | Net winners | Gross winners turned into losses | Weighted average net % |
|---|---:|---:|---:|---:|
| momentum_05 | 496 | 42 | 153 | -2.53016% |
| cost_aware_momentum | 128 | 30 | 18 | -2.25937% |
| breakout | 468 | 38 | 145 | -2.24359% |
| dip_recovery | 141 | 21 | 48 | -2.35408% |

**Fees:** each venue's rate and source/status is machine-readable in wide_scan_report.json. All entries and exits subtract fees AND slippage each way.
**Caveat:** Coinbase and Bitstamp currently use high-cost unverified assumptions. OKX and KuCoin have varying jurisdictions/fee classes. No venue-specific profitability claim until tier/depth confirmed.
**No invented results:** an unavailable pair is marked unavailable, not validated. A validated pair with zero signals is not described as profitable.
**No lookahead:** signal closed bar N, hypothetical entry N+1, exit N+7; contiguous candles only. Historical testing is NOT prospective live paper trading.
