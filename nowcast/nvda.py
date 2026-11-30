"""NVIDIA revenue vs. its own guidance (T2/T3). v1 is baseline-only per PREREG.md."""

import math
import statistics
from datetime import datetime

AI_ERA_FIRST_QUARTER = "FY24Q1"  # first quarter guided after ChatGPT-era demand began


def beats(releases: list[dict]) -> list[dict]:
    """Actual revenue of quarter i vs. the guide midpoint published with quarter i-1's results."""
    out = []
    for prev, cur in zip(releases, releases[1:]):
        if prev["guide_mid_usd"] and cur["revenue_usd"]:
            out.append({
                "fiscal_quarter": cur["fiscal_quarter"],
                "guide_mid_usd": prev["guide_mid_usd"],
                "guide_published_utc": prev["accepted_utc"],
                "actual_usd": cur["revenue_usd"],
                "actual_published_utc": cur["accepted_utc"],
                "beat_pct": cur["revenue_usd"] / prev["guide_mid_usd"] - 1,
            })
    return out


def _fq_key(fq: str) -> tuple[int, int]:
    return int(fq[2:4]), int(fq[5])


def baseline_call(releases: list[dict], as_of: datetime) -> dict:
    """Guide midpoint x (1 + expanding median AI-era beat), using only releases accepted by `as_of`."""
    known = [r for r in releases if datetime.fromisoformat(r["accepted_utc"].replace("Z", "+00:00")) <= as_of]
    hist = [b for b in beats(known) if _fq_key(b["fiscal_quarter"]) >= _fq_key(AI_ERA_FIRST_QUARTER)]
    latest = known[-1]
    y, q = _fq_key(latest["fiscal_quarter"])
    target = f"FY{y + (q == 4):02d}Q{1 if q == 4 else q + 1}"
    b = sorted(x["beat_pct"] for x in hist)
    med = statistics.median(b)
    p10 = b[max(0, round(0.1 * (len(b) - 1)))]
    p90 = b[min(len(b) - 1, round(0.9 * (len(b) - 1)))]
    g = latest["guide_mid_usd"]
    return {
        "target_quarter": target,
        "type": "baseline-only (guide midpoint x (1 + expanding median AI-era beat))",
        "guide_mid_usd": g,
        "guide_pm_pct": latest["guide_pm_pct"],
        "guide_source_accession": latest["accession"],
        "n_quarters": len(b),
        "median_beat_pct": med,
        "point_usd": g * (1 + med),
        "lo80_usd": g * (1 + p10),
        "hi80_usd": g * (1 + p90),
        "history": hist,
    }


# ---------- Amendment 1 (PREREG.md): v2/v3 supplier-signal calls ----------

TRAILING_BEATS = 4  # B-t4: median of the last 4 beats
WEEKS = {"FY27Q4": 14}  # 53-week fiscal year; every other quarter is 13 weeks
FINAL_CUTOFF_DAY = 15   # v3 must be written by the 15th of the month after the quarter (NVIDIA has never reported before the 16th)
MIN_ERRORS = 8      # minimum historical errors before an empirical interval is reported


def prev_fq(fq: str) -> str:
    y, q = _fq_key(fq)
    return f"FY{y - (q == 1):02d}Q{4 if q == 1 else q - 1}"


def fq_months(fq: str) -> list[str]:
    """Calendar months of an NVIDIA fiscal quarter. FY ends in January: Q1 = Feb-Apr of the prior calendar year."""
    y, q = _fq_key(fq)
    yr = 2000 + y - 1
    start = {1: (yr, 2), 2: (yr, 5), 3: (yr, 8), 4: (yr, 11)}[q]
    out = []
    cy, cm = start
    for _ in range(3):
        out.append(f"{cy:04d}-{cm:02d}")
        cy, cm = (cy + 1, 1) if cm == 12 else (cy, cm + 1)
    return out


def _ai_beats(releases: list[dict]) -> list[dict]:
    return [b for b in beats(releases) if _fq_key(b["fiscal_quarter"]) >= _fq_key(AI_ERA_FIRST_QUARTER)]


def supplier_months_known(target: str, supplier: dict[str, dict[str, float]]) -> int:
    """h = how many leading months of the target quarter every composite supplier has reported."""
    h = 0
    for m in fq_months(target):
        if all(m in s for s in supplier.values()):
            h += 1
        else:
            break
    return h


def _components(target: str, prior_rev: float, guide: float, prior_beats: list[float],
                supplier: dict[str, dict[str, float]], fx: dict[str, float], h: int) -> dict:
    """Log-point forecasts of each method for `target`, from inputs known at the call time."""
    # Medians are taken on percentage beats, exactly as v1's baseline_call does.
    pct = [math.exp(x) - 1 for x in prior_beats]
    out = {"guide_mid": math.log(guide),
           "b_exp": math.log(guide) + math.log1p(statistics.median(pct)),
           "b_t4": math.log(guide) + math.log1p(statistics.median(pct[-TRAILING_BEATS:]))}
    if h:
        usd = lambda ms: sum(s[m] / fx[m] for s in supplier.values() for m in ms)  # noqa: E731
        cur, prev = fq_months(target)[:h], fq_months(prev_fq(target))[:h]
        weeks = WEEKS.get(target, 13) / WEEKS.get(prev_fq(target), 13)  # calendar months don't see the extra week
        out["supplier"] = math.log(prior_rev) + math.log(usd(cur) / usd(prev)) + math.log(weeks)
        out["blend50"] = (out["b_t4"] + out["supplier"]) / 2
    return out


def history(releases: list[dict], supplier: dict[str, dict[str, float]], fx: dict[str, float], h: int) -> list[dict]:
    """Chronological expanding evaluation at horizon h: each quarter uses only earlier beats.

    Supplier data for the evaluated quarter is the first h months (pseudo-real-time: today's vintage).
    """
    bs = _ai_beats(releases)
    rev = {r["fiscal_quarter"]: r["revenue_usd"] for r in releases}
    out = []
    for i, b in enumerate(bs):
        if i < TRAILING_BEATS:
            continue
        q = b["fiscal_quarter"]
        months = fq_months(q)[:h] + fq_months(prev_fq(q))[:h]
        if h and not all(m in s and m in fx for s in supplier.values() for m in months):
            continue
        prior = [math.log(1 + x["beat_pct"]) for x in bs[:i]]
        comp = _components(q, rev[prev_fq(q)], b["guide_mid_usd"], prior, supplier, fx, h)
        out.append({"fiscal_quarter": q, "actual_published_utc": b["actual_published_utc"],
                    **{f"err_{k}": v - math.log(b["actual_usd"]) for k, v in comp.items()}})
    return out


def _band(errors: list[float]) -> tuple[float, float] | None:
    e = sorted(errors)
    if len(e) < MIN_ERRORS:
        return None
    q = lambda p: e[min(len(e) - 1, max(0, round(p * (len(e) - 1))))]  # noqa: E731
    return q(0.1), q(0.9)


def supplier_call(releases: list[dict], supplier_rows: dict[str, list[dict]], fx: dict[str, float],
                  as_of: datetime, final: bool = False) -> dict:
    """Amendment 1: primary point = B-t4 for v2 (interim) and v3 (final, needs h=3).

    The supplier-implied forecast and its 50/50 blend with B-t4 are recorded as SHADOW models and scored,
    because neither beat B-t4 historically (PREREG.md, Amendment 1).
    """
    from .pit import known_as_of
    ts = lambda r: datetime.fromisoformat(r["accepted_utc"].replace("Z", "+00:00"))  # noqa: E731
    known = [r for r in releases if ts(r) <= as_of]
    sup = {sid: {r["period"]: r["revenue"] for r in known_as_of(rows, as_of)} for sid, rows in supplier_rows.items()}
    fx_known = {m: v for m, v in fx.items() if m < as_of.strftime("%Y-%m")}  # completed months only
    latest = known[-1]
    y, q = _fq_key(latest["fiscal_quarter"])
    target = f"FY{y + (q == 4):02d}Q{1 if q == 4 else q + 1}"
    h = supplier_months_known(target, sup)
    if final and h < 3:
        raise ValueError(f"final call needs all 3 months of {target} from every composite supplier; have {h}")
    if final:
        y_, m_ = map(int, fq_months(target)[-1].split("-"))
        y_, m_ = (y_ + 1, 1) if m_ == 12 else (y_, m_ + 1)
        if (as_of.year, as_of.month, as_of.day) > (y_, m_, FINAL_CUTOFF_DAY):
            raise ValueError(f"past the final-call cutoff {y_:04d}-{m_:02d}-{FINAL_CUTOFF_DAY}; no v3 for {target}")
    if h and not all(m in fx_known for m in fq_months(target)[:h]):
        h = 0  # FX not yet available for those months: no supplier component
    prior = [math.log(1 + b["beat_pct"]) for b in _ai_beats(known)]
    comp = _components(target, latest["revenue_usd"], latest["guide_mid_usd"], prior, sup, fx_known, h)
    method = "b_t4"
    hist = [r for r in history(known, sup, fx_known, h) if ts({"accepted_utc": r["actual_published_utc"]}) <= as_of]
    band = _band([r[f"err_{method}"] for r in hist])
    point = comp[method]
    return {
        "version": "v3" if final else "v2",
        "target_quarter": target,
        "supplier_months_known": h,
        "method": method,
        "point_usd": math.exp(point),
        "lo80_usd": math.exp(point - band[1]) if band else None,
        "hi80_usd": math.exp(point - band[0]) if band else None,
        "components_usd": {k: math.exp(v) for k, v in comp.items()},
        "shadow_models": [k for k in ("supplier", "blend50") if k in comp],
        "guide_mid_usd": latest["guide_mid_usd"],
        "guide_source_accession": latest["accession"],
        "historical_mae_pct": {k[4:]: 100 * statistics.mean(abs(r[k]) for r in hist)
                               for k in (hist[0] if hist else {}) if k.startswith("err_")},
        "historical_n": len(hist),
    }
