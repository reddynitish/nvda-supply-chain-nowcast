from datetime import datetime, timezone

import pytest

from nowcast.models import shift
from nowcast.nvda import fq_months, prev_fq, supplier_call
from nowcast.pit import forecast_as_of


def _rel(fq, ts, rev, guide):
    return {"fiscal_quarter": fq, "accepted_utc": ts, "revenue_usd": rev, "guide_mid_usd": guide,
            "guide_pm_pct": 2.0, "accession": fq}


# Synthetic NVDA history: every quarter beats the prior guide by 5%; FY24Q1..FY25Q4 (8 beats) + guides.
QS = ["FY23Q4", "FY24Q1", "FY24Q2", "FY24Q3", "FY24Q4", "FY25Q1", "FY25Q2", "FY25Q3", "FY25Q4"]
TS = ["2023-02-22", "2023-05-24", "2023-08-23", "2023-11-21", "2024-02-21", "2024-05-22",
      "2024-08-28", "2024-11-20", "2025-02-26"]
RELEASES = []
for i, (q, d) in enumerate(zip(QS, TS)):
    rev = 100.0 * 1.1 ** i
    RELEASES.append(_rel(q, d + "T21:00:00Z", rev, rev * 1.05))  # guide next quarter +5%; actual next = +10%


def _supplier(last_period):
    months, p = [], "2022-01"
    while p <= last_period:
        months.append(p)
        p = shift(p, 1)
    return {"X": [{"period": m, "revenue": 1.0} for m in months]}


FX = {f"{y}-{m:02d}": 30.0 for y in range(2022, 2026) for m in range(1, 13)}


def test_fiscal_quarter_calendar():
    assert fq_months("FY27Q4") == ["2026-11", "2026-12", "2027-01"]
    assert fq_months("FY24Q1") == ["2023-02", "2023-03", "2023-04"]
    assert prev_fq("FY27Q1") == "FY26Q4"


def test_lunar_new_year_deadline_override():
    assert forecast_as_of("2027-01") == datetime(2027, 1, 31, 12, 0, tzinfo=timezone.utc)
    assert forecast_as_of("2026-12") == datetime(2027, 1, 4, 12, 0, tzinfo=timezone.utc)


def test_supplier_months_respect_knowledge_time():
    # Target FY26Q1 = Feb-Apr 2025. On 2025-03-05 only Jan 2025 is knowable, so h must be 0.
    as_of = datetime(2025, 3, 5, tzinfo=timezone.utc)
    call = supplier_call(RELEASES, _supplier("2025-04"), FX, as_of)
    assert call["target_quarter"] == "FY26Q1"
    assert call["supplier_months_known"] == 0
    # On 2025-05-05, Feb and Mar prints are out (by ~Apr 10) but Apr is not (~May 12): h = 2.
    call = supplier_call(RELEASES, _supplier("2025-04"), FX, datetime(2025, 5, 5, tzinfo=timezone.utc))
    assert call["supplier_months_known"] == 2


def test_final_call_refuses_incomplete_quarter():
    with pytest.raises(ValueError):
        supplier_call(RELEASES, _supplier("2025-04"), FX, datetime(2025, 3, 5, tzinfo=timezone.utc), final=True)


def test_primary_is_trailing_median_beat():
    call = supplier_call(RELEASES, _supplier("2025-04"), FX, datetime(2025, 3, 5, tzinfo=timezone.utc))
    # Every beat is 1.10/1.05 - 1, so B-t4 = guide * 1.10/1.05.
    assert call["method"] == "b_t4"
    assert call["point_usd"] == pytest.approx(RELEASES[-1]["guide_mid_usd"] * 1.10 / 1.05)


def test_final_call_refuses_after_cutoff():
    # FY26Q1 = Feb-Apr 2025; all months known by May 12, cutoff May 15.
    ok = supplier_call(RELEASES, _supplier("2025-04"), FX, datetime(2025, 5, 13, tzinfo=timezone.utc), final=True)
    assert ok["version"] == "v3" and ok["supplier_months_known"] == 3
    with pytest.raises(ValueError):
        supplier_call(RELEASES, _supplier("2025-04"), FX, datetime(2025, 5, 16, tzinfo=timezone.utc), final=True)


def test_extra_week_scales_supplier_shadow():
    import math
    from nowcast.nvda import _components
    sup = {"X": {m: 1.0 for m in fq_months("FY27Q4") + fq_months("FY27Q3")}}
    fx = {m: 30.0 for m in sup["X"]}
    c = _components("FY27Q4", 100.0, 110.0, [0.05] * 4, sup, fx, 3)
    assert math.exp(c["supplier"]) == pytest.approx(100.0 * 14 / 13)
