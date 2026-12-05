# Live ledger scores

Error = log(forecast / actual), shown in %. VOID = the print was public before the forecast was committed.

| Cycle | Company | Forecast (B TWD) | Actual (B TWD) | Model err % | Last-month err % | Seasonal-naive err % | In 80% band | Status |
|---|---|---|---|---|---|---|---|---|
| 2026-11 | TSMC | 560.9 | pending | | | | | pending |
| 2026-11 | Quanta | 383.8 | pending | | | | | pending |
| 2026-11 | Wiwynn | 167.9 | pending | | | | | pending |
| 2026-11 | Wistron | 500.4 | pending | | | | | pending |
| 2026-11 | Gigabyte | 67.5 | pending | | | | | pending |
| 2026-11 | Inventec | 78.6 | pending | | | | | pending |
| 2026-11 | Hon Hai | 1262.9 | 1260.8 | +0.2 | +3.5 | -40.1 | yes | scored |

## Running mean absolute error (scored forecasts only)

- seasonal_naive: 40.1% (n=1)
- last_month: 3.5% (n=1)
- sn_mom3: 3.1% (n=1)
- blend: 0.2% (n=1)

## NVIDIA calls

| File | Version | Quarter | Point ($B) | Actual ($B) | Error % | Errors of components % |
|---|---|---|---|---|---|---|
| 2026-11.json | v1 | FY27Q4 | 139.3 | pending | | |
