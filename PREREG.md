# Pre-registration

This file is frozen before the first live forecast (ledger cycle `2026-11`). Any change is a **dated amendment** at the bottom; amendments apply only to cycles committed after them. Git history plus OpenTimestamps proofs show when each version existed.

## 1. Question
Can free, point-in-time public data forecast:
- the monthly revenue prints of Taiwan AI-hardware suppliers better than simple baselines (T1); and
- NVIDIA's quarterly revenue better than its own guidance plus its habitual beat (T2/T3)?

## 2. Universe (T1)
| Stock | Company | In NVDA composite |
|---|---|---|
| 2330 | TSMC | yes |
| 2382 | Quanta | yes |
| 6669 | Wiwynn | yes |
| 3231 | Wistron | yes |
| 2376 | Gigabyte | yes |
| 2356 | Inventec | yes |
| 2317 | Hon Hai | **no**, because of consumer-electronics dilution; it is forecast and scored in T1 only |

## 3. T1 target, timing and data
- **Target:** monthly consolidated revenue in **TWD**, as first published under TWSE/MOPS rules. Source: FinMind `TaiwanStockMonthRevenue`, cross-checked against TWSE OpenAPI `t187ap05_L`.
- **Commit deadline:** forecasts for month *t* are committed, timestamped and pushed by **the 4th of month t+1, 12:00 UTC**.
  - Exception: the Lunar New Year cycle (January 2027 prints) is due **2027-01-31 12:00 UTC**.
- **Information set:** a forecast may use only data whose `knowledge_ts` ≤ commit time.
  - Historical `knowledge_ts` is assumed to be the first Taiwan business day on or after the 10th of the following month, 23:59 Asia/Taipei.
  - Verified timestamps override this rule when available: our own TWSE snapshots (`first_observed`) and SEC acceptance times.
- **Void rule:** if a company's print for month *t* was public before the commit time, that forecast is **VOID**. It stays in the ledger and is reported as void, never dropped.
  - Evidence of early publication: the FinMind `create_time` date, our first TWSE snapshot, or the data already being present at commit.

## 4. T1 models (frozen)
Let `y[t]` be monthly revenue.

| Name | Formula | Role |
|---|---|---|
| `seasonal_naive` | `y[t-12]` | baseline |
| `last_month` | `y[t-1]` | baseline (the strong one) |
| `sn_mom3` | `y[t-12] · (y[t-1]+y[t-2]+y[t-3]) / (y[t-13]+y[t-14]+y[t-15])` | component |
| **`blend`** | `sqrt(last_month · sn_mom3)` | **primary model** |

- **How the model was chosen:** five candidates (`last_month`, `sn_mom3`, `lm_seas`, `lm_seas3`, `blend`) were compared on the **development window 2019-01 to 2022-12 only**. `blend` had the lowest mean absolute log error, 13.0%.
- **Held-out pseudo-real-time check, 2023-01 to 2026-10** (322 company-months):

  | Model | Error |
  |---|---|
  | `blend` | 12.2% |
  | `last_month` | 14.1% |
  | `sn_mom3` | 14.6% |
  | `seasonal_naive` | 35.0% |

  Adding 3 days of release delay changes nothing. Full table: `results/backtest_summary.csv`.
- **Caveat:** this history is reconstructed from today's data (pseudo-real-time), not from data as it actually stood at each date. **Only live ledger forecasts are truly out-of-sample.**
- **Interval:** an empirical 80% band from the last 36 pseudo-real-time log errors of `blend` for that company, using only periods before the target.

## 5. T1 scoring and success criteria
- **Metric:** mean absolute log error, `|log(forecast/actual)|`, over all non-void live forecasts, pooled and per company. Also 80% band coverage.
- **Success (pre-stated):** pooled live MAE of `blend` < pooled live MAE of `last_month` **and** < `seasonal_naive`, over the three live cycles (Nov 2026, Dec 2026, Jan 2027 prints).
- **Failure is published** with the same prominence.
- With only about 21 live forecasts sharing one cycle, the result is described as evidence, not proof.

## 6. NVIDIA (T2/T3)
- **Data:** NVIDIA earnings 8-K press releases on SEC EDGAR, parsed for quarterly revenue and the next-quarter guide midpoint. `knowledge_ts` is the SEC `acceptanceDateTime`.
- **Beat** for quarter q = actual(q) / guide midpoint published with q-1 results − 1. The AI era starts at FY24Q1.
- **v1 (cycle 2026-11): baseline-only.** Point = guide midpoint × (1 + expanding median AI-era beat). The 80% range uses the 10th–90th percentile beats. No supplier signal is used in v1.
- **v2 and v3:**
  - Before cycle 2026-12 is committed, a dated amendment will freeze the supplier-signal model: formula, weights, training window, interval method, and a separate information horizon for each version (v2 sees partial supplier-quarter data, v3 the fuller quarter).
  - It is evaluated historically with chronological expanding windows at the matching horizon. Leave-one-out is never used.
  - **Final call (v3):** published after all 7 January 2027 prints have been observed and before NVIDIA's confirmed Q4 FY27 earnings date.
- **NVDA scoring:** error vs. the actual FY27Q4 revenue, compared with (a) the guide midpoint, (b) the baseline above, and (c) v2/v3. FY27Q4 is a 14-week quarter; the guidance already includes the extra week.

## 7. Timestamp verification
- Every ledger file `ledger/YYYY-MM.json` has an OpenTimestamps proof `ledger/YYYY-MM.json.ots`, anchored to the Bitcoin blockchain. It is pushed to this public repository on the commit date.
- **To verify:** `pip install opentimestamps-client && ots verify ledger/2026-11.json.ots`. The proof shows the file existed no later than its attested block time, which must be earlier than the commit deadline and the first company release.

## 8. Exclusions (pre-stated)
- No physical tracking (flights, trucks, cameras) and no GPU rental data in any model.
- UN Comtrade data is used only for a descriptive exhibit, never as a model input, because only the latest vintage exists.

## Amendments

### Amendment 1 — 2026-11-29 (applies to ledger cycle 2026-12 and later; v1 in `ledger/2026-11.json` is unchanged)

**1. What was explored before this was frozen.** This is not a blind specification. On 2026-11-29, these were compared on the 11 AI-era quarters FY25Q1–FY27Q3, each scored with an expanding window that uses only earlier beats:
- correlations of the NVDA beat with supplier growth (raw, minus guided growth, and versus the T1 `blend` forecast) for each name and the composite, at h = 1, 2, 3 months;
- one-quarter and two-quarter leads;
- zero-parameter level models in TWD and in USD;
- a 50/50 blend;
- expanding vs. trailing-4 and trailing-6 median beats.

Exploratory script: `research/explore_t2.py`.

Findings:
- Supplier–beat correlations flip sign across names and horizons. In raw form they are dominated by a time trend: beats shrank as supplier growth rose.
- No supplier-based model beat a guidance-based baseline. Full table: `results/nvda_backtest.csv`.

  | Model | MAE, h=3 |
  |---|---|
  | guide midpoint | 5.5% |
  | B-exp (v1) | 3.2% |
  | **B-t4** | **2.2%** |
  | supplier-implied | 7.4% |
  | 50/50 blend | 3.8% |

- B-exp over-forecast in 10 of 11 quarters, because beats decayed from +10–23% in FY24 to +3–7% since FY26.

Because the trailing-4 choice was made after seeing these results, its 2.2% is **in-sample**. Only live calls test it.

**2. Frozen definitions** (code: `nowcast/nvda.py`, functions `supplier_call` and `history`):
- **B-t4 (primary point, v2 and v3):** guide midpoint × exp(median of the last 4 AI-era log beats).
- **Supplier-implied (shadow):** NVDA revenue(q−1) × the USD composite revenue over the first *h* months of quarter q ÷ the same over the first *h* months of q−1.
  - Composite = the 6 NVDA-composite names (Hon Hai excluded), converted to USD at the Frankfurter monthly-average USD/TWD rate.
  - Fiscal months: Q1 = Feb–Apr, Q2 = May–Jul, Q3 = Aug–Oct, Q4 = Nov–Jan.
  - USD was chosen on theory (suppliers invoice in USD; NVDA reports in USD), even though TWD scored better in exploration (2.5% vs. 3.3% blended against B-exp).
- **blend50 (shadow):** the geometric mean of B-t4 and the supplier-implied forecast. Equal weights, not fitted.
- **h** = the number of leading months of the target quarter for which every composite name's print is known at commit time, using the §3 point-in-time rule.
- **Interval:** the 10th and 90th percentiles of B-t4's historical signed log errors, using quarters whose actuals were public before the commit. No interval is reported if fewer than 8 such quarters exist.

**3. Versions and timing:**
- **v2:** an interim call, included in every monthly ledger file from cycle 2026-12 on.
- **v3:** the final call, written by `python -m nowcast nvda-final` to `ledger/nvda-<quarter>-final.json` and OpenTimestamped.
  - It is written at the first run after h = 3 (all three months in from every composite name) and therefore before NVIDIA's earnings release.
  - CI tries it twice daily on the 1st–16th. (Amendment 2 adds a hard date cutoff; the earlier claim that a late call was "impossible by construction" was too strong.)

**4. Scoring and success:**
- Each call's |log error| vs. the actual is reported for the guide midpoint, B-exp, B-t4, supplier-implied and blend50.
- **Pre-stated tests, from FY27Q4 on:**
  - (a) B-t4 beats B-exp and the guide midpoint;
  - (b) the supplier shadow models beat B-t4.

  A single quarter is an anecdote; results accumulate quarter by quarter in `ledger/SCORES.md`. A finding of "supplier data adds nothing beyond guidance" is reported as such.

**5. Other changes:**
- The Lunar New Year deadline in §3 (2027-01-31 12:00 UTC) is now enforced in code (`pit.DEADLINE_OVERRIDES`). Before this, the code computed the default Feb 4 deadline for the January 2027 cycle.

### Amendment 2 — 2026-11-29 (same day; no cycle had been committed under Amendment 1)
Fixes found by an external review (Codex, Gemini) of Amendment 1. Re-run: B-t4 2.17%, B-exp 3.20%, supplier 7.38%, blend50 3.79% at h=3.
1. **Beat medians** are taken on percentage beats, as v1 does. Amendment 1's code used log beats, which differs when n is even. So B-t4 = guide × (1 + median of the last 4 beats).
2. **14-week quarter:** the supplier-implied shadow is multiplied by weeks(q)/weeks(q−1). FY27Q4 has 14 weeks; all others have 13. Three calendar months of supplier revenue don't see NVIDIA's extra week.
3. **v3 cutoff:** `nvda-final` refuses after the 15th of the month following the quarter's last month. NVIDIA has never reported before the 16th of that month in the sample (earliest: 2022-02-16). If a composite supplier is late, there is no v3 for that quarter, and that is reported.
4. **Verified availability:** where our TWSE snapshot saw a print, its `knowledge_ts` = min(first observed, §3 rule), for both T1 and T2. T1 filters at the actual commit time, not the scheduled deadline.
5. **Scoring:**
   - T1 is scored against the **first observed print** (our snapshot), falling back to FinMind only if we never saw it. Revisions are not scored.
   - The void check compares full timestamps.
   - FinMind's date-only `create_time` counts as public if it falls on or before the commit date.
6. **Timestamps:** a failed `ots stamp` now fails the run. CI still pushes the file, so the deadline isn't missed, and the job shows red.
7. **Scope of the null:** the claim is "these supplier specifications did not improve on guidance-based forecasts over 11 explored quarters", not "supplier data adds nothing". The supplier-implied model (7.4%) is worse even than the raw guide midpoint (5.5%). Likely reasons, untested:
   - non-NVIDIA revenue in the composite;
   - overlapping revenue along the chain;
   - timing mismatch between supplier shipments and NVIDIA recognition.

   The historical NVDA evaluation is horizon-conditioned on today's data vintage, not a true point-in-time replay.
