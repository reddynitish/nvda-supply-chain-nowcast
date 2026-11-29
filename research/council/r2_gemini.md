**1. Disagreements**
* **With A:** Cutting *both* Comtrade inputs and hyperscaler capex while shrinking the basket to 3 Taiwan names leaves a generic sell-side channel check that fails the student's uniqueness need. Also, A's reported-quarter beat target ignores that ODM assembly/billings lag NVDA silicon shipments.
* **With B:** Two technical bugs plus scope drift: (1) TSMC’s SEC EDGAR CIK is **`0001046179`**, not `0001046184`; (2) B’s Greenhouse job-board sidebar is another unbacktested distraction, and 3 correlated vintage calls on one NVDA print is still effectively $n=1$.
* **With C:** Making Comtrade unit-value a live/backtest model feature is a trap (3–5 month lag, un-timestamped revisions, unit-definition noise). Keeping Hon Hai (`2317`) dilutes pure AI-server signal with consumer/iPhone assembly, and even 1 day/month of `adsb.lol` is pointless tourism.

**2. Uniqueness Evaluation & Choice**
* **(a) Comtrade HS 8471.50 unit-value mix:** Covers standalone ADP processing units (excluding laptops `8471.30` and all-in-ones `8471.41`). Even after filtering `qtyUnitCode=5` (number of items, vs. `8` = kg) and `motCode=0`/`customsCode=C00`/`partner2Code=0` to prevent query duplication, customs "units" mix bare 1U boards with populated NVL72 racks. Worse: 3–5 month publication lag, un-versioned retroactive revisions, and **Taiwan→Mexico→US double counting** (Taiwanese boards exported to Mexico re-enter US import totals inside finished Mexican racks). *Verdict: 1 static structural exhibit only; never a model input.*
* **(b) Public live forecast ledger of Taiwan ODM prints:** Git-tagged predictions before each monthly print across pure-play AI ODMs + TSMC, scored OOS against seasonal-naive MAE. *Verdict: credible, zero-key, turns $n=1$ NVDA event risk into ~12–15 true OOS trials.*
* **(c) Minimal physical tracking:** Zero historical backtest and unidentifiable cargo (autos/produce/phones). *Cut.*
* **(d) Better angle (Supply-Chain Conversion Bridge):** Combining the **TSMC-vs-ODM spread** with **NVDA 10-Q XBRL inventory/purchase commitments** and **hyperscaler capex** to model wafer-to-rack conversion lag and $Q+1$ guidance inflections.
* **Pick:** **Primary = (b)** Public PIT live ledger of monthly ODM + TSMC prints. **Secondary = (d)** TSMC-to-ODM conversion & NVDA commitment bridge (+1 static Comtrade bypass chart).

**3. Final Rulings**
* **(i) T2 target:** Primary = **next-quarter ($Q+1$) revenue guidance surprise** in **$/week run-rates** (normalizes NVDA’s 14-week Q4 FY27). Reported-quarter ($Q$) benchmark = **guidance midpoint + expanding trailing median beat** (never raw midpoint).
* **(ii) T3:** **~12–15 pre-registered monthly ODM + TSMC print forecasts** (4–5 names × Dec/Jan/Feb prints) **+ 3 frozen NVDA Q4 FY27 capstone vintages** (Dec 12, Jan 12, Feb 12) benchmarked against guidance + trailing median beat.
* **(iii) Hon Hai (`2317`):** **Drop from core index** (use **TSMC `2330`, Quanta `2382`, Wiwynn `6669`, Wistron `3231`**, optionally Inventec `2356` with documented AI exposure). Keep Hon Hai only as a 1-line dilution ablation.
* **(iv) Intra-month peer feature:** **Drop from historical T1** (predict month $t$ strictly as of month-end $t$ to prevent FinMind filing-order leakage). Use **SEC EDGAR TSMC Form 6-K `acceptanceDateTime` (`CIK 0001046179`)** + TSMC’s calendar solely to audit TSMC’s exact PIT timestamps for T2/T3.
* **(v) No-key FX source:** **Frankfurter v2** (`api.frankfurter.dev/v2/rates?base=USD&quotes=TWD`, which supports TWD in v2 with zero key) as primary; **FRED `fredgraph.csv?id=DEXTAUS`** only as a cross-check using browser `User-Agent` + `--http1.1` (default `curl` can get HTML/WAF blocks).

**4. Final Consolidated Plan**
* **Scope:** Pure-play Taiwan AI-ODM + TSMC panel (`PREREG.md`), LNY/day-count/Frankfurter-FX normalized, paired with EDGAR NVDA 10-Q commitments + hyperscaler capex and 1 static Comtrade HS 847150 bypass chart; zero cameras/flights/GPU scraping.
* **Deliverables:** Reproducible Python/PIT pipeline; public Git-tagged live forecast ledger (~12–15 ODM prints + 3 NVDA vintages); 2-page PM memo + technical appendix anchored on the OOS ledger & $/week error-attribution chart.
* **Wk 1 (Nov 30–Dec 6):** Lock `PREREG.md`, PIT schema/tests, FinMind/Frankfurter/EDGAR (`CIK 0001046179`, NVDA, hyperscalers) loaders.
* **Wk 2 (Dec 7–13):** LNY/FX normalization, Comtrade static bypass chart, log **Dec 10** live prints + **NVDA Vintage #1**.
* **Wk 3 (Dec 14–20):** Walk-forward T1 backtest (MoM momentum vs. seasonal-naive), exposure audit, Hon Hai dilution ablation.
* **Wk 4 (Dec 21–27):** T2 expanding-window $/week run-rate & $Q+1$ guidance tests + NVDA 10-Q commitment attribution.
* **Wk 5 (Dec 28–Jan 3):** Delay-placebo & TSMC-only ablations; worst-quarter postmortems; freeze spec.
* **Wk 6 (Jan 4–11):** Finalize memo/appendix + `make reproduce`; capture **Jan 10** prints + **NVDA Vintage #2** (core build done).
* **Feb 10–13 & ~Feb 25:** 2-hour update on Jan prints + **NVDA Vintage #3**; score final print & publish 48h postmortem.

**5. Score & Biggest Risk**
* **Score:** **8.5 / 10** (disciplined, non-generic, auditable).
* **Most likely to sink it:** **Guidance endogeneity over $n \approx 15$ AI quarters**—NVDA’s own backlog/CoWoS visibility already prices what public Taiwan sales show, leaving zero T2 alpha over `guidance + trailing median beat` (mitigated if the student pre-commits to publishing a clean falsification + T1 live-ledger win rather than p-hacking).
