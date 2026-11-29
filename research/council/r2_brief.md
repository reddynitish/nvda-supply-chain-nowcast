ROUND 2 of a 3-reviewer council. You previously reviewed a student's hedge-fund alt-data project plan (NVDA supply-chain nowcast; constraints: solo, free, NO signup/NO API key sources, ~6 weeks, NVDA Q4 FY27 print ~2027-02-24). Below are all three anonymized round-1 reviews (A, B, C); one is yours. Do NOT write code or modify files. Web research allowed to verify claims.

The student's pushback you must address: "Everyone builds the Taiwan-sales project. I want something a little different and unique that stands out." All three reviews say cut the physical tracking (flights, border trucks, cameras). Reviewer C proposed Comtrade quantity -> unit value (USD per server unit by origin) as a mix proxy for AI servers.

DEBATE (max ~700 words, numbered):
1. Where do you DISAGREE with another reviewer? Name A/B/C and argue it.
2. Uniqueness question: what is the ONE differentiator that is both credible to a PM and feasible? Evaluate (a) Comtrade unit-value mix signal (check for flaws: HS 847150 definition, qty unit codes, revisions, lag, Mexico assembly double counting), (b) public live forecast ledger of Taiwan ODM monthly prints, (c) a minimal physical-tracking test, (d) anything better. Pick one primary + one secondary.
3. Resolve these splits with a final ruling: (i) T2 target = reported-quarter beat vs. guide+avg beat, or next-quarter guidance? (ii) T3 = one NVDA call, 3 vintage calls, or ~18 ODM print forecasts + NVDA capstone? (iii) Keep Hon Hai? (iv) Intra-month 'peers already reported' feature: drop or keep with TSMC 6-K EDGAR timestamps? (v) FX source without key that actually works.
4. Final consolidated plan in <=12 lines: scope, deliverables, schedule.
5. Score /10 of your consolidated plan, and the one thing most likely to sink it.

=== REVIEW A ===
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

=== REVIEW B ===
**1. Verdict: 5.5 / 10 as-is → 8.5 / 10 after revisions**
As-is, I wouldn’t auto-reject it—your point-in-time (`knowledge_ts`) discipline, pre-registration (`PREREG.md`), 1–2 parameter discipline, and dropping the fake "diversion detector" show good instincts. But I’d grill you for wasting 3+ weeks on unbacktestable Laredo traffic cameras, 480 GB of flight tarballs, and a crowded Taiwan channel check that misses *when* edge actually exists. Cut the engineering cosplay, fix the timing/FX/EDGAR plumbing, and you jump to an **8.5/10**: an immediate interview at a pod shop or alt-data vendor.

**2. Top 5 Flaws & Concrete Fixes**
1. **Stale & Late Timing (Trading Yesterday’s News):** Comtrade lags **3–5 months**—in Jan 2027 you’re seeing Aug–Oct 2026 flows, useless for monthly nowcasting. Worse, publishing T3 on **Feb 10–13** (after Jan Taiwan sales print) means Asia tech desks already priced that data 2 weeks before NVDA reports.
   * *Fix:* Demote Comtrade to a static 1-chart *structural proof* of the Taiwan→Mexico→US bypass. Publish T3 as **three frozen vintage calls** (*Dec 10*, *Jan 10*, *Feb 10*) and test T2 against **NVDA’s Q+1 guidance surprise**, where lagging ODM sell-through actually has theoretical lead.
2. **Broken Point-in-Time Plumbing (No Filing Timestamps or FX Source):** `FinMind`’s `TaiwanStockMonthRevenue` `date` field is the 1st of the reporting month—not the filing timestamp—so "peers already reported this month" cannot be backtested without look-ahead bias. Also, you mandate period-average TWD/USD FX in code rules, yet **no FX source exists in your table**.
   * *Fix:* Drop intra-month peer features from historical T1 (predict month $t$ strictly as of month-end $t$ before anyone files). Pull exact historical TWD/USD without keys via **FRED CSV** or **Frankfurter v2**, and use SEC EDGAR `acceptanceDateTime` for exact timestamps.
3. **Diluted Universe & Non-Stationary Targets:** Hon Hai (`2317`) is heavily consumer/iPhone assembly, diluting server signal. In T1, pooling 6 correlated ODMs inflates effective $N$ (true independent months ≈ 90, ~36 in the AI regime), while raw YoY breaks on Lunar New Year shifts and NVDA’s **14-week Q4 FY27** (+7.7% mechanical bump).
   * *Fix:* Separate pure-play AI server ODMs (Wiwynn, Quanta, Wistron, Inventec) from Hon Hai. Predict seasonally/LNY/working-day-adjusted MoM log momentum in T1; convert NVDA revenue and guidance to **$B/week run-rates** in T2.
4. **CV & Tarball Time Sink with Zero Backtest Power:** Running YOLO11n on TxDOT Laredo cameras + hand-labeling 200 frames + streaming ~150 days × 3.2 GB (~480 GB) of `adsb.lol` tarballs on a laptop will eat half your 6 weeks. Laredo moves 268k+ trucks/month mostly carrying autos/produce, and 2 months of live camera counts ($n=2$ monthly prints) cannot validate anything statistically.
   * *Fix:* Cut the entire physical CV/border/flight stack (see #3).
5. **Timeline Mismatch & Weak Commercial Hook:** Your 6-week sprint ends in early Jan, leaving a 6-week gap before Feb 24, and predicting NVDA from Taiwan sales alone asks a PM: *"Why wouldn't I just read Citi/Morgan Stanley's TSMC note on the 10th?"*
   * *Fix:* Frame the thesis around **Supply-Chain Conversion & Digestion** (upstream TSMC vs. downstream ODM rack shipments + NVDA inventory/purchase commitments) to predict *margin/guidance inflections*, and close the core build in 6 weeks with scheduled 2-hour live updates later.

**3. What to CUT**
* **TxDOT Laredo YOLO camera counter + 200-frame labeling:** Zero historical depth, high maintenance, overwhelmed by non-AI freight.
* **BTS border crossings, CBP wait times, & Earth Search Sentinel-2:** Macro nearshoring noise and scope creep.
* **adsb.lol 480 GB historical backfill & live tracker:** Noisy hobbyist feeder coverage; air cargo mixes phones, PCs, and e-commerce.
* **Vast.ai / RunPod / bestneoclouds GPU scraper:** Already excluded from your model, tiny retail sample (~7 H100 SXM offers on Vast), and RunPod GraphQL retires in early 2027.
* **Intra-month "peers already reported" feature & Hon Hai from the core AI-ODM index:** Removes un-auditable filing-date leakage and iPhone noise.

**4. What to ADD (Verified Free / No-Key / No-Signup)**
* **SEC EDGAR TSMC Form 6-K Timestamps (`data.sec.gov/submissions/CIK0001046184.json`):** TSMC files monthly revenue on Form 6-K with exact `acceptanceDateTime` to the second—giving you an ironclad PIT timestamp for both TSMC and hyperscaler (`MSFT`, `META`, `GOOGL`, `AMZN`) capex 8-K/10-Qs.
* **NVDA 10-Q/10-K Balance Sheet Ratios (`data.sec.gov/api/xbrl/companyfacts/` + 10-Q text):** Extract NVDA Inventory, Accounts Receivable, and Supply Purchase Commitments—the *internal* supply-chain bridge between TSMC wafers and ODM sell-through.
* **FRED Direct CSV (`https://fred.stlouisfed.org/graph/fredgraph.csv?id=DEXTAUS`) or Frankfurter v2 (`https://api.frankfurter.dev/v2/rates?base=USD&quotes=TWD`):** Solves your missing historical TWD/USD FX pipeline with zero keys.
* *(Optional 1-hour live sidebar)* **Greenhouse Public Job Board JSON (`boards-api.greenhouse.io/v1/boards/{coreweave,anthropic,xai}/jobs`):** Unauthenticated, zero-key tracking of AI datacenter/infrastructure hiring as a clean demand-side check instead of GPU spot scraping.

**5. Single Most Important Chart**
An **Out-of-Sample Revenue Run-Rate ($B/week) Surprise & Error-Attribution Plot** across all ~15 AI-era quarters: actual NVDA beat/miss vs. guidance midpoint alongside your 1-factor composite forecast, shaded by **product regimes (Hopper → Blackwell → Rubin)** and annotated with **TSMC-to-ODM spread / NVDA purchase commitments** explaining *why* transition quarters missed—paired directly below with an OOS RMSE & directional hit-rate table vs. naive guidance.

**6. Biggest Risk & Fallback**
* **Risk:** With $n \approx 15$ regimes-shifting quarters, NVDA’s own guidance incorporates internal CoWoS/backlog visibility better than public Taiwan ODM sales—so your T2 model fails to beat guidance out of sample.
* **Fallback:** Own it and publish **"Why Taiwan ODM Sales Fail as a Coincident NVDA Nowcast—and What They Predict Instead."** A rigorous PIT-audited null result proving *why* a famous Wall Street channel check fails (ODM sell-through lag + product mix + guidance endogeneity) while isolating residual alpha in T1 ODM surprises or Q+1 guidance skew is *more* hireable than a tortured backtest.

**7. Revised Week-by-Week Plan (Nov 30 → Feb 24+)**
1. **Wk 1 (Nov 30–Dec 6):** Repo, PIT schema + unit tests, FinMind (cached) + FRED `DEXTAUS` + EDGAR (`NVDA`, `TSM` 6-K, hyperscalers) loaders; lock `PREREG.md`.
2. **Wk 2 (Dec 7–Dec 13):** LNY/working-day/FX normalization, Comtrade static bypass chart, capture Nov Taiwan prints live (**Dec 10**), log T3 Vintage #1.
3. **Wk 3 (Dec 14–Dec 20):** Run T1 walk-forward backtest (pure-play AI ODMs vs. baselines) and finalize feature/regime diagnostics.
4. **Wk 4 (Dec 21–Dec 27):** Run T2 ($B/week run-rate & Q+1 guidance surprise), expanding-window LOO OOS, and NVDA 10-Q inventory/commitment attribution.
5. **Wk 5 (Dec 28–Jan 3):** Stress-test failure quarters, polish reproducible `make reproduce` pipeline, add optional 1-hour Greenhouse sidebar.
6. **Wk 6 (Jan 4–Jan 11):** Write 2-page PDF memo + 4-page research note; capture Dec prints (**Jan 10**) and tag T3 Vintage #2 (**core sprint complete**).
7. **Checkpoint (Feb 10):** 2-hour ingest of Jan prints → git-tag & hash final T3 call (range + invalidation triggers).
8. **Postmortem (~Feb 25):** Within 48h of NVDA Q4 print, append actual vs. 3 vintages and publish error postmortem.


=== REVIEW C ===
(Reviewer C, summarized faithfully.) Score 5/10 -> 8/10. Plan is ~40% core, 60% physical-tracking tourism.
Flaws: (1) T3 single NVDA call is a coin flip; NVDA nearly always beats midpoint. Fix: pre-register ~18 live ODM print forecasts (6 names x Nov/Dec/Jan prints, scored vs seasonal-naive MAE); NVDA call as capstone stated vs (guide + trailing avg beat). (2) T2 n~15 is descriptive not inferential; bootstrap CI, regime split; also forecast next-quarter guide since ODM sell-through lags NVDA. (3) Comtrade 3-5mo lag cannot nowcast Q4; backtest only. Taiwan = partner 490. Inconsistency: plan says US 8471 from Mexico $14.98B (Jun 2026) but 847150 alone from Mexico $20.16B (Jul 2026) - subset > parent, re-check. (4) Physical layer: Laredo trucks dominated by autos/produce; adsb.lol ~0.5TB; cut. (5) Story: pitch = auditable PIT nowcasting harness + public live ledger + one non-obvious mix signal.
Cut: TxDOT YOLO, CBP, BTS, adsb.lol history (maybe 1 day/month TPE->GDL/MEX appendix), Sentinel, RunPod; fold research note into memo.
Add: Comtrade qty -> unit values (Jul 2026 US 847150: Taiwan 179,015 units/$8.61B ~ $48k/unit; Mexico 1,047,841 units/$20.16B ~ $19k/unit) as AI mix proxy - check qtyUnitCode consistency; hyperscaler capex from EDGAR XBRL as guide-side signal; TSMC quarterly management report HPC share; Korea first-20-days exports (unverified script access). FRED fredgraph.csv returned HTML to curl - don't rely on it.
Key chart: 'when we knew it' live ledger: each pre-registered ODM forecast with commit date vs actual and seasonal-naive, cumulative MAE vs baseline, NVDA call as final point.
Risk: no skill vs seasonal-naive; fallback = pre-registered negative-result note + unit-value finding + reusable PIT harness.
