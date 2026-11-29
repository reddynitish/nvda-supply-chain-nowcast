"""NVIDIA revenue vs. its own guidance (T2/T3). v1 is baseline-only per PREREG.md."""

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
