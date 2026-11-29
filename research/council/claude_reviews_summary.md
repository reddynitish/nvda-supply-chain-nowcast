# Fresh-Claude reviewer (no chat context): summary of rounds 1 and 2

## Round 1
- **Score:** 5/10 as written, 8/10 after changes. The plan is about 40% core and 60% physical-tracking tourism.
- **T3:** a single NVDA call is a coin flip. Instead, pre-register about 18 live forecasts of the ODM monthly prints, and make the NVDA call a capstone measured against guide plus average beat.
- **T2:** with n≈15 it is descriptive, not inferential. Use a bootstrap CI and a regime split.
- **Comtrade:** lags 3–5 months, so use it only in the backtest. Query Taiwan as partner 490.
- **Cut:** cameras, CBP, BTS, adsb.lol, Sentinel and RunPod.
- **New idea:** Comtrade quantity → unit value (USD per item) as a proxy for AI-server mix.
- **Key chart:** a "when we knew it" live ledger.

## Round 2 (data re-pulled)
US imports, `847150` (`qtyUnitCode` 5 = number of items):

| Partner | Month | Value | Units | Per unit |
|---|---|---|---|---|
| Mexico (484) | Jun 2026 | $13.62B | 1,139,963 | ~$11.9k |
| Mexico (484) | Jul 2026 | $20.16B | 1,047,841 | ~$19.2k |
| Taiwan (490) | Jun 2026 | $7.57B | 217,169 | ~$34.9k |
| Taiwan (490) | Jul 2026 | $8.61B | 179,015 | ~$48.1k |

**Corrections:**
- The round-1 "inconsistency" was the reviewer's own error: it compared different months.

**Mirror check fails on units:**
- Mexico's reported June exports to the US are $14.63B and 660,535 units. The US records 1.14M units.
- Values agree within 7%; units differ by 1.7x.

**Quantity coverage:**
- Monthly quantity is missing through 2015.
- It is present 2016–2021, missing for all of 2022 (the HS2022 switch), and resumes from 2023.
- The latest month is Aug 2026 (about 3 months of lag), which leaves roughly 44 usable AI-era months.

**Trend:**
- Taiwan: about $7.1k per unit in Jan 2024 vs. $52.9k in Aug 2026.
- Mexico: about $3.2k vs. $20.7k.
- Value rose about 10x while units rose only about 1.3x.

**Other source checks:**
- **FX:** Frankfurter v2 works with daily TWD history back to at least 2018. v1 has no TWD, and FRED returned an empty body to curl.
- **TSMC CIK:** 1046179. Its 6-K `acceptanceDateTime` is about 20:00 Taipei time, hours after the TWSE release, so it only gives a conservative upper bound.

**Rulings:**
- **Primary differentiator:** the public pre-registered ledger.
- **Secondary:** a unit-value exhibit, with caveats. Not a model input.
- **Hon Hai:** keep in the ledger, but leave it out of the NVDA composite.
- **"Peers already reported" feature:** drop it.
- **T2 target:** the reported quarter vs. guide plus expanding median beat, as % of guide on a per-week run-rate. The next-quarter guide is secondary.
- **Score:** 8/10.
- **What would sink it:** missing the first pre-registration deadline.
