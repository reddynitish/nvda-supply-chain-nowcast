**(1) Score: 8.5 / 10**
Cutting physical/GPU distractions, locking `PREREG.md`, and centering on a git-tagged live ledger plus the customs exhibit makes this genuinely hireable.

**(2) Blocking errors to fix before Nov 30, 2026:**
1. **Dec 4 dependency inversion:** Ledger #1 (Dec 4, 12:00 UTC) requires `PREREG.md`, **7 Taiwan forecasts, and NVDA v1**, yet **EDGAR** (NVDA guide/history) and **Frankfurter FX** loaders are scheduled **Dec 5–10**, LNY/FX adjustments **Dec 11–20**, and the **T2 bridge** **Dec 21–31**. You cannot ship a pre-registered NVDA v1 on Dec 4 before its inputs and model exist, or retune the live spec after Dec 11. *Fix:* Move minimal EDGAR + FX + the frozen 1-parameter T1/T2 spec to **Nov 30–Dec 3** (before committing `PREREG.md`), or make Dec 4 T1-only.
2. **2027 Weekend & LNY collisions (missed data + PIT leakage):** **Jan 10, 2027** is Sunday, and Taiwan's 2027 Lunar New Year holiday runs **Feb 4–10** (LNY Day Sat Feb 6). TWSE postpones the 10th-of-month revenue deadline to the **next business day** (**Jan 11**; **Feb 11+**):
   - Snapshotting `t187ap05_L` only **1st–10th** misses postponed Dec/Jan prints; snapshot **1st–15th** (until all 7 post).
   - **Feb 11** ("after all January prints are in") can precede late filings; trigger the final NVDA call *"once all 7 Jan prints post, before NVDA's confirmed earnings date."*
   - Setting historical `assumed` `knowledge_ts` to the **10th, 23:59 Taipei** leaks on past weekend/LNY months; use the **first Taiwan business day ≥ 10th** via `holidays`.

**(3) One improvement:**
State T1's target currency in `PREREG.md`—forecast **TWD** in T1 (avoiding FX forecast error) and convert to USD only in T2.
