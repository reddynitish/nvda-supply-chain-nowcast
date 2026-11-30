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
from .nvda import baseline_call, history, supplier_call
from .pit import assumed_knowledge_ts, forecast_as_of, next_month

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
    _nvda_backtest()


def _rows(sid: str, refresh: bool = False) -> list[dict]:
    """FinMind rows, with knowledge_ts = min(our first TWSE observation, the assumed rule) where we saw the print."""
    seen = json.loads(FIRST_OBSERVED.read_text()) if FIRST_OBSERVED.exists() else {}
    rows = sources.finmind_monthly(sid, refresh=refresh)
    for r in rows:
        obs = seen.get(f"{sid}:{r['period']}")
        if obs:
            r["knowledge_ts"] = min(obs["first_observed_utc"], _iso(assumed_knowledge_ts(r["period"])))
    return rows


def _supplier_inputs(refresh: bool = False):
    rows = {sid: _rows(sid, refresh=refresh) for sid in NVDA_COMPOSITE}
    return rows, sources.usd_twd_monthly(refresh=refresh)


def _nvda_backtest() -> None:
    """Expanding-window NVDA evaluation at each supplier horizon h (PREREG.md, Amendment 1)."""
    releases = sources.nvda_earnings()
    rows, fx = _supplier_inputs()
    sup = {sid: {r["period"]: r["revenue"] for r in v} for sid, v in rows.items()}
    out = []
    for h in range(4):
        for r in history(releases, sup, fx, h):
            out.append({"h": h, **{k: (round(100 * v, 2) if k.startswith("err_") else v) for k, v in r.items()}})
    keys = sorted({k for r in out for k in r}, key=lambda k: (not k in ("h", "fiscal_quarter", "actual_published_utc"), k))
    with open(RESULTS / "nvda_backtest.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        w.writerows(out)
    for h in range(4):
        hr = [r for r in out if r["h"] == h]
        maes = {k[4:]: round(statistics.mean(abs(r[k]) for r in hr), 2) for k in keys if k.startswith("err_") and k in hr[0]}
        print(f"NVDA h={h} n={len(hr)} MAE%: {maes}")
    print(f"wrote {RESULTS / 'nvda_backtest.csv'}")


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
        rows = _rows(sid, refresh=True)
        rows_all[sid] = rows
        published = [r for r in rows if r["period"] == target]
        f = forecast_one(rows, target, as_of=min(now, as_of))  # filter at the actual commit time
        hist_errs = [r[f"err_{PRIMARY}"] for r in backtest(rows, start="2019-01", end=_shift(target, -1))
                     if r[f"err_{PRIMARY}"] is not None]
        if f[PRIMARY] is None:  # a required input month is missing: record it, never crash the whole ledger
            print(f"  {name}: missing input months; no forecast")
            fcs.append({"stock_id": sid, "company": name, "target_period": target, "point": None,
                        "status": "no forecast: missing input", "last_known_period": f["last_known_period"]})
            continue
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
    if target == "2026-11":  # v1, frozen before Amendment 1
        nvda = baseline_call(releases, now)
        nvda_out = {k: v for k, v in nvda.items() if k != "history"} | {"version": "v1"}
    else:
        rows, fx = _supplier_inputs(refresh=True)
        nvda = nvda_out = supplier_call(releases, rows, fx, now)
    nvda_out["unit"] = "USD"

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
    for x in (x for x in fcs if x["point"]):
        print(f"  {x['company']:9s} {x['point'] / 1e9:8.1f}B TWD  [{x['lo80'] / 1e9:.1f}, {x['hi80'] / 1e9:.1f}]"
              + ("  ** ALREADY PUBLISHED -> VOID" if x["already_published_at_commit"] else ""))
    _print_nvda(nvda)
    if not args.no_stamp:
        _stamp(out)


def _print_nvda(nvda: dict) -> None:
    band = f"[{nvda['lo80_usd'] / 1e9:.1f}, {nvda['hi80_usd'] / 1e9:.1f}]" if nvda.get("lo80_usd") else "[no band]"
    print(f"  NVDA {nvda['version']} {nvda['target_quarter']}: ${nvda['point_usd'] / 1e9:.1f}B {band} "
          f"(guide ${nvda['guide_mid_usd'] / 1e9:.1f}B)")
    for k, v in nvda.get("components_usd", {}).items():
        print(f"    {k:10s} ${v / 1e9:.1f}B")


def _stamp(path: Path) -> None:
    # check=True: a missing timestamp must fail the run loudly (CI still pushes the file, then goes red).
    subprocess.run([str(Path(sys.executable).parent / "ots"), "stamp", str(path)], check=True)


def cmd_nvda_final(args) -> None:
    """v3: the dated final NVDA call, once all 3 months of the quarter are in from every composite supplier.

    Safe to run repeatedly (CI does): it refuses if the file exists or the quarter is not complete. After
    NVIDIA reports, the target rolls to the next quarter, which cannot be complete yet, so it cannot run late.
    """
    now = _now()
    rows, fx = _supplier_inputs(refresh=True)
    try:
        nvda = supplier_call(sources.nvda_earnings(refresh=True), rows, fx, now, final=True)
    except ValueError as e:
        print(f"no final call: {e}")
        return
    out = LEDGER / f"nvda-{nvda['target_quarter']}-final.json"
    if out.exists():
        print(f"{out} exists; nothing to do")
        return
    rec = {"committed_at_utc": _iso(now), "code_commit": _git_sha(),
           "prereg": "PREREG.md Amendment 1 (see git history at code_commit)",
           "input_data_sha256": hashlib.sha256(json.dumps([rows, fx], sort_keys=True).encode()).hexdigest(),
           "nvda": nvda | {"unit": "USD"}}
    LEDGER.mkdir(exist_ok=True)
    out.write_text(json.dumps(rec, indent=2) + "\n")
    print(f"wrote {out}")
    _print_nvda(nvda)
    if not args.no_stamp:
        _stamp(out)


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
            if fc["point"] is None:
                lines.append(f"| {rec['ledger_cycle']} | {fc['company']} | none | | | | | | {fc['status']} |")
                continue
            rows = sources.finmind_monthly(fc["stock_id"], refresh=args.refresh)
            act = next((r for r in rows if r["period"] == fc["target_period"]), None)
            obs = seen.get(f"{fc['stock_id']}:{fc['target_period']}")
            if obs:  # score against the first print we observed, not a later revised value
                act = {"revenue": obs["revenue"], "create_time": act and act.get("create_time")}
            if act is None:
                lines.append(f"| {rec['ledger_cycle']} | {fc['company']} | {fc['point'] / 1e9:.1f} | pending | | | | | pending |")
                continue
            # Void if any evidence shows the print public at or before commit. Full timestamps where we have them;
            # date-only FinMind create_time is treated conservatively (same day counts as before).
            seen_before = obs and datetime.fromisoformat(obs["first_observed_utc"].replace("Z", "+00:00")) <= committed
            ct = act.get("create_time")
            void = bool(fc["already_published_at_commit"] or seen_before
                        or (ct and ct[:10] <= committed.strftime("%Y-%m-%d")))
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
    lines += _score_nvda(args.refresh)
    (LEDGER / "SCORES.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines[-6:]))


def _score_nvda(refresh: bool) -> list[str]:
    actual = {r["fiscal_quarter"]: r for r in sources.nvda_earnings(refresh=refresh)}
    lines = ["", "## NVIDIA calls", "",
             "| File | Version | Quarter | Point ($B) | Actual ($B) | Error % | Errors of components % |",
             "|---|---|---|---|---|---|---|"]
    for path in sorted(LEDGER.glob("*.json")):
        nv = json.loads(path.read_text()).get("nvda")
        if not nv:
            continue
        a = actual.get(nv["target_quarter"])
        if not a:
            lines.append(f"| {path.name} | {nv['version']} | {nv['target_quarter']} | {nv['point_usd'] / 1e9:.1f} | pending | | |")
            continue
        err = lambda x: f"{100 * math.log(x / a['revenue_usd']):+.1f}"  # noqa: E731
        comps = ", ".join(f"{k} {err(v)}" for k, v in nv.get("components_usd", {}).items())
        lines.append(f"| {path.name} | {nv['version']} | {nv['target_quarter']} | {nv['point_usd'] / 1e9:.1f} | "
                     f"{a['revenue_usd'] / 1e9:.1f} | {err(nv['point_usd'])} | {comps} |")
    return lines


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
    nf = sub.add_parser("nvda-final", help="v3 final NVDA call once the quarter's supplier prints are all in")
    nf.add_argument("--no-stamp", action="store_true")
    nf.set_defaults(fn=cmd_nvda_final)
    s = sub.add_parser("score")
    s.add_argument("--refresh", action="store_true")
    s.set_defaults(fn=cmd_score)
    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
