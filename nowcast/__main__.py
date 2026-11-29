"""CLI: python -m nowcast {backtest,forecast,snapshot,score}."""

import argparse
import csv
import hashlib
import json
import math
import statistics
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

from . import NVDA_COMPOSITE, UNIVERSE, sources
from .models import MODELS, PRIMARY, backtest, forecast_one, interval
from .nvda import baseline_call
from .pit import forecast_as_of, next_month

ROOT = sources.ROOT
LEDGER = ROOT / "ledger"
RESULTS = ROOT / "results"
SNAPSHOTS = ROOT / "data" / "snapshots"
FIRST_OBSERVED = ROOT / "data" / "first_observed.json"
DEV_END = "2022-12"  # model selection window ends here (PREREG.md); 2023+ is held-out


def _now() -> datetime:
    return datetime.now(timezone.utc).replace(microsecond=0)


def _iso(dt: datetime) -> str:
    return dt.strftime("%Y-%m-%dT%H:%M:%SZ")


def _git_sha() -> str | None:
    try:
        return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True, stderr=subprocess.DEVNULL).strip()
    except Exception:
        return None


def cmd_backtest(args) -> None:
    RESULTS.mkdir(exist_ok=True)
    summary = []
    for delay in (0, 3):
        for window, lo, hi in (("dev", "2019-01", DEV_END), ("test", "2023-01", None)):
            agg = {k: [] for k in MODELS}
            for sid, name in UNIVERSE.items():
                bt = backtest(sources.finmind_monthly(sid), start=lo, end=hi, extra_delay_days=delay)
                row = {"company": name, "stock_id": sid, "window": window, "delay_days": delay}
                for k in MODELS:
                    e = [abs(r[f"err_{k}"]) for r in bt if r[f"err_{k}"] is not None]
                    agg[k] += e
                    row[f"mae_{k}_pct"] = round(100 * statistics.mean(e), 2)
                row["n"] = len(bt)
                summary.append(row)
            summary.append({"company": "ALL", "stock_id": "", "window": window, "delay_days": delay,
                            **{f"mae_{k}_pct": round(100 * statistics.mean(v), 2) for k, v in agg.items()},
                            "n": len(agg[PRIMARY])})
    with open(RESULTS / "backtest_summary.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(summary[0]))
        w.writeheader()
        w.writerows(summary)
    for r in summary:
        if r["company"] == "ALL":
            print(r)
    print(f"wrote {RESULTS / 'backtest_summary.csv'}")


def cmd_forecast(args) -> None:
    target = args.target
    as_of = forecast_as_of(target)
    now = _now()
    out = LEDGER / f"{target}.json"
    if out.exists() and not args.overwrite:
        sys.exit(f"{out} exists; forecasts are immutable once written")
    if now > as_of and not args.late:
        sys.exit(f"past the commit deadline {_iso(as_of)}; refusing (use --late to record a void-by-design entry)")

    rows_all, fcs = {}, []
    for sid, name in UNIVERSE.items():
        rows = sources.finmind_monthly(sid, refresh=True)
        rows_all[sid] = rows
        published = [r for r in rows if r["period"] == target]
        f = forecast_one(rows, target)
        hist_errs = [r[f"err_{PRIMARY}"] for r in backtest(rows, start="2019-01", end=_shift(target, -1))
                     if r[f"err_{PRIMARY}"] is not None]
        lo, hi = interval(hist_errs, f[PRIMARY])
        fcs.append({
            "stock_id": sid, "company": name, "target_period": target, "currency": "TWD",
            "model": PRIMARY, "point": round(f[PRIMARY]), "lo80": round(lo), "hi80": round(hi),
            "baselines": {k: round(f[k]) for k in MODELS if k != PRIMARY and f[k]},
            "last_known_period": f["last_known_period"],
            "in_nvda_composite": sid in NVDA_COMPOSITE,
            "already_published_at_commit": bool(published),
        })

    releases = sources.nvda_earnings(refresh=True)
    nvda = baseline_call(releases, now)
    nvda_out = {k: v for k, v in nvda.items() if k != "history"}
    nvda_out.update({"version": "v1" if target == "2026-11" else "see PREREG", "unit": "USD"})

    fingerprint = hashlib.sha256(json.dumps(rows_all, sort_keys=True).encode()).hexdigest()
    rec = {
        "ledger_cycle": target,
        "committed_at_utc": _iso(now),
        "deadline_utc": _iso(as_of),
        "code_commit": _git_sha(),
        "prereg": "PREREG.md (see git history at code_commit)",
        "input_data_sha256": fingerprint,
        "taiwan_forecasts": fcs,
        "nvda": nvda_out,
        "notes": "Intervals: empirical 80% from the last 36 pseudo-real-time log errors of the primary model. "
                 "Any forecast whose target print was public before committed_at_utc is VOID (PREREG.md).",
    }
    LEDGER.mkdir(exist_ok=True)
    out.write_text(json.dumps(rec, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote {out}")
    for x in fcs:
        print(f"  {x['company']:9s} {x['point'] / 1e9:8.1f}B TWD  [{x['lo80'] / 1e9:.1f}, {x['hi80'] / 1e9:.1f}]"
              + ("  ** ALREADY PUBLISHED -> VOID" if x["already_published_at_commit"] else ""))
    print(f"  NVDA {nvda['target_quarter']}: ${nvda['point_usd'] / 1e9:.1f}B "
          f"[{nvda['lo80_usd'] / 1e9:.1f}, {nvda['hi80_usd'] / 1e9:.1f}] (guide ${nvda['guide_mid_usd'] / 1e9:.1f}B)")
    if not args.no_stamp:
        subprocess.run([str(Path(sys.executable).parent / "ots"), "stamp", str(out)], check=False)


def _shift(period: str, k: int) -> str:
    from .models import shift
    return shift(period, k)


def cmd_snapshot(args) -> None:
    snap = sources.twse_monthly_snapshot()
    mine = [sources.parse_twse_row(r) | {"raw": r} for r in snap["payload"] if r.get("公司代號") in UNIVERSE]
    SNAPSHOTS.mkdir(parents=True, exist_ok=True)
    stamp = snap["retrieved_at"]
    (SNAPSHOTS / f"{stamp[:13].replace(':', '')}.json").write_text(
        json.dumps({"retrieved_at": stamp, "url": snap["url"], "rows": mine}, ensure_ascii=False, indent=1))
    seen = json.loads(FIRST_OBSERVED.read_text()) if FIRST_OBSERVED.exists() else {}
    for r in mine:
        key = f"{r['stock_id']}:{r['period']}"
        seen.setdefault(key, {"first_observed_utc": stamp, "revenue": r["revenue"]})
    FIRST_OBSERVED.write_text(json.dumps(seen, indent=1, sort_keys=True))
    print(f"snapshot {stamp}: {len(mine)} rows; first_observed keys: {len(seen)}")


def cmd_score(args) -> None:
    seen = json.loads(FIRST_OBSERVED.read_text()) if FIRST_OBSERVED.exists() else {}
    lines = ["# Live ledger scores", "",
             "Error = log(forecast / actual), shown in %. VOID = the print was public before the forecast was committed.", "",
             "| Cycle | Company | Forecast (B TWD) | Actual (B TWD) | Model err % | Last-month err % | Seasonal-naive err % | In 80% band | Status |",
             "|---|---|---|---|---|---|---|---|---|"]
    tally = {k: [] for k in MODELS}
    for path in sorted(LEDGER.glob("20??-??.json")):
        rec = json.loads(path.read_text())
        committed = datetime.fromisoformat(rec["committed_at_utc"].replace("Z", "+00:00"))
        for fc in rec["taiwan_forecasts"]:
            rows = sources.finmind_monthly(fc["stock_id"], refresh=args.refresh)
            act = next((r for r in rows if r["period"] == fc["target_period"]), None)
            obs = seen.get(f"{fc['stock_id']}:{fc['target_period']}")
            if act is None and obs:
                act = {"revenue": obs["revenue"], "create_time": None}
            if act is None:
                lines.append(f"| {rec['ledger_cycle']} | {fc['company']} | {fc['point'] / 1e9:.1f} | pending | | | | | pending |")
                continue
            release_dates = [d for d in (act.get("create_time"), obs and obs["first_observed_utc"][:10]) if d]
            void = fc["already_published_at_commit"] or any(d < committed.strftime("%Y-%m-%d") for d in release_dates)
            errs = {"blend": math.log(fc["point"] / act["revenue"])}
            for k, v in fc["baselines"].items():
                errs[k] = math.log(v / act["revenue"])
            inband = fc["lo80"] <= act["revenue"] <= fc["hi80"]
            if not void:
                for k, v in errs.items():
                    tally[k].append(abs(v))
            lines.append(
                f"| {rec['ledger_cycle']} | {fc['company']} | {fc['point'] / 1e9:.1f} | {act['revenue'] / 1e9:.1f} | "
                f"{100 * errs['blend']:+.1f} | {100 * errs.get('last_month', float('nan')):+.1f} | "
                f"{100 * errs.get('seasonal_naive', float('nan')):+.1f} | {'yes' if inband else 'no'} | {'VOID' if void else 'scored'} |")
    lines += ["", "## Running mean absolute error (scored forecasts only)", ""]
    for k, v in tally.items():
        if v:
            lines.append(f"- {k}: {100 * statistics.mean(v):.1f}% (n={len(v)})")
    (LEDGER / "SCORES.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines[-6:]))


def main() -> None:
    ap = argparse.ArgumentParser(prog="nowcast")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("backtest").set_defaults(fn=cmd_backtest)
    f = sub.add_parser("forecast")
    f.add_argument("--target", required=True, help="target period YYYY-MM, e.g. 2026-11")
    f.add_argument("--overwrite", action="store_true")
    f.add_argument("--late", action="store_true")
    f.add_argument("--no-stamp", action="store_true")
    f.set_defaults(fn=cmd_forecast)
    sub.add_parser("snapshot").set_defaults(fn=cmd_snapshot)
    s = sub.add_parser("score")
    s.add_argument("--refresh", action="store_true")
    s.set_defaults(fn=cmd_score)
    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
