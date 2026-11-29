### A. Verdict: Is This Worth Building?

**As pitched, no — a PM will view it as a well-packaged student trope.** "Taiwan monthly sales → NVDA" is the most crowded channel check in global equities. Sell-side Asia tech desks blast TSMC, Hon Hai, Quanta, Wiwynn, and Wistron prints within an hour of the 10th-of-the-month deadline, and every pod already runs a cleaned version internally.

To impress a fundamental-quant PM, the project cannot be "look, TSMC correlates with NVDA ($R^2 = 0.98$)." It stands out only if you:
1. **Solve the hard plumbing:** True point-in-time (PIT) ingestion, TWD/USD FX alignment, Lunar New Year / working-day calendar adjustment, and capturing the **Taiwan → Mexico → US** rack-assembly bypass.
2. **Test the right target:** Predict **surprise vs. NVDA guidance** (and supplier earnings surprises), not raw revenue levels.
3. **Document failures honestly:** Show *exactly* where the relationship broke during Hopper → Blackwell → Vera Rubin NVL72 (just launched in Q3 FY27, reported Nov 17, 2026 at $107.6B DC revenue).

---

### B. Statistical Reality

* **Sample size trap:** From Q1 FY24 through Q3 FY27, NVDA has only **15 AI-era quarters**, spanning three hardware regimes (Hopper, Blackwell, Vera Rubin). You **cannot** fit regularized ML or multi-factor OLS on $N=15$ without severe overfitting.
* **What can be tested:** Level regressions are spurious trend-chasing. Use **expanding-window leave-one-out / walk-forward tests** with at most **1–2 parameters** (e.g., an equally weighted or market-cap/AI-beta-weighted composite of ODM + customs QoQ acceleration), evaluated on directional hit rate and RMSE vs. a naive AR(1)/guidance baseline.
* **Better targets:**
  1. **NVDA DC revenue surprise vs. NVDA's prior-quarter guidance midpoint** (100% PIT, free via SEC 8-K/10-Q filings).
  2. **Expand $N$ via the suppliers:** Predict **10–15 Taiwan AI server/component names' monthly revenue or quarterly earnings surprises** ($N > 1,000$ firm-months) from upstream TSMC/customs/component prints.
* **Free PIT consensus?** **No.** Finnhub (`finnhub.io`), FMP (`financialmodelingprep.com`), and Alpha Vantage (`alphavantage.co`) free tiers do not give historical PIT estimate revision snapshots; Estimize/Zacks/FactSet are paywalled. **Workaround:** Use NVDA guidance midpoint for the backtest, and start snapshotting daily free consensus from today for your live Q4 FY27 pre-registered call.

---

### C. Data Source Verification (as of Nov 2026)

| Source | Free & Programmatic? | Verified Endpoints, Limits & PIT Traps |
| :--- | :--- | :--- |
| **TWSE / MOPS Monthly Revenue** | **Yes (with workarounds)** | Official TWSE OpenAPI (`https://openapi.twse.com.tw/v1/opendata/t187ap05_L`) is free/no-key, **but only returns the latest month** and lacks exact per-company filing timestamps (statutory deadline is the 10th). For history, parse MOPS legacy Big5 HTML (`https://mopsov.twse.com.tw/nas/t21/sii/t21sc03_{ROC_Year}_{Month}.html`) or use FinMind (`https://api.finmindtrade.com/api/v4/data`, `TaiwanStockMonthRevenue`, ~300 req/hr free). **Trap:** Restatements overwrite history silently. |
| **Taiwan Customs / MOF** | **Partially (clunky)** | Preliminary headline data drops in ~6 working days; detailed 11-digit CCC (first 6 = HS `847150`, `847180`, `847330`, `854231`) drops mid-month. `https://portal.sw.nat.gov.tw/APGA/GA28E` and `https://web.customs.gov.tw` are interactive query portals (CSV/Excel export), not clean historical REST APIs; `https://data.gov.tw` hosts macro aggregates. |
| **UN Comtrade** | **Yes, but too slow** | `https://comtradeapi.un.org/public/v1/preview/C/A/HS` is keyless (500 records/call); free registered keys give 100k records/call, 500 calls/day. **Dealbreaker:** Monthly reporting lags **1–3+ months** (many SEA hubs lag longer), making it useless for pre-earnings nowcasting. |
| **US Census Trade API** | **Yes** | `https://api.census.gov/data/timeseries/intltrade/imports/hs` (free API key; filter `I_COMMODITY=847150`). **Lag:** FT-900 releases **34–36 calendar days** post-month-end (with prior-month revisions + 3-year annual revisions every June). |
| **GPU Clouds** | **Free with API keys** | **None are anonymous:** Vast.ai (`https://console.vast.ai/api/v0/bundles`), Lambda (`https://cloud.lambdalabs.com/api/v1/instance-types`), TensorDock (`https://dashboard.tensordock.com/api/v2/instances`), Shadeform (`https://api.shadeform.ai/v1/instance_types` — aggregates 30+ clouds), and RunPod (`https://api.runpod.io/v2`; note `https://api.runpod.io/graphql` is deprecated) all require free account keys. |
| **GPU Indices** | **Freemium / Paywalled** | **Ornn AI** (`https://api.ornnai.com`) offers free anonymous endpoints (`/api/gpu-types-free`, `/api/gpu/:gpuName`, `/api/daily-index`) with **3 months** of daily history for 6 GPUs (H100, H200, B200, etc.); deeper history is ~$500+/mo. **Silicon Data** (`https://silicondata.com`) and **SemiAnalysis** (`https://semianalysis.com`) APIs are strictly enterprise-paywalled. |

---

### D. Biggest Holes / Ways It Fails

1. **The Mexico Bypass:** Foxconn and Taiwan ODMs shifted massive GB200/NVL72 rack integration to Mexico. Taiwan exports boards/chips (`854231`/`847330`) to Mexico rather than finished servers (`847150`) directly to the US—breaking naive Taiwan server export trackers unless paired with **US Census `847150` imports from Mexico**.
2. **Revenue Recognition Mismatch:** TSMC recognizes wafer revenue months before NVDA ships; ODMs recognize rack revenue on hyperscaler acceptance, creating 1–2 quarter lead/lag jitter—especially during Blackwell/Rubin rack yield bottlenecks.
3. **Non-NVDA Contamination:** TSMC (~Apple/mobile), Hon Hai (~iPhones), and Quanta/Wistron (notebooks, AWS Trainium/Google TPU servers) dilute raw top-line signals.
4. **Neoclouds ≠ Hyperscalers:** Vast.ai/RunPod reflect fragmented retail spot markets. In Q3 FY27, hyperscalers were **$60.1B of NVDA's $107.6B DC revenue** on multi-year capex plans; falling spot H100 prices often reflect older SKU supply or neocloud financing dynamics, not NVDA shipment cuts.
5. **ASP/Mix Regime Breaks:** Shifting from chip/HGX sales to rack-scale NVL72 (Blackwell → Rubin) changes revenue per unit and customs weight-to-dollar ratios overnight.

---

### E. Sharpest Pivot & Ranked Alternatives

1. **Rank 1 (Best Alternative — Pure Quant Alt-Data):** **US Airlines / OTAs Revenue Surprise Nowcast via TSA + BTS/FAA Data.** Scrape daily TSA throughput (`https://www.tsa.gov/travel/passenger-volumes`) + EIA jet fuel (`https://eia.gov/opendata`) + SEC XBRL (`https://data.sec.gov/api/xbrl`) across 6–8 airlines over **30+ quarters ($N \approx 200+$)**. Clean PIT daily timestamps, zero FX/HTML-encoding mess, real cross-sectional panel backtest, and directly tradable.
2. **Rank 2 (Sharpest Version of the NVDA Idea):** **Cross-Border AI Capex Supply-Chain Nowcast (Drop Comtrade & GPU Scraping as Primary Signals).** Pair **Taiwan MOPS/FinMind (TSMC + pure-play ODMs like Wiwynn/Aspeed/Quanta) + Taiwan/US Census HS `847150`/`854231` (including Mexico)** to predict (a) **ODM quarterly revenue surprises** ($N > 100$ firm-quarters) and (b) **NVDA DC beat/miss vs. guidance** with a strict 1-factor composite. Keep Ornn/Shadeform only as a live-tracked utilization sidebar.

---

### F. 4–6 Week Build Plan & Deliverables (One Person)

* **Week 1 (PIT Data Plumbing):** Build idempotent scrapers/loaders in Python with explicit `period_end` and `knowledge_date` columns (FinMind/MOPS + hard-coded 10th-of-month rule, US Census `847150` by partner Taiwan/Mexico, Taiwan Customs CSV exports, SEC `data.sec.gov` NVDA guidance/actuals).
* **Week 2 (Calendar, FX & Disaggregation):** Convert TWD→USD using PIT monthly average FX; run X-13/STL or working-day + Lunar New Year adjustments; isolate AI-levered suppliers (e.g., Wiwynn, Aspeed) from consumer-heavy conglomerates (Hon Hai).
* **Week 3 (Live Collectors + Honest Backtest):** Stand up daily cron polling Ornn (`api.ornnai.com`) + Shadeform (`api.shadeform.ai`). Run expanding-window OOS backtest on supplier surprises and NVDA DC surprise-vs-guidance. Log every regime break.
* **Week 4 (Write-Up & Pre-Registration):** Publish a **timestamped pre-registered Q4 FY27 NVDA call** (e.g., GitHub release/Substack hash before earnings).

**What a Hiring PM Actually Reads:**
* **1–2 Page PDF Investment Memo** (executive summary, PIT data-lag diagram, OOS hit-rate/RMSE table vs. naive guidance baseline, *explicit failure modes*, and the live Q4 FY27 forecast + invalidation triggers). **Skip the Streamlit dashboard.**
* **Clean GitHub Repo:** Reproducible `Makefile`/pipeline, unit tests asserting `knowledge_date <= prediction_date` (proving zero look-ahead bias), and one concise results notebook.
