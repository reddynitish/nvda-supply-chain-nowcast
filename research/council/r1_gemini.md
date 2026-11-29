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
