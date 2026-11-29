# NVDA Supply-Chain Nowcast

Public, pre-registered forecasts of Taiwan AI-hardware suppliers' monthly sales (TSMC, Quanta, Wiwynn, Wistron, Gigabyte, Inventec, Hon Hai), published **before** each company reports. They feed a dated call on NVIDIA's quarterly revenue against its own guidance.

Every forecast is timestamped with [OpenTimestamps](https://opentimestamps.org) (anchored to Bitcoin), so the dates can't be backfilled. Misses are published as prominently as hits.

- **Rules, frozen in advance:** [`PREREG.md`](PREREG.md)
- **Forecasts:** [`ledger/`](ledger/)
- **Live scores:** [`ledger/SCORES.md`](ledger/SCORES.md)
- **Research plan and design review:** [`PLAN.md`](PLAN.md), [`research/`](research/)

## Why
Taiwan suppliers report revenue monthly, by the 10th; NVIDIA reports quarterly. This channel check is widely watched, so the point here isn't a secret signal. It's **discipline**:
- point-in-time data only;
- honest baselines;
- a public track record that can't be edited after the fact.

## Results so far
Pseudo-real-time backtest, mean absolute log error, 2023-01 → 2026-10, 7 companies, 322 company-months:

| Model | Error |
|---|---|
| `blend` (primary) | **12.2%** |
| `last_month` | 14.1% |
| `seasonal_naive` | 35.0% |

The model was selected on 2019–2022 only. Live results: see [`ledger/SCORES.md`](ledger/SCORES.md).

## Data (free, no signup, no API keys)
- FinMind `TaiwanStockMonthRevenue`: monthly revenue history
- TWSE OpenAPI `t187ap05_L`: live monthly prints, snapshotted by GitHub Actions
- SEC EDGAR: NVIDIA earnings releases (revenue, guidance, acceptance timestamps)

## Run it
```bash
uv sync
uv run pytest                                  # point-in-time leakage tests
uv run python -m nowcast backtest              # writes results/backtest_summary.csv
uv run python -m nowcast snapshot              # capture the latest TWSE prints
uv run python -m nowcast forecast --target 2026-12   # before the 4th of the next month, 12:00 UTC
uv run python -m nowcast score                 # updates ledger/SCORES.md
uv run ots verify ledger/2026-11.json.ots      # check a forecast's timestamp
```

## Schedule
| Ledger | Target prints | Commit by (UTC) |
|---|---|---|
| #1 | Nov 2026 | 2026-12-04 12:00 |
| #2 | Dec 2026 | 2027-01-04 12:00 |
| #3 | Jan 2027 | 2027-01-31 12:00 (Lunar New Year cycle) |
| NVDA final call | FY27Q4 | after all Jan prints, before NVIDIA's earnings date |

Not investment advice. Research project.
