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
_None yet._
