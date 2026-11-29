# NVDA Supply-Chain Nowcast: Council-Reviewed Plan (v3)

v3 was written 2026-11-29 after a three-round council review by Codex (GPT), Antigravity (Gemini) and a fresh Claude with no context from the original chat. The raw reviews are in `research/council/`, and the previous plan is in `research/PLAN_v1_pre_council.md`.

## One-line pitch
**"I published independently timestamped predictions of Taiwan AI-supplier sales before each release, scored them against simple baselines, and turned them into a pre-registered Nvidia revenue call. I also show what US customs data says about the shift: the value of computer processing-unit (`847150`) imports grew far faster than the declared item count."**

Exact multiples come from trailing-12-month sums (2023 vs. Sep 2025–Aug 2026), per origin. Don't quote single months. The data is *consistent with* a mix shift toward AI racks; it does **not** identify AI servers.

## Round 3 fixes (applied 2026-11-29)
1. **NVDA v1 must not depend on a model that doesn't exist yet.** v1 (Dec 4) is labeled **baseline-only**: guide midpoint + expanding median beat. The T2 signal model is frozen in a dated `PREREG.md` amendment before ledger #2 and used only from v2 on.
2. **Every NVDA version's information horizon is pre-registered separately:** v1/v2 use partial supplier-quarter data, v3 uses the full quarter. Historical evaluation matches each horizon, so February's extra information can't pass for model skill.
3. **Timestamps can't be faked.**
   - Every ledger file gets an **OpenTimestamps** proof (open source, no account, anchored to Bitcoin).
   - It is pushed to the public GitHub repo the same day.
   - The verification steps go in `PREREG.md`.
4. **Snapshots start Dec 1** and run daily from the 1st until all 7 names have posted, not only the 1st–10th.
   - **Void rule:** if a company posts before that cycle's commit time, its forecast is reported as *void*, never silently dropped.
5. **Calendar traps:**
   - Jan 10, 2027 is a Sunday.
   - The Taiwan Lunar New Year holiday runs **Feb 4–10, 2027** (DGPA calendar). Companies may post January sales early, before the holiday, or after it.
   - So **ledger #3 moves to Jan 31**. The final NVDA call waits until all 7 January prints have actually arrived, and is published before NVDA's confirmed earnings date.
6. **History's assumed `knowledge_ts`** = the first Taiwan business day on or after the 10th, 23:59 Taipei (via `holidays`), not a fixed 10th.
7. **T1 is forecast in TWD**, so no FX forecasting error. Convert to USD only for T2.

## What the council decided

| Question | Ruling | Vote |
|---|---|---|
| Verdict | Worth building. 5–5.5/10 as v1, **8–8.5/10 after these changes** | 3/3 |
| Physical tracking (flights, border trucks, cameras, satellite) | **Cut all of it.** The cargo can't be identified (Laredo trucks are mostly autos and produce; air freight mixes phones and e-commerce), live data has no history to backtest, and it costs weeks | 3/3 |
| GPU rental logger | **Cut.** Tiny retail sample, not a model input, RunPod endpoint retiring | 3/3 |
| Main differentiator | **A public pre-release forecast ledger**: about 21 dated Taiwan-print forecasts plus NVDA versions | 3/3 |
| Second differentiator | **Customs unit-value exhibit** (`847150` USD per item, from US imports from Taiwan and Mexico). A full page with caveats; **never a model input** | 2/3 (Gemini wants it limited to one static chart) |
| T2 target | Reported-quarter revenue vs. **guide midpoint + expanding median beat**, as % of guide, on a $/week run-rate (handles the 14-week Q4). Next-quarter guide goes in an exploratory appendix | 2/3 (Gemini wanted next-quarter guide as primary) |
| Hon Hai | In the ledger and T1; **out of the NVDA composite** (iPhone dilution) | 2/3 |
| "Peers already reported this month" feature | **Drop.** No reliable historical filing times | 3/3 |
| Comtrade as a nowcast input | **No.** It lags about 3 months and only the latest vintage exists, so it isn't point-in-time | 3/3 |
| FX | **Frankfurter v2** (`api.frankfurter.dev/v2/rates?base=USD&quotes=TWD`), verified with no key; FinMind `TaiwanExchangeRate` as backup | Verified |

The user wanted physical tracking. The honest answer: the customs page is the physical count we *can* defend. It shows declared processing-unit items crossing into the US, and their declared value per item rising sharply, consistent with (not proof of) a shift to AI racks. That is credible to a PM; truck cameras are not.

## What we predict

1. **T1, the ledger (core):** next month's sales for 7 Taiwan names, published **before** each company reports. Scored against seasonal-naive and trend baselines.
   - TSMC `2330`, Quanta `2382`, Wiwynn `6669`, Wistron `3231`, Gigabyte `2376`, Inventec `2356`, Hon Hai `2317`.
2. **T2, the bridge:** NVDA reported revenue minus (guide midpoint + historical median beat), with a 1-factor supplier composite. n≈15 quarters, so it is **descriptive, not inferential**. Report bootstrap CIs and a split by regime (Hopper / Blackwell / Rubin).
3. **T3, the capstone:** a dated NVDA Q4 FY27 forecast version after each Taiwan cycle, then the final call before about Feb 24, 2027. The three versions update **one** outcome; they are not three independent trials.

## Deadline rule (verified against posting dates, 2026-11-29)
The earliest Taiwan names post on the **5th** (Inventec Nov 5, Gigabyte Jun 5). Hon Hai, Wiwynn and Wistron post around the 6th–9th, and TSMC around the 10th.
→ **Every month's forecasts must be committed, timestamped and pushed by the 4th, 12:00 UTC (20:00 Taipei).** The exception is the Lunar New Year cycle, which is due **Jan 31**.
→ First deadline: **Dec 4, 2026** (a Friday), for the November prints.

## Data (all no signup, no key, verified live)

| Use | Source |
|---|---|
| Monthly sales history (2018 →) | FinMind `TaiwanStockMonthRevenue` |
| Live monthly sales | TWSE OpenAPI `t187ap05_L`, snapshotted daily on the 1st–10th |
| TSMC exact filing time (audit) | SEC EDGAR submissions, TSMC **CIK 1046179**, 6-K `acceptanceDateTime` (conservative upper bound) |
| NVDA revenue, guidance, inventory, purchase commitments; hyperscaler capex | SEC EDGAR XBRL + 8-K press releases (User-Agent header only) |
| FX TWD/USD | Frankfurter v2 (backup: FinMind) |
| Taiwan + Mexico holidays, Lunar New Year | `holidays` Python package (open source) |
| Unit-value exhibit | UN Comtrade public preview: reporter 842 (US), partners **490** (Taiwan) and **484** (Mexico), `847150`, `qtyUnitCode` 5 |

**Unit-value caveats (they go on the page):**
- `847150` covers all servers, not only AI servers.
- What counts as "one unit" (rack, chassis or tray) changes as products move to NVL72 racks.
- The mirror check fails on units: Mexico reports 660k units exported to the US in Jun 2026, while the US records 1.14M. Values agree within 7%.
- Quantity is missing for all of 2022 and before 2016.
- Only the latest vintage exists, and the lag is about 3 months.
- **Never add Taiwan→Mexico flows to Mexico→US flows**; show them side by side.

## Point-in-time rules
- Every row has `period`, `knowledge_ts` and `ts_quality` ∈ {`verified` (e.g. EDGAR acceptance), `first_observed` (our own TWSE snapshot), `assumed` (rule-based)}.
- The assumed rule for Taiwan history is the first Taiwan business day on or after the 10th of the next month, 23:59 Taipei. A sensitivity run adds 3 more days of delay.
- The forecast function sees only rows with `knowledge_ts <= as_of`. A unit test enforces this.
- History rebuilt from today's data is **pseudo-real-time**; say so. Live ledger forecasts are the only truly out-of-sample results.
- Evaluate only with chronological expanding windows. **Never leave-one-out** with future quarters in the training data.
- `PREREG.md` freezes targets, universe, baselines, metrics and rejection criteria, and is committed before the first live forecast.

## Tests the memo must show
- **T1:** MAE vs. seasonal-naive and vs. trend, per company and as an aggregate. Use block-bootstrap error bands, because the 7 names share one cycle (effective n is far below 7 × 90).
- **T2:**
  - NVDA error vs. guide midpoint, vs. guide + median beat, and vs. that baseline plus our signal, in % of guide and $/week.
  - Number of quarters where we improved.
  - "Always predicts a beat" as the hit-rate baseline.
- **Ablations:**
  - supplier basket vs. TSMC alone;
  - a **delayed-signal placebo** (shift the signal one quarter; if it still "works", it's a common trend, not information);
  - Hon Hai in vs. out.
- **Error attribution for the worst quarters:** product transitions, the 14-week quarter, Lunar New Year, China export rules, and NVDA inventory and purchase-commitment swings from XBRL.

## Key charts
1. **The "when we knew it" ledger.**
   - The x-axis is Dec 1 → Feb 24.
   - Each forecast is shown with its interval and the date it was committed, next to the actual print and the seasonal-naive forecast.
   - A running cumulative MAE vs. the baseline.
   - The NVDA call is the last point.
2. **NVDA held-out quarters:** actual minus guide, the baseline, and baseline plus signal, shaded by regime.
3. **Customs mix:** `847150` value vs. units, and USD per unit, for Taiwan and Mexico, 2016 → Aug 2026, with the caveats box.

## Schedule

| When | Work |
|---|---|
| **Nov 30–Dec 3** | Public repo; FinMind loader (cache everything); minimal EDGAR loader for NVDA guidance/actuals; point-in-time schema and test; seasonal-naive + one simple pre-registered T1 model (in TWD); OpenTimestamps set up; write and commit `PREREG.md` |
| **Dec 1** | Start daily TWSE snapshots (run until all 7 have posted) |
| **Dec 4 (12:00 UTC)** | **Publish ledger #1:** November-print forecasts for all 7 names + NVDA v1 (**baseline-only**). Commit, OpenTimestamps proof, push |
| Dec 5–15 | Score each print as it lands. Frankfurter and TSMC 6-K timestamp loaders |
| Dec 11–20 | T1 expanding-window backtest, Lunar New Year / working-day / FX adjustments, block bootstrap, ablations |
| Dec 21–31 | T2 bridge and regime split; NVDA inventory/commitments and capex for attribution; unit-value exhibit |
| **Jan 2** | Dated `PREREG.md` amendment freezing the T2 signal model (formula, weights, window, intervals, horizons) |
| **Jan 4 (Mon)** | **Ledger #2:** December-print forecasts + NVDA v2 (first version using the signal model) |
| Jan 5–20 | Score the December prints (watch the Sunday Jan 10 shift); draft the 2-page memo and appendix |
| Jan 20–30 | Polish, `make reproduce`, data dictionary; send the draft memo to people at target firms |
| **Jan 31** | **Ledger #3:** January-print forecasts, early because of the Feb 4–10 Lunar New Year holiday |
| **When all 7 January prints are in (expected ~Feb 11–15)** | **Final NVDA Q4 FY27 call (v3)**, with a range and invalidation conditions. Timestamp proof + push. Confirm NVDA's earnings date |
| ~Feb 24–26 | NVDA reports → scored postmortem within 48 hours → final memo |

## Deliverables
1. A **2-page PM memo** (PDF): thesis, the ledger chart, the NVDA table, the customs mix chart, failures and the live call.
2. A **technical appendix**: data provenance, point-in-time rules, ablations and caveats.
3. A **repo** with the reproducible pipeline, point-in-time unit tests, `PREREG.md`, and `ledger/` with git-tagged forecasts.

No dashboard.

## Risks and fallbacks

| Risk | Fallback |
|---|---|
| The model doesn't beat seasonal-naive, and NVDA lands at its usual beat | Publish the pre-registered null: **"Why the most-watched Taiwan channel check adds little beyond Nvidia's own guidance, measured point-in-time."** Still a hireable note, because it was pre-registered and isn't post-hoc |
| The Dec 4 deadline slips | Ship the simplest pre-registered model on time; improvements only apply to later cycles. Missing it loses a third of the live record |
| FinMind goes down or rate-limits | Cache everything locally on the first pull; TWSE snapshots as the live backup |
| The NVDA earnings date moves | The final call waits until all 7 January prints are in and is always published before the confirmed earnings date |

## Cut (do not build)
- Flight tracking, border trucks, CBP waits, TxDOT cameras, YOLO, satellite
- GPU rental logging, the jobs-board sidebar
- Intra-month peer features, Comtrade as a model input
- A separate long research note (folded into the memo and appendix)
- Any claim that public data is automatically "compliance-approved"

## Later (only after Feb 24, if wanted)
- An adsb.lol freighter study (TPE → GDL/MEX) as a separate exploratory piece
- Satellite tracking of data center construction (Earth Search Sentinel-2)

## Sources
- NVDA Q3 FY27 release: https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/
- FinMind: https://api.finmindtrade.com/api/v4/data
- TWSE OpenAPI: https://openapi.twse.com.tw/
- SEC EDGAR APIs: https://www.sec.gov/edgar/sec-api-documentation
- TSMC 6-K example: https://www.sec.gov/Archives/edgar/data/1046179/000104617926000447/tsm-revenue20260713.htm
- UN Comtrade: https://comtradeapi.un.org/ ; availability: https://uncomtrade.org/docs/data-availability/
- Frankfurter: https://api.frankfurter.dev/
- Taiwan monthly data as a known channel: https://www.culpium.com/p/how-to-use-taiwan-monthly-data-to
