You are one member of a 3-model review council (others: different AI labs). You are a senior hedge-fund alternative-data PM who has hired junior alt-data analysts. Review the PLAN below brutally and concretely. Do NOT write code. Do NOT modify files. You may do web research to verify claims.

CONTEXT
- Author: a student, solo, wants ONE portfolio project to get hired as an alt-data / investment research analyst at a hedge fund (Point72, Millennium, Citadel, Balyasny-type) or an alt-data vendor.
- Hard constraints: only free, open, NO-SIGNUP, NO-API-KEY sources. Solo, ~6 weeks of work. Laptop (Apple Silicon Mac).
- Today 2026-11-29. NVDA Q4 FY27 guide $130B ±3% (14-week quarter); report est. ~2027-02-24. Q3 FY27: revenue $115.8B, Data Center $107.6B.
- Sources were live-probed this week; statuses in the plan are real.

ANSWER (max ~900 words, numbered, specific):
1. Verdict: would this project make you want to interview the student? Score /10 as-is, and what score after your changes.
2. Top 5 flaws (stats, data, timing, scope, story). For each, a concrete fix.
3. What to CUT (scope too big for 6 weeks solo?). Be specific.
4. What to ADD that is free/no-signup and would materially raise quality or uniqueness. Verify any source you propose.
5. The single most important result/chart the final memo must contain.
6. Biggest risk the project produces nothing interesting, and the fallback that still makes it a good portfolio piece.
7. Revised week-by-week plan (Nov 30 → Feb 24+) in <=10 lines.

PLAN:
# NVDA Supply-Chain Nowcast: Verdict and Build Plan

Reviewed 2026-11-26 by Claude, Codex (GPT) and Antigravity (Gemini), each working separately and checking data sources live.

## Verdict

**Worth building, but not as pitched.** All three reviewers reached the same conclusion on their own.

- "Taiwan monthly sales → NVDA" is the most crowded channel check in equities. Sell-side Asia tech desks publish the prints within an hour, and every pod has a cleaned version. A PM won't be impressed that the data correlates with NVDA.
- What *does* impress: a precise hypothesis, a point-in-time information set you can audit, beating dumb baselines out of sample, explaining the quarters you got wrong, and a **dated call made before the print**.
- The three-chokepoint version is three projects joined by an untested link to revenue. Cut it to **one core signal, one cross-check and one live sidebar**.

## Holes in the original idea

1. **The supply chain runs in a different order than the pitch assumes.** TSMC wafers → NVDA sells GPUs/boards to the ODMs (NVDA books revenue here) → the ODMs build racks and book revenue when hyperscalers accept them. So **ODM revenue mostly lags NVDA revenue.** It measures sell-through and digestion, which matters for NVDA's *guidance*. It is not a 1–2 month lead on NVDA's reported quarter. TSMC is the upstream lead.
2. **Mexico bypass.** GB200/NVL72 racks are integrated in Mexico. Taiwan ships boards (`854231`/`847330`) to Mexico, not servers (`847150`) to the US. Taiwan server exports alone miss this route, so pair them with Comtrade data on US imports from Mexico and Taiwan.
3. **HS codes don't identify GPUs.** `8471`/`8542` at 4 digits are very broad. Even `847150` covers all servers.
4. **Tiny sample.** NVDA has about 15 AI-era quarters across three product regimes (Hopper → Blackwell → Rubin). A model with many features is overfitting by construction. Use at most 1–2 parameters.
5. **Free point-in-time consensus doesn't exist.** The free tiers of FMP, Finnhub and Alpha Vantage return today's consensus, not past snapshots. Fix: use **NVDA's own guidance midpoint** as the baseline. It's free and genuinely point-in-time, because it's in each earnings release.
6. **Q4 FY27 has 14 weeks** (an extra week, per NVDA's guidance). A naive seasonal model will be wrong by roughly 1/13.
7. **GPU rental marketplaces are retail spot markets.** Vast.ai currently lists about 7 rentable H100 SXM offers. Hyperscalers were $60.1B of the $107.6B Data Center revenue in Q3 FY27. Falling spot prices can mean more supply *or* weaker demand. The premise that this has no history is also wrong: SemiAnalysis, Silicon Data and Ornn sell indices, and CME/ICE list GPU futures on them.
8. **The Comtrade "diversion detector" is cut.** Taiwan isn't a Comtrade reporter (verified: 0 rows). Southeast Asian hubs report months late, and HS codes can't support a diversion claim. Flagging "smuggling" from HS aggregates also puts your reputation at risk.

## Data sources: no signup, no keys (live-probed 2026-11-29)

Rule: only use sources that need no account, no key and no payment.

**Works:**

| Source | What it gives | History | Probe result |
|---|---|---|---|
| FinMind `TaiwanStockMonthRevenue` | Monthly sales of TSMC, Quanta, Wiwynn and others | 2018 → now | ✅ Wiwynn rows through Oct 2026 |
| TWSE OpenAPI `t187ap05_L` | Latest month's sales for all listed companies | Latest month only, so snapshot it daily from the 1st to the 10th | ✅ |
| UN Comtrade public preview | **US imports of `847150` (servers) from Taiwan** ($8.61B in Jul 2026), **US imports of `8471` from Mexico** ($14.98B in Jun 2026), **Mexico imports of `847330` (server boards) from Taiwan** ($3.48B in Jun 2026) | Years | ✅ Lag is about 3–5 months. Max 500 rows per call. Replaces Census, which now needs a key. |
| SEC EDGAR XBRL (`data.sec.gov`) | NVDA actual revenue; big tech capex (`PaymentsToAcquirePropertyPlantAndEquipment`) | Years | ✅ Needs only a User-Agent header |
| BTS border crossings (`data.bts.gov` dataset `keg4-3bc2`) | Monthly truck crossings at Laredo, El Paso and Otay Mesa | 1996 → Oct 2026 | ✅ Laredo Oct 2026: 268,861 trucks |
| CBP border wait times (`bwt.cbp.gov/api/bwtnew`) | Live commercial truck lane waits and lanes open | Live only, so log it | ✅ |
| TxDOT ITS cameras, Laredo district (`its.txdot.gov/its/District/LRD/cameras`) | 116 public traffic cameras, including roads to the World Trade Bridge truck crossing | Live only, so log counts | ✅ Page loads with no key. The snapshot endpoint still has to be read from the page's network calls. |
| adsb.lol live API (`api.adsb.lol/v2/point/...`) | Live aircraft near Taoyuan airport | Live | ✅ 11 aircraft at probe time |
| adsb.lol history (GitHub `adsblol/globe_history_2025` and `_2026`) | Full daily global flight traces | 2023 → yesterday | ✅ About 3.2 GB per day, so process one day at a time, keep only Taoyuan freighter departures, then delete. |
| OpenSky `/states/all` (anonymous) | Live aircraft positions | Live only | ✅ History needs an account, so use adsb.lol instead |
| Vast.ai `/api/v0/bundles` | GPU rental offers and prices | Live | ✅ |
| RunPod GraphQL `gpuTypes` | GPU prices and stock status | Live | ✅ Until it's retired in early 2027 |
| bestneoclouds GPU price index CSV | Weekly median price per GPU type across about 12 providers | Short (from Nov 2026) | ✅ Open CSV |
| Earth Search STAC (AWS, Element84) | Sentinel-2 / Landsat images (construction stretch goal) | 2015 → now | ✅ |
| Python `holidays` package (open source) | Taiwan and Mexico holidays | n/a | `pip install holidays` (not installed yet) |

**Blocked or needs signup, so dropped:**

| Source | Problem |
|---|---|
| Taiwan Freeway Bureau toll-gate data `M03A` (`tisvcloud.freeway.gov.tw`) | Connection times out from outside Taiwan. The same happens on `1968.freeway.gov.tw` and the customs portal, which looks like an IP block on foreign traffic. |
| TDX (Taiwan camera list) | Requires an API key (returns 401) |
| Taiwan MOF customs portal | Times out (same apparent block) |
| MOPS archive | "FOR SECURITY REASONS" block |
| US Census trade API | Requires a key now |
| OpenSky history | Requires an account |
| Shadeform, Lambda, RunPod REST v2 | Require keys |
| Taoyuan airport website | Returns 403 to scripts. Try a browser-based fetch later; if that's blocked too, drop it. |
| Nager.Date | No Taiwan coverage |
| TensorDock | 404 |

What this means: **the Taiwan-side physical data (highway trucks, Taiwan cameras) is not reachable without breaking the rules, so physical tracking moves to the legs we can see**: planes leaving Taiwan (adsb.lol), goods arriving in Mexico and the US (Comtrade), and trucks crossing from Mexico into the US (BTS, CBP, TxDOT cameras).

## Project: three tiers

**T1: Taiwan AI-ODM monthly print nowcast (the statistical core).**
- Panel: Wiwynn, Quanta, Wistron, Gigabyte, Hon Hai, Inventec, plus TSMC as an input. That gives about 6 names × about 90 months, so hundreds of observations instead of 15.
- Target: each company's monthly revenue YoY, forecast *before it is published*, compared with seasonal-naive and trend baselines.
- Inputs known at forecast time: prior prints, TSMC, peers that have already reported this month (companies file on different days from the 1st to the 10th), lagged Comtrade flows (US imports from Taiwan and Mexico, Mexico imports of server boards from Taiwan), and Taoyuan freighter departures.
- Feasibility gate: you need actual filing dates for "peers already reported" to work. If history lacks them, use only inputs from prior months.

**T2: NVDA revenue vs. its own guidance (the narrative bridge).**
- n ≈ 15. Target: actual revenue minus the guided midpoint. Data Center is about 93% of revenue, and guidance covers total revenue, so the target is total revenue; say that explicitly.
- Signal: a 1-factor composite (TSMC plus AI-ODM momentum over the quarter's months).
- Show every quarter, leave-one-out results, and a breakdown of where the errors came from. Report the hit rate on beat size, not a Sharpe ratio.

**T3: Pre-registered live call on Q4 FY27 (the hiring hook).**
- Guide is $130.0B ±3%. The print is expected around **2027-02-24** (estimated; NVDA hasn't announced the date).
- Taiwan prints for Nov, Dec and Jan arrive on Dec 10, Jan 10 and Feb 10, all before the print.
- Publish a git-tagged, hashed forecast with a range and invalidation conditions about 2 weeks before. Post a postmortem within 48 hours, whatever happens.

**Sidebar: GPU rental logger.**
- Hourly snapshots from Vast and RunPod GraphQL (both no key), plus the weekly bestneoclouds CSV.
- Present it as a *market-structure observation* (H100 vs. H200 vs. B200 spread, and how availability decays), checked against Ornn. It is not an input to the revenue model.

## Physical tracking layer: following goods from Taiwan to the US (no signup, revised 2026-11-29)

Goal: measure physical movement at each step (factory area → airport → plane → Mexico → US border) and test whether it moves ahead of the Taiwan sales prints.

**How others did it:**
- **RhodyCarCounter:** runs YOLO on state traffic-camera snapshots to count cars.
- **Statistics Canada:** turned public traffic-camera APIs into an economic activity indicator.
- **CMU:** counted trucks in satellite images to predict truck traffic.
- **Standard toolkit:** Ultralytics YOLO (detects vehicles) + ByteTrack (keeps an ID per vehicle within one camera) + Roboflow `supervision` (`LineZone`/`PolygonZone` counting).

**Data layers (no signup):**

| Leg | Source | History? | What we measure |
|---|---|---|---|
| Taiwan → sky | adsb.lol daily history (GitHub) + live API | Yes, 2023 → now | Freighter departures from Taoyuan (RCTP) by airline, aircraft type and destination: US hubs (ANC, LAX, ONT, DFW, ORD) and Mexico (GDL, MEX). Extra and charter flights matter most. |
| Taiwan → Mexico (goods) | Comtrade: Mexico imports `847330` and `854231` from Taiwan | Yes, monthly, 3–5 month lag | Server boards and chips going into Mexican rack assembly |
| Mexico → US (trucks) | BTS monthly truck crossings (Laredo, El Paso, Otay Mesa) | Yes, 1996 → now | Truck volume over the border, the backtestable series |
| Mexico → US (trucks, live) | CBP commercial lane waits + TxDOT Laredo cameras running our truck counter | Live only, so start logging now | Weekly truck index at the World Trade Bridge approach |
| Arrival | Comtrade: US imports `847150`/`8471` from Taiwan and Mexico | Yes, monthly | Dollar value of servers arriving |

The Taiwan side (highway trucks, Taiwan cameras, the airport website) is dropped: those sites block access from outside Taiwan or need keys. See the data sources section above.

**Picking where to watch:**
1. Flights: filter adsb.lol traces to departures from RCTP by freighters (747F, 777F, A350F types; operators China Airlines, EVA, Cathay, FedEx, UPS, Atlas, Kalitta, Polar).
2. Border cameras: TxDOT Laredo district cameras on the roads to the World Trade Bridge (FM 1472 / Mines Rd, IH-35) and the Colombia Bridge.
3. Controls: cameras on Laredo commuter roads that aren't truck routes, and US-Canada truck crossings in BTS (so general freight cycles don't look like AI).

**Camera counter (one script, run around the clock):**
- Every 10–30 s, pull a snapshot from each chosen TxDOT camera.
- Run YOLO11n to find vehicles; keep trucks, sorted into large and small by box size.
- Count trucks inside a polygon zone, because snapshots are too far apart to track vehicles crossing a line.
- Write `camera_id, ts, n_large, n_small` to SQLite. **Store counts only, never images.**
- Check accuracy: hand-count about 200 frames and report the detector's error rate.

**Flight counter (batch):**
- For each day of adsb.lol history: download (~3.2 GB), stream-filter to aircraft that took off from RCTP, then delete the raw files.
- Keep `date, icao24, callsign, type, operator, dest_guess`.
- Start with one day per week for 2023–2026 (about 150 days), then fill in more if the signal looks real.

**Rules (these also make the data acceptable to a hedge fund's compliance team):**
- Use only public, no-signup sources.
- Count vehicles; never read license plates or follow one vehicle across cameras.
- Store no images.
- Track aircraft only by their public broadcast; never track people.

**Test:**
- Build weekly series: freighter departures (Taiwan → US/MX), Laredo truck crossings and Comtrade flows. Adjust for weekday, holidays (Lunar New Year, Mexican holidays) and weather.
- Check that they move ahead of, or with, the ODM monthly sales and NVDA revenue.
- The camera counts get only a few months of live history, so report them as a live check, not a proven signal.

**Order:** day 1, start the live loggers (CBP waits, TxDOT camera counter, adsb.lol live, GPU prices) → week 1, the BTS + Comtrade loaders → week 2, the adsb.lol history batch job → week 4, correlation tests alongside T1.

Sources: [RhodyCarCounter](https://github.com/heathhenley/RhodyCarCounter), [StatCan traffic cameras](https://www150.statcan.gc.ca/n1/pub/18-001-x/18-001-x2022001-eng.htm), [CMU truck counting](https://www.ml.cmu.edu/research/dap-papers/f18/dap-kaack-lynn.pdf), [supervision LineZone](https://supervision.roboflow.com/latest/detection/tools/line_zone/), [adsb.lol history](https://github.com/adsblol/globe_history_2026), [BTS border crossings](https://data.bts.gov/Research-and-Statistics/Border-Crossing-Entry-Data/keg4-3bc2), [CBP wait times](https://bwt.cbp.gov/), [TxDOT ITS Laredo](https://its.txdot.gov/its/District/LRD/cameras), [UN Comtrade](https://comtradeapi.un.org/), [public-apis list](https://github.com/public-apis/public-apis).

## Point-in-time rules (enforced in code)

- Every row carries `period`, `knowledge_ts` (when the market could know it) and `retrieved_ts`.
- `knowledge_ts`: the real filing time if known, otherwise the 10th of the following month at 18:00 Taipei time. Delays happen; for example, TSMC's June 2026 print slipped to July 13 because of a typhoon.
- The forecast function receives `as_of` and can only see rows where `knowledge_ts <= as_of`. A unit test asserts this.
- FX: use the average TWD/USD rate for the period, as known at the time. Calendar: adjust for Lunar New Year and working days, and handle the 14-week quarter.
- Hypotheses, baselines and metrics are frozen in a committed `PREREG.md` **before** the backtest runs.

## Timeline (from today, 2026-11-26)

| When | Work |
|---|---|
| Week 1 (to Dec 3) | Repo, point-in-time schema, FinMind/Comtrade/SEC/BTS loaders. **Start the GPU logger and daily TWSE/consensus snapshots now**, because their history only builds up from day one. |
| Week 2 (to Dec 10) | FX, Lunar New Year, working days. Capture the Nov prints live on Dec 1–10. |
| Week 3 | Commit `PREREG.md`. Run the T1 walk-forward backtest. |
| Week 4 | T2 backtest, ablations, error attribution, regime breaks. |
| Weeks 5–6 (to early Jan) | Draft the memo and research note. Capture the Dec prints on Jan 10. |
| ~Feb 10–13 | Jan prints arrive → publish the final T3 call as a git tag and a dated post. |
| ~Feb 24 | NVDA reports → postmortem. |

## Deliverables a PM will actually read

1. **A 1–2 page memo (PDF):** thesis, a diagram of when each piece of data becomes known, an out-of-sample table against baselines, failure modes, and the live call.
2. **A 4–6 page research note** with three charts that make the case.
3. **A repo:** a reproducible pipeline, the point-in-time unit tests, a data dictionary and a forecast ledger.
4. No Streamlit dashboard.

## Backup idea (if this is abandoned)

Nowcast airline revenue surprises from TSA daily throughput, EIA jet fuel prices and SEC XBRL data, for 6–8 carriers over 30+ quarters (about 200 observations). The statistics are cleaner and the data is truly point-in-time, but it's a known student project and has less AI story. Antigravity ranked it first on statistical grounds. Claude and Codex prefer the narrowed NVDA plan for this goal.

## Sources

- NVDA Q3 FY27 release (Data Center $107.6B; Q4 guide $130B ±3%, 14 weeks): https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/
- Estimated Q4 date / FY26 pattern: https://nvidianews.nvidia.com/news/nvidia-sets-conference-call-for-fourth-quarter-financial-results-6916259
- Existing GPU indices: https://gpu-index.semianalysis.com/ , https://data.ornn.com/markets , https://www.silicondata.com/pricing
- Taiwan monthly data as a known channel: https://www.culpium.com/p/how-to-use-taiwan-monthly-data-to
- Census API: https://www.census.gov/data/developers/data-sets/international-trade.html
- Comtrade limits: https://comtrade.un.org/en/api-docs
- RunPod API changes: https://docs.runpod.io/release-notes
- Taiwan customs query: https://portal.sw.nat.gov.tw/APGA/GA30E
