**Build a narrower version. Original idea is three projects joined by an unproven revenue bridge.** Strong hiring evidence would be disciplined measurement, timing and falsification—not “I predicted NVIDIA with alternative data.”

Research checked November 26, 2026. Access claims below distinguish documented APIs from authenticated endpoints actually tested; I did not authenticate or collect production datasets.

**A. Would a PM care?**

Taiwan monthly sales are established public information. Assume every semiconductor analyst watches them. “Taiwan sales → NVDA” is not differentiated; I cannot substantiate that equivalent sell-side research is universally free.

What would impress me: one precise hypothesis, an auditable information set, incremental accuracy over sensible baselines, and an explanation of failed quarters. A polished dashboard with correlations between exponentially growing series would not.

Position this as **fundamental research with quantitative discipline**. It demonstrates little about broader quantitative investing unless the validation is unusually strong.

**B. Statistical reality**

Your ~10–14-quarter framing is directionally right, depending on the AI-era start date. Effective independent observations are fewer because growth, product cycles and forecasts overlap.

You can honestly test:

- A tiny, economically specified model using expanding-window forecasts and fixed information cutoffs.
- Dollar/percentage forecast errors against prior-quarter growth and a simple fundamental baseline; show every quarter.
- Sensitivity to excluding individual quarters and changing plausible shipment lags.

You cannot credibly validate a many-feature model, optimize dozens of lags, or infer trading alpha. Monthly observations do not create additional quarterly revenue outcomes.

**Surprise is economically preferable, statistically no larger.** Data Center consensus is harder to obtain than consolidated revenue consensus. NVIDIA’s consolidated guidance is not Data Center guidance.

I found no verified, comprehensive **free historical point-in-time Data Center consensus** source. FMP explicitly says its estimates endpoint reflects current consensus, requiring local snapshots to measure revisions. Use timestamped contemporaneous articles selectively, university subscriptions if available, or start collecting expectations prospectively. Never label current historical-period estimates “as known then.” [FMP explanation](https://site.financialmodelingprep.com/education/calendar/build-an-earnings-revision-pressure-signal-estimate-drift-monitor)

A supplier-month target provides more observations, although firms share common shocks. Crucially, forecast its print **before publication**, not quarterly revenue after all three monthly figures are known.

**C. Source audit**

- **TWSE/MOPS:** Free [TWSE OpenAPI](https://openapi.twse.com.tw/) includes `t187ap05_L`; treat it as a current snapshot, not a vintage database. Historical monthly tables/company releases exist, but I could not directly validate the legacy MOPS historical URL during this check. [TSMC’s archive](https://investor.tsmc.com/english/monthly-revenue/2026) supplies downloadable/readable history. Capture original releases, corrections, retrieval times and hashes. A table-generation date is not issuer publication time. The [rule](https://twse-regulation.twse.com.tw/ENG/EN/law/DAT0601.aspx?FLCODE=FL007250&FLDATE=20250408&LSER=001) says preceding-month revenue by the 10th; actual dates matter—TSMC’s June 2026 release was delayed to July 13 by a typhoon. [Calendar](https://investor.tsmc.com/english/financial-calendar)

- **Taiwan customs/MOF:** Free [official query system](https://portal.sw.nat.gov.tw/APGA/GA30E), supporting 2/4/6/8/11-digit codes; [open-data catalog](https://data.gov.tw/en/datasets/6053) offers monthly CSV. **I did not verify a documented general-purpose public API delivering arbitrary historical HS-country queries.** Do not promise one. `847150` means processing units, `847180` other ADP units, `847330` parts/accessories, `854231` processors/controllers—not AI-server/GPU identifiers. Four-digit 8471/8542 are especially broad; check classification changes and confidentiality suppression.

- **UN Comtrade:** Free registered API: **100,000 records/call, 500 calls/day, one call/second**; anonymous preview: 500 records. [Limits](https://comtrade.un.org/en/subscriptions), [API](https://comtrade.un.org/en/api-docs). Monthly availability varies by reporter, with **no guaranteed publication schedule**. Query availability/release metadata; do not assume one universal lag. [Official explanation](https://uncomtrade.org/docs/data-availability/)

- **US Census:** Free, programmatic monthly HS imports from January 2010; API key now required. Query `I_COMMODITY=847150`, Taiwan `CTY_CODE=5830`, Mexico `2010`, and `GEN_VAL_MO`; distinguish general imports from consumption imports. Monthly releases and annual revisions mean today’s history is not automatically vintage history. [Documentation](https://www.census.gov/data/developers/data-sets/international-trade.html)

- **Vast.ai:** Documented offer-search API, with API-key authentication; prices and rentable listings, not marketwide installed capacity or utilization. [API](https://vast.ai/developers/api)
- **RunPod:** Use authenticated REST v2 catalog endpoints. REST v1 **retired November 15, 2026**; GraphQL retirement announced for early 2027. Building around GraphQL now is avoidable technical debt. [Release notes](https://docs.runpod.io/release-notes)
- **Lambda:** Authenticated `/api/v1/instance-types` returns prices and regions with capacity—not GPU counts. [API](https://docs.lambda.com/api/cloud)
- **TensorDock:** Marketplace and documented hostnode integration remain present; a dependable anonymous historical feed was not verified. Treat access/schema as a feasibility gate. [Documentation](https://docs.tensordock.com/whitelabel/customize-whitelabel-storefront)
- **Shadeform:** Keyed `/v1/instances/types` exposes price/specifications and regional availability. Deduplicate underlying providers; separate spot/on-demand. [API](https://docs.shadeform.ai/api-reference/instances/instances-types)
- **Existing indices:** “No history exists” is false. [SemiAnalysis](https://semianalysis.com/gpu-pricing-api/) sells historical/live API data; its nine-year claim covers the broader dataset, not nine years of H100. [Ornn](https://data.ornn.com/markets) offers three months’ daily GPU history free; deeper/hourly access is paid. [Silicon Data](https://www.silicondata.com/pricing) restricts deeper history by tier. Public charts do not imply free historical API rights.

**D. Biggest failure modes**

Mexico assembly can bypass Taiwan finished-server exports; consolidated Taiwanese revenue can include overseas production. Adding both can double-count activity. Foundry revenue, accelerator delivery, rack acceptance and rental deployment occur at different stages: **a fixed 1–2-month lead is a hypothesis**.

Supplier revenue mixes NVIDIA, competing accelerators, phones and conventional servers. FX, principal-versus-agent accounting and GPU procurement arrangements change revenue per rack. Blackwell changes configurations, ASPs and acceptance timing. NVIDIA Data Center also includes networking.

Rental listings sample marginal merchant capacity. Disappearance can mean rental, withdrawal or outage. Falling prices can reflect better supply **or** weaker demand. Neither directly measures hyperscaler purchases.

Comtrade anomalies justify investigation, not allegations of diversion: HS codes do not identify chips, end users or ultimate destinations.

**E. Ranked scope**

**1. Build “Taiwan AI-server monthly print nowcast,” focused on Wiwynn**, with a small peer panel and NVDA implications as a secondary research bridge. Forecast before disclosure; compare against seasonal-naive and company-trend baselines.

**2. Original NVDA project**, only if narrowed to Taiwan releases plus a Mexico cross-check. Drop diversion detection; keep GPU monitoring as an optional appendix.

**F. Six-week plan**

- **Week 1:** Source feasibility, publication/revision audit, accounting map; kill unsupported feeds.
- **Week 2:** Historical panel, fiscal-calendar mapping, FX, trading-day/Lunar New Year treatment; label revised-history limitations.
- **Week 3:** Freeze hypotheses, cutoffs, baselines and evaluation; run chronological tests.
- **Week 4:** Error attribution, ablations, regime breaks and missing-data stress tests.
- **Week 5:** Timestamp an immutable live forecast with range, assumptions and invalidation conditions.
- **Week 6:** Deliver **one-page PM memo**, 4–6-page research note, three decisive charts, reproducible repo/data dictionary and forecast ledger.

A live result may arrive later. Publish the postmortem regardless. One successful call is evidence of process—not proof of edge.