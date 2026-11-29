1. **Verdict: 5/10 as written; 8/10 after narrowing and honest execution.** I would interview the student after seeing credible out-of-sample results and a dated forecast—not because this plan lists many datasets. Currently it signals curiosity but weak prioritization. “One core signal” has expanded into aircraft tracking, computer vision, customs, border congestion and rental markets. A junior analyst’s job includes killing attractive distractions.

2. **Top five flaws and fixes:**

   **Statistical sample inflation.** Six firms × 90 months does not produce 540 independent economic observations. Firms share customers, cycles and calendar effects; overlapping YoY targets create serial dependence. Pre-AI history also differs from today’s business. **Fix:** split every firm on the same chronological boundaries; use expanding-window evaluation and month-block uncertainty estimates. Report company-level errors and an equal-weight aggregate. Treat pre-AI performance as robustness evidence.

   **T1 success does not establish T2 value.** Predicting Quanta sales can work while adding nothing to NVDA forecasts. “ODM revenue mostly lags” is also too categorical: recognition depends on product, contractual customer, delivery terms and acceptance. **Fix:** make incremental NVDA forecast accuracy the primary question; retain ODM forecasting as a diagnostic. Document exposure and plausible timing for each company. Freeze one lag specification before testing.

   **The point-in-time rules permit leakage.** The assumed tenth-day timestamp contradicts the acknowledged delayed releases. Current historical values can contain revisions; Comtrade observation months are not publication dates. An `as_of` test only enforces timestamps supplied to it. **Fix:** distinguish verified release dates, first-observed dates and assumed dates. Exclude unverifiable contemporaneous inputs from the main backtest. Treat reconstructed history as pseudo-real-time and test conservative release delays.

   **The benchmarks are too easy.** NVDA guidance may systematically understate realized revenue. Beating its midpoint need not demonstrate useful information. Leave-one-out also trains historical predictions using future regimes. **Fix:** use chronological expanding windows; compare against guidance midpoint, guidance plus expanding historical median beat percentage, and the same baseline plus your signal. Report dollar MAE, percentage error and quarter-by-quarter improvement. “Always predicts a beat” is the hit-rate benchmark.

   **Physical observability is mistaken for product identification.** Freighter departures do not identify GPU cargo. Sparse camera snapshots measure occupancy, which can increase when throughput falls. Neither identifies AI servers. BTS explicitly measures inbound crossing events, including repeated crossings by the same truck; its documentation also describes substantial publication delays. **Fix:** remove physical tracking from this project. A recent available row does not establish historical availability. [BTS methodology](https://www.bts.gov/explore-topics-and-geography/geography/border-crossingentry-data).

3. **Cut:** all ADS-B downloading and destination inference; YOLO, cameras, CBP waits and BTS; satellite construction; GPU rental logging; hyperscaler capex ingestion; historical consensus hunting. Drop Comtrade from model inputs; at most retain one contextual exhibit. Start with Wiwynn, Quanta and TSMC; add another name only for a documented exposure gap. Keep the two-page memo and a compact technical appendix rather than two overlapping reports.

   Also delete “these rules make the data acceptable to a hedge fund’s compliance team.” Public access alone does not establish licensing, permitted use or provenance.

4. **Add source verification and falsification, not another exotic feed.** Verified free, publicly readable additions: [TSMC’s historical financial calendar](https://investor.tsmc.com/english/financial-calendar), which lists dated monthly releases across years, and its [annual monthly-revenue tables](https://investor.tsmc.com/english/monthly-revenue/2025). Use these to cross-check FinMind and reconstruct release-day availability; calendar dates alone do not prove exact publication times.

   Add a “does the supplier basket contribute beyond TSMC alone?” ablation and a deliberately delayed-signal placebo. These establish whether the supposedly differentiated layer contributes anything.

   Add a manually sourced exposure ledger using the issuer materials already in scope: reported product mix, customer concentration, recognition policy and supporting quotation. Mark undisclosed exposure unknown; never invent AI weights.

5. **The essential chart:** chronological held-out NVDA quarters showing actual revenue minus guidance midpoint, the expanding historical-beat baseline, and your signal-augmented prediction—all in percentage points of guidance. Annotate forecast cutoff, regime and exceptional events. Include MAE and number of quarters improved. The decisive result is **incremental error reduction beyond habitual guidance conservatism**, with every failure visible.

6. **Biggest risk:** public supplier growth reflects a common boom already embedded in guidance; heterogeneous product exposure destroys the remaining signal. You finish with impressive correlations and no incremental information.

   Fallback: publish a rigorous dataset evaluation: “When Taiwan monthly sales fail to improve NVDA revenue forecasts.” Show release latency, vintage limitations, baseline dominance and explicit rejection criteria. That can earn an interview. Renaming failure “alpha” cannot. Distinguish earnings forecast accuracy from stock-return predictability throughout.

7. **Revised schedule:**

   Nov 30–Dec 6: freeze question, universe, horizons, benchmarks and rejection criteria; audit availability.  
   Dec 7–13: build minimal historical panel; capture November releases and provenance.  
   Dec 14–20: chronological T1 diagnostics; audit revisions, calendar effects and exposure.  
   Dec 21–27: expanding-window NVDA comparison; no feature search.  
   Dec 28–Jan 3: ablations, delay sensitivity, worst-quarter attribution; decide retain/reject.  
   Jan 4–10: finish memo, appendix and reproducibility checks; log December releases.  
   Jan 11–Feb 9: maintenance only; preserve frozen specification and forecast ledger.  
   Feb 10–13: incorporate available January releases; publish independently timestamped final forecast.  
   Confirmed earnings date, approximately Feb 24+: score forecast and publish postmortem within 48 hours.