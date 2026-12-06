# CRYPTEX — genuine five-exchange market test coverage

**These are historic, per-venue 5-minute candle evaluations; no real orders and no changes to the original $210 PAPER ledger.**

Last batch: 2026-12-06T07:24:11.067822+00:00; scanning cycles: 174.
Discovered: 4267 distinct venue/pair listings.
Selected in scan batches: **4267**.
Checked against exchange metadata: **4267**.
Real 5m OHLCV requests attempted: **4267**.
Validated recent closed-candle histories: **4153**.
Venue/pairs producing historical strategy samples: **249**.

| Venue | Discovered | Attempted | Valid OHLCV | Last attempts failed |
|---|---:|---:|---:|---:|
| kraken | 1208 | 1208 | 1208 | 0 |
| coinbase | 852 | 852 | 738 | 114 |
| bitstamp | 237 | 237 | 237 | 0 |
| okx | 1086 | 1086 | 1086 | 0 |
| kucoin | 884 | 884 | 884 | 0 |

| Hypothesis | Historical examples | Net winners | Gross winners turned into losses | Weighted average net % |
|---|---:|---:|---:|---:|
| momentum_05 | 501 | 39 | 179 | -2.47130% |
| cost_aware_momentum | 119 | 24 | 20 | -2.39138% |
| breakout | 483 | 37 | 181 | -2.19532% |
| dip_recovery | 117 | 14 | 50 | -2.42087% |

**Fees:** each venue's rate and source/status is machine-readable in wide_scan_report.json. All entries and exits subtract fees AND slippage each way.
**Caveat:** Coinbase and Bitstamp currently use high-cost unverified assumptions. OKX and KuCoin have varying jurisdictions/fee classes. No venue-specific profitability claim until tier/depth confirmed.
**No invented results:** an unavailable pair is marked unavailable, not validated. A validated pair with zero signals is not described as profitable.
**No lookahead:** signal closed bar N, hypothetical entry N+1, exit N+7; contiguous candles only. Historical testing is NOT prospective live paper trading.
