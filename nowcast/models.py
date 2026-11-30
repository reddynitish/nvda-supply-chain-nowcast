"""T1 models (pre-registered in PREREG.md). All forecasts are in TWD.

- seasonal_naive:  y[t-12]
- last_month:      y[t-1]
- sn_mom3:         y[t-12] * (y[t-1]+y[t-2]+y[t-3]) / (y[t-13]+y[t-14]+y[t-15])
- blend (MODEL):   sqrt(last_month * sn_mom3)   <- pre-registered primary model (selected on 2019-2022 only)
"""

import math

from .pit import forecast_as_of, known_as_of

MODELS = ("seasonal_naive", "last_month", "sn_mom3", "blend")
PRIMARY = "blend"


def shift(period: str, months: int) -> str:
    y, m = map(int, period.split("-"))
    idx = y * 12 + (m - 1) + months
    return f"{idx // 12:04d}-{idx % 12 + 1:02d}"


def _series(rows: list[dict]) -> dict[str, float]:
    return {r["period"]: r["revenue"] for r in rows}


def predict(series: dict[str, float], target: str) -> dict[str, float | None]:
    g = lambda k: series.get(shift(target, k))  # noqa: E731
    sn = g(-12)
    lm = g(-1)
    mom = None
    num = [g(-1), g(-2), g(-3)]
    den = [g(-13), g(-14), g(-15)]
    if sn is not None and None not in num and None not in den and sum(den) > 0:
        mom = sn * sum(num) / sum(den)
    blend = math.sqrt(lm * mom) if lm and mom else None
    return {"seasonal_naive": sn, "last_month": lm, "sn_mom3": mom, "blend": blend}


def forecast_one(rows: list[dict], target: str, extra_delay_days: int = 0, as_of=None) -> dict:
    """Forecast `target` using only rows known at `as_of` (default: the target's commit deadline)."""
    known = known_as_of(rows, as_of or forecast_as_of(target), extra_delay_days)
    s = _series(known)
    out = predict(s, target)
    out["last_known_period"] = max(s) if s else None
    return out


def backtest(rows: list[dict], start: str = "2019-01", end: str | None = None, extra_delay_days: int = 0) -> list[dict]:
    """Pseudo-real-time expanding backtest: log errors log(forecast/actual) per model."""
    actual = _series(rows)
    end = end or max(actual)
    out, t = [], start
    while t <= end:
        if t in actual and actual[t] > 0:
            f = forecast_one(rows, t, extra_delay_days)
            rec = {"period": t, "actual": actual[t]}
            for k in MODELS:
                rec[k] = f[k]
                rec[f"err_{k}"] = math.log(f[k] / actual[t]) if f[k] else None
            out.append(rec)
        t = shift(t, 1)
    return out


def interval(errors: list[float], point: float, level: float = 0.8) -> tuple[float, float]:
    """Empirical interval from the last 36 historical log errors (PREREG.md)."""
    e = sorted(errors[-36:])
    if len(e) < 12:
        return (None, None)
    a = (1 - level) / 2
    q = lambda p: e[min(len(e) - 1, max(0, round(p * (len(e) - 1))))]  # noqa: E731
    return (point * math.exp(-q(1 - a)), point * math.exp(-q(a)))
