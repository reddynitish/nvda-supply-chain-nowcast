# Live ledger scores

Error = log(forecast / actual), shown in %. VOID = the print was public before the forecast was committed.

| Cycle | Company | Forecast (B TWD) | Actual (B TWD) | Model err % | Last-month err % | Seasonal-naive err % | In 80% band | Status |
|---|---|---|---|---|---|---|---|---|
| 2026-11 | TSMC | 560.9 | 561.9 | -0.2 | +4.4 | -49.2 | yes | scored |
| 2026-11 | Quanta | 383.8 | 370.2 | +3.6 | -4.7 | -65.2 | yes | scored |
| 2026-11 | Wiwynn | 167.9 | 171.6 | -2.2 | -3.8 | -57.1 | yes | scored |
| 2026-11 | Wistron | 500.4 | 560.9 | -11.4 | -33.2 | -69.2 | yes | scored |
| 2026-11 | Gigabyte | 67.5 | 63.0 | +7.0 | +6.3 | -71.7 | yes | scored |
| 2026-11 | Inventec | 78.6 | 85.1 | -7.9 | -6.3 | -49.0 | yes | scored |
| 2026-11 | Hon Hai | 1262.9 | 1260.8 | +0.2 | +3.5 | -40.1 | yes | scored |

## Running mean absolute error (scored forecasts only)

- seasonal_naive: 57.4% (n=7)
- last_month: 8.9% (n=7)
- sn_mom3: 6.8% (n=7)
- blend: 4.6% (n=7)

## NVIDIA calls

| File | Version | Quarter | Point ($B) | Actual ($B) | Error % | Errors of components % |
|---|---|---|---|---|---|---|
| 2026-11.json | v1 | FY27Q4 | 139.3 | pending | | |
