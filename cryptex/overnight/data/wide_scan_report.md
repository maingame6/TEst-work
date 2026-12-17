# CRYPTEX — genuine five-exchange market test coverage

**These are historic, per-venue 5-minute candle evaluations; no real orders and no changes to the original $210 PAPER ledger.**

Last batch: 2026-12-17T00:28:38.880888+00:00; scanning cycles: 211.
Discovered: 4236 distinct venue/pair listings.
Selected in scan batches: **4236**.
Checked against exchange metadata: **4236**.
Real 5m OHLCV requests attempted: **4236**.
Validated recent closed-candle histories: **4161**.
Venue/pairs producing historical strategy samples: **259**.

| Venue | Discovered | Attempted | Valid OHLCV | Last attempts failed |
|---|---:|---:|---:|---:|
| kraken | 1196 | 1196 | 1196 | 0 |
| coinbase | 850 | 850 | 775 | 75 |
| bitstamp | 237 | 237 | 237 | 0 |
| okx | 1077 | 1077 | 1077 | 0 |
| kucoin | 876 | 876 | 876 | 0 |

| Hypothesis | Historical examples | Net winners | Gross winners turned into losses | Weighted average net % |
|---|---:|---:|---:|---:|
| momentum_05 | 476 | 51 | 143 | -2.38447% |
| cost_aware_momentum | 143 | 34 | 19 | -1.98782% |
| breakout | 470 | 41 | 148 | -2.26347% |
| dip_recovery | 163 | 26 | 50 | -1.84078% |

**Fees:** each venue's rate and source/status is machine-readable in wide_scan_report.json. All entries and exits subtract fees AND slippage each way.
**Caveat:** Coinbase and Bitstamp currently use high-cost unverified assumptions. OKX and KuCoin have varying jurisdictions/fee classes. No venue-specific profitability claim until tier/depth confirmed.
**No invented results:** an unavailable pair is marked unavailable, not validated. A validated pair with zero signals is not described as profitable.
**No lookahead:** signal closed bar N, hypothetical entry N+1, exit N+7; contiguous candles only. Historical testing is NOT prospective live paper trading.
