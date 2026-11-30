"""Point-in-time rules: when each data point became knowable, and filtering to what was known as of a date."""

from datetime import date, datetime, timedelta, timezone
from functools import lru_cache
from zoneinfo import ZoneInfo

import holidays

TAIPEI = ZoneInfo("Asia/Taipei")


@lru_cache(maxsize=None)
def _tw_holidays(year: int):
    return holidays.TW(years=year)


def is_tw_business_day(d: date) -> bool:
    return d.weekday() < 5 and d not in _tw_holidays(d.year)


def next_month(period: str) -> tuple[int, int]:
    y, m = map(int, period.split("-"))
    return (y + 1, 1) if m == 12 else (y, m + 1)


def assumed_knowledge_ts(period: str, extra_delay_days: int = 0) -> datetime:
    """Conservative availability of a Taiwan monthly revenue print for `period` ('YYYY-MM').

    Rule (PREREG.md): first Taiwan business day on or after the 10th of the following month,
    23:59 Taipei, plus optional extra delay for sensitivity tests. Returned in UTC.
    """
    y, m = next_month(period)
    d = date(y, m, 10)
    while not is_tw_business_day(d):
        d += timedelta(days=1)
    d += timedelta(days=extra_delay_days)
    return datetime(d.year, d.month, d.day, 23, 59, tzinfo=TAIPEI).astimezone(timezone.utc)


DEADLINE_OVERRIDES = {"2027-01": datetime(2027, 1, 31, 12, 0, tzinfo=timezone.utc)}  # Lunar New Year cycle


def forecast_as_of(target_period: str) -> datetime:
    """Commit time for forecasting `target_period`: the 4th of the following month, 12:00 UTC (PREREG exceptions apply)."""
    if target_period in DEADLINE_OVERRIDES:
        return DEADLINE_OVERRIDES[target_period]
    y, m = next_month(target_period)
    return datetime(y, m, 4, 12, 0, tzinfo=timezone.utc)


def knowledge_ts(row: dict, extra_delay_days: int = 0) -> datetime:
    """Use the verified timestamp if the row carries one, else the conservative assumed rule."""
    if row.get("knowledge_ts"):
        return datetime.fromisoformat(row["knowledge_ts"].replace("Z", "+00:00"))
    return assumed_knowledge_ts(row["period"], extra_delay_days)


def known_as_of(rows: list[dict], as_of: datetime, extra_delay_days: int = 0) -> list[dict]:
    """Only rows whose data had become available at or before `as_of`."""
    return [r for r in rows if knowledge_ts(r, extra_delay_days) <= as_of]
