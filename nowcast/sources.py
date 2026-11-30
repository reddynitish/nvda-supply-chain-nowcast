"""Loaders for free, no-key public sources. Every fetch is cached with its retrieval time."""

import html
import json
import re
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "data" / "cache"
SEC_UA = "nvda-supply-chain-nowcast research-script contact@example.com"


def _utcnow() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def http_get(url: str, ua: str = "Mozilla/5.0 (research script)", retries: int = 3) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": ua, "Accept-Encoding": "identity"})
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except Exception:
            if attempt == retries - 1:
                raise
            time.sleep(2 * (attempt + 1))


def cached_json(key: str, url: str, refresh: bool = False, ua: str | None = None) -> dict:
    """Fetch JSON with a local cache. Returns {"retrieved_at": ..., "url": ..., "payload": ...}."""
    path = CACHE / f"{key}.json"
    if path.exists() and not refresh:
        return json.loads(path.read_text())
    payload = json.loads(http_get(url, ua) if ua else http_get(url))
    rec = {"retrieved_at": _utcnow(), "url": url, "payload": payload}
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(rec, ensure_ascii=False))
    return rec


# ---------- Taiwan monthly revenue ----------

def finmind_monthly(stock_id: str, refresh: bool = False) -> list[dict]:
    """Monthly revenue (TWD) from FinMind. Rows: period 'YYYY-MM', revenue, create_time."""
    url = (
        "https://api.finmindtrade.com/api/v4/data?dataset=TaiwanStockMonthRevenue"
        f"&data_id={stock_id}&start_date=2017-01-01"
    )
    rec = cached_json(f"finmind_{stock_id}", url, refresh=refresh)
    if rec["payload"].get("msg") != "success":
        raise RuntimeError(f"FinMind error for {stock_id}: {rec['payload'].get('msg')}")
    rows = []
    for x in rec["payload"]["data"]:
        rows.append({
            "stock_id": stock_id,
            "period": f"{x['revenue_year']:04d}-{x['revenue_month']:02d}",
            "revenue": float(x["revenue"]),
            "create_time": x.get("create_time") or None,
        })
    return rows


def usd_twd_monthly(refresh: bool = False) -> dict[str, float]:
    """Monthly average TWD per USD (Frankfurter v2, ECB-derived daily rates). Key 'YYYY-MM'."""
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    url = f"https://api.frankfurter.dev/v2/rates?base=USD&quotes=TWD&from=2018-10-01&to={today}"
    rec = cached_json("frankfurter_usd_twd", url, refresh=refresh)
    by_month: dict[str, list[float]] = {}
    for x in rec["payload"]:
        by_month.setdefault(x["date"][:7], []).append(x["rate"])
    return {m: sum(v) / len(v) for m, v in by_month.items()}


def twse_monthly_snapshot() -> dict:
    """Latest-month revenue table for all TWSE-listed companies (no history)."""
    url = "https://openapi.twse.com.tw/v1/opendata/t187ap05_L"
    return {"retrieved_at": _utcnow(), "url": url, "payload": json.loads(http_get(url))}


def parse_twse_row(row: dict) -> dict:
    """ROC-calendar period '11510' -> '2026-10'; revenue reported in thousands of TWD."""
    ym = row["資料年月"]
    year, month = int(ym[:-2]) + 1911, int(ym[-2:])
    return {
        "stock_id": row["公司代號"],
        "period": f"{year:04d}-{month:02d}",
        "revenue": float(row["營業收入-當月營收"]) * 1000.0,
    }


# ---------- NVIDIA earnings releases (SEC EDGAR) ----------

_SCALE = {"billion": 1e9, "million": 1e6}


def _text(raw: bytes) -> str:
    t = re.sub(r"<[^>]+>", " ", raw.decode("utf-8", "ignore"))
    t = html.unescape(t).replace("\xa0", " ")
    return re.sub(r"\s+", " ", t)


def parse_nvda_release(text: str) -> dict:
    """Extract quarterly revenue and next-quarter revenue guidance from an NVIDIA earnings release."""
    rev = re.search(
        r"(?:[Rr]ecord )?(?:quarterly )?[Rr]evenue (?:for the (?:first|second|third|fourth) quarter )?"
        r"(?:was|of) \$([\d.,]+) (billion|million)",
        text,
    )
    guide = re.search(
        r"[Rr]evenue is expected to be \$([\d.,]+) (billion|million),? plus or minus (\d+(?:\.\d+)?)%",
        text,
    )
    out = {"revenue_usd": None, "guide_mid_usd": None, "guide_pm_pct": None}
    if rev:
        out["revenue_usd"] = float(rev.group(1).replace(",", "")) * _SCALE[rev.group(2)]
    if guide:
        out["guide_mid_usd"] = float(guide.group(1).replace(",", "")) * _SCALE[guide.group(2)]
        out["guide_pm_pct"] = float(guide.group(3))
    return out


def nvda_earnings(refresh: bool = False) -> list[dict]:
    """One row per NVIDIA earnings 8-K: fiscal quarter, SEC acceptance time, revenue, next-quarter guide."""
    subs = cached_json(
        "sec_nvda_submissions", "https://data.sec.gov/submissions/CIK0001045810.json", refresh, SEC_UA
    )["payload"]["filings"]["recent"]
    out = []
    for i, form in enumerate(subs["form"]):
        if form != "8-K" or "2.02" not in subs["items"][i]:
            continue
        acc = subs["accessionNumber"][i]
        folder = f"https://www.sec.gov/Archives/edgar/data/1045810/{acc.replace('-', '')}"
        idx = cached_json(f"sec_nvda_idx_{acc}", f"{folder}/index.json", False, SEC_UA)["payload"]
        pr = [it["name"] for it in idx["directory"]["item"] if re.fullmatch(r"q[1-4]fy\d\dpr\.htm", it["name"])]
        if not pr:
            continue
        path = CACHE / f"sec_nvda_pr_{acc}.txt"
        if not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(_text(http_get(f"{folder}/{pr[0]}", SEC_UA)))
            time.sleep(0.2)
        m = re.match(r"q([1-4])fy(\d\d)pr", pr[0])
        row = {
            "fiscal_quarter": f"FY{m.group(2)}Q{m.group(1)}",
            "accession": acc,
            "accepted_utc": subs["acceptanceDateTime"][i].replace(".000Z", "Z"),
            **parse_nvda_release(path.read_text()),
        }
        out.append(row)
    return sorted(out, key=lambda r: r["accepted_utc"])
