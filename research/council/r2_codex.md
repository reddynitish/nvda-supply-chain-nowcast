1. **Disagreements.** B’s switch to next-quarter guidance substitutes a harder, poorly benchmarked question for the original nowcast. ODM recognition lag alone does not establish predictive lead. B’s “expanding-window LOO” also needs correction: use chronological expanding windows, never future-quarter training. C’s June-parent/July-subset comparison proves no inconsistency because months differ. C’s unit-value idea deserves investigation, but “USD per server” overstates what customs measures. A’s narrowed project is defensible, but needs prospective forecasts to distinguish it from another retrospective Taiwan-sales regression.

2. **Differentiation: primary = public, pre-release forecast ledger; secondary = customs composition audit.**

   **(a) Comtrade:** HS 847150 covers processing units, excluding certain machines and systems; it is neither AI-specific nor a uniform server count. Product configuration, transfer pricing and classification can change value per unit independently of AI penetration. [UN classification](https://mdgs.un.org/unsd/classifications/ExpertGroup/EGM2011/AC234-23.PDF)

   Require consistent reporter, flow, HS revision, valuation and quantity coverage; verify `qtyUnitCode` denotes number, exclude missing/zero quantities, and flag estimated quantities. Do not divide total value by a denominator covering only some records. [Comtrade fields](https://comtradeplus.un.org/en/reference-tables?table=dataitem)

   “3–5 months” is not universal: publication varies by reporter. Comtrade retains revised datasets without a permanent vintage archive, so downloaded history cannot establish historical availability. [Availability guidance](https://uncomtrade.org/docs/data-availability/)

   Mexico assembly creates double counting **when successive supply-chain legs are summed**, not automatically when comparing mutually exclusive US import origins. Use US imports by origin only; do not add Taiwan→Mexico to Mexico→US. Origin also does not reveal component provenance. Label the result “processing-unit customs value per reported item,” not AI-server ASP. C’s quoted figures remain unverified.

   **(b) Ledger:** credible differentiation comes from forecasts published before disclosures, fixed deadlines, baseline comparisons and visible failures—not merely timestamping a model after prints.

   **(c) Physical test:** reject even the minimal version. One day/month cannot identify GPU cargo or validate economic relevance.

   **(d) Better:** attach each ODM surprise to a frozen NVDA forecast revision and explain its contribution. This makes the ledger useful to a PM without adding another feed.

3. **Final rulings.**

   **(i)** T2 predicts reported-quarter revenue. Score against both guidance midpoint and guidance plus expanding historical **mean percentage beat**, calculated using prior quarters only. Next-quarter guidance remains a separately labelled exploratory appendix; no target switching after results.

   **(ii)** T3 = approximately 18 pre-release company-month forecasts plus NVDA capstone. Six names include TSMC and Hon Hai, so do not call all 18 “ODM forecasts.” Three NVDA vintages are updates to one outcome, not three independent trials. Score normalized company errors and month-level aggregates.

   **(iii)** Keep Hon Hai as a control and separately reported forecast; exclude it from the core server basket. Other ODMs also have mixed exposure.

   **(iv)** Drop intra-month peer features from primary T1. TSMC EDGAR acceptance establishes availability of that filing, not every peer’s disclosure or earliest public availability. B also supplied the wrong TSMC CIK: **1046179**, not 1046184. Select revenue-bearing 6-Ks specifically. [SEC example](https://www.sec.gov/Archives/edgar/data/1046179/000104617926000447/tsm-revenue20260713.htm)

   **(v)** Use the Federal Reserve’s directly readable **H.10 Taiwan historical table**, successfully retrieved here without credentials. Average available daily observations; respect publication lag and missing values. FRED CSV and Frankfurter endpoint retrieval failed here, so neither earns “verified working” status. [Working H.10 source](https://www.federalreserve.gov/releases/h10/hist/dat00_ta.htm)

4. **Consolidated plan — eight lines:**  
   Scope: four server-exposed ODMs; TSMC upstream benchmark; Hon Hai control; no physical feeds.  
   Week 1: audit credential-free access, release evidence, exposure and fiscal calendar; freeze targets/baselines.  
   Week 2: assemble history; publish November forecasts before each issuer releases.  
   Week 3: chronological T1 evaluation; company errors, seasonal baseline and calendar sensitivity.  
   Week 4: frozen one-factor NVDA test against both guidance baselines; TSMC-only ablation.  
   Week 5: delay/revision sensitivity; time-box customs audit; discard if quantities fail checks.  
   Week 6: December forecasts; publish two-page memo, appendix, data provenance and ledger.  
   February: January forecasts, final NVDA vintage before earnings, then scored postmortem; confirm earnings date.

5. **8/10 as a research portfolio project.** Most likely failure: supplier data adds no forecast accuracy beyond seasonal patterns and NVDA’s habitual guidance beat. Preserve that result publicly; differentiation rests on demonstrated judgment and honest prospective scoring.