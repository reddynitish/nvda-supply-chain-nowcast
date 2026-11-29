from datetime import datetime, timezone

from nowcast.models import backtest, forecast_one, predict
from nowcast.nvda import baseline_call
from nowcast.pit import assumed_knowledge_ts, forecast_as_of, known_as_of


def test_assumed_knowledge_skips_weekend():
    # Dec 2026 print: Jan 10 2027 is a Sunday -> next business day Mon Jan 11, 23:59 Taipei = 15:59 UTC.
    assert assumed_knowledge_ts("2026-12") == datetime(2027, 1, 11, 15, 59, tzinfo=timezone.utc)


def test_assumed_knowledge_skips_lunar_new_year():
    # Jan 2027 print: Feb 10 2027 falls in the Lunar New Year holiday -> must land after it.
    ts = assumed_knowledge_ts("2027-01")
    assert ts > datetime(2027, 2, 10, 15, 59, tzinfo=timezone.utc)


def test_target_month_is_never_visible_at_its_own_forecast_time():
    rows = [{"period": "2026-11", "revenue": 1.0}, {"period": "2026-10", "revenue": 1.0}]
    visible = {r["period"] for r in known_as_of(rows, forecast_as_of("2026-11"))}
    assert visible == {"2026-10"}


def test_verified_timestamp_overrides_rule():
    early = {"period": "2026-11", "revenue": 1.0, "knowledge_ts": "2026-12-01T00:00:00Z"}
    assert known_as_of([early], forecast_as_of("2026-11")) == [early]


def test_forecast_ignores_future_data():
    rows = [{"period": f"{y}-{m:02d}", "revenue": 100.0} for y in (2024, 2025) for m in range(1, 13)]
    leaked = rows + [{"period": "2025-06", "revenue": 1e12}]  # absurd value for the target month itself
    assert forecast_one(rows, "2025-06") == forecast_one(leaked[:-1], "2025-06")
    f = forecast_one(leaked, "2025-06")
    assert f["seasonal_naive"] == 100.0 and f["last_known_period"] == "2025-05"


def test_sn_mom3_math():
    s = {"2025-01": 10.0, "2024-12": 20.0, "2024-11": 20.0, "2024-10": 20.0,
         "2024-02": 5.0, "2024-01": 10.0, "2023-12": 10.0, "2023-11": 10.0}
    p = predict(s, "2025-02")
    assert p["seasonal_naive"] == 5.0 and p["last_month"] == 10.0
    assert abs(p["sn_mom3"] - 5.0 * 50 / 30) < 1e-9


def test_backtest_runs_on_flat_series():
    rows = [{"period": f"{y}-{m:02d}", "revenue": 100.0} for y in range(2018, 2021) for m in range(1, 13)]
    bt = backtest(rows, start="2020-01")
    assert all(abs(r["err_sn_mom3"]) < 1e-12 for r in bt if r["err_sn_mom3"] is not None)


def test_nvda_baseline_uses_only_prior_releases():
    rel = [
        {"fiscal_quarter": "FY24Q1", "accession": "a", "accepted_utc": "2023-05-24T20:00:00Z", "revenue_usd": 7e9, "guide_mid_usd": 10e9, "guide_pm_pct": 2},
        {"fiscal_quarter": "FY24Q2", "accession": "b", "accepted_utc": "2023-08-23T20:00:00Z", "revenue_usd": 11e9, "guide_mid_usd": 16e9, "guide_pm_pct": 2},
        {"fiscal_quarter": "FY24Q3", "accession": "c", "accepted_utc": "2023-11-21T20:00:00Z", "revenue_usd": 17.6e9, "guide_mid_usd": 20e9, "guide_pm_pct": 2},
    ]
    call = baseline_call(rel, datetime(2023, 9, 1, tzinfo=timezone.utc))
    assert call["target_quarter"] == "FY24Q3" and call["guide_mid_usd"] == 16e9
    assert abs(call["median_beat_pct"] - 0.10) < 1e-9  # only FY24Q2 beat (11/10 - 1) is known
