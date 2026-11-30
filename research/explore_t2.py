# Exploration behind PREREG Amendment 1 (run: PYTHONPATH=. uv run python research/explore_t2.py).
# Kept as an audit trail of what was looked at before the T2 rules were frozen.
import math, statistics
from nowcast import sources, NVDA_COMPOSITE, UNIVERSE
from nowcast.nvda import beats
from nowcast.models import shift
rel = sources.nvda_earnings()
b = {x["fiscal_quarter"]: x for x in beats(rel)}
revq = {r["fiscal_quarter"]: r["revenue_usd"] for r in rel}
ser = {sid: {r["period"]: r["revenue"] for r in sources.finmind_monthly(sid)} for sid in UNIVERSE}
def months(fq):
    y, q = int(fq[2:4]), int(fq[5])
    first = {1:"02",2:"05",3:"08",4:"11"}[q]
    yr = 2000 + y - 1
    m0 = f"{yr}-{first}"
    return [m0, shift(m0,1), shift(m0,2)]
def prevq(fq):
    y,q=int(fq[2:4]),int(fq[5]); return f"FY{y-(q==1):02d}Q{4 if q==1 else q-1}"
names = {"comp": list(NVDA_COMPOSITE), **{UNIVERSE[s]: [s] for s in UNIVERSE}}
qs = [q for q in b if q >= "FY24Q1"]
for h in (1,2,3):
    print("h",h)
    for nm, sids in names.items():
        xs, ys = [], []
        for q in qs:
            cur, pr = months(q)[:h], months(prevq(q))[:h]
            try:
                s = sum(ser[i][m] for i in sids for m in cur)/sum(ser[i][m] for i in sids for m in pr)
            except KeyError: continue
            g = b[q]["guide_mid_usd"]/revq[prevq(q)]
            xs.append(math.log(s)); ys.append(math.log(1+b[q]["beat_pct"]))
            xs[-1] = (xs[-1], math.log(g))
        if len(xs) < 5: continue
        sx = [a for a,_ in xs]; sg=[a-g for a,g in xs]
        print(f"  {nm:9s} n={len(ys)} corr(beat,sup_g)={statistics.correlation(sx,ys):+.2f} corr(beat,sup_g-guide_g)={statistics.correlation(sg,ys):+.2f}")
print("---- controls / leads")
gg = [math.log(b[q]["guide_mid_usd"]/revq[prevq(q)]) for q in qs]
yy = [math.log(1+b[q]["beat_pct"]) for q in qs]
print("corr(beat, guided growth)", round(statistics.correlation(gg,yy),2))
pb = [math.log(1+b[prevq(q)]["beat_pct"]) for q in qs]
print("corr(beat, prev beat)", round(statistics.correlation(pb,yy),2))
idx = list(range(len(qs)))
print("corr(beat, time)", round(statistics.correlation(idx,yy),2))
for q,g,y in zip(qs,gg,yy): print(q, f"guide_g={math.exp(g)-1:+.1%} beat={math.exp(y)-1:+.1%}")
def qgrowth(sids, q, k):
    for _ in range(k): q = prevq(q)
    cur, pr = months(q), months(prevq(q))
    return math.log(sum(ser[i][m] for i in sids for m in cur)/sum(ser[i][m] for i in sids for m in pr))
for k in (1,2):
    for nm, sids in names.items():
        xs=[qgrowth(sids,q,k) for q in qs]
        # partial out time trend: residual corr
        print(f"lead k={k} {nm:9s} corr={statistics.correlation(xs,yy):+.2f}")
print("---- surprise vs blend forecast (detrended)")
from nowcast.models import forecast_one
rows = {sid: sources.finmind_monthly(sid) for sid in UNIVERSE}
fc = {}
def surprise(sids, mlist):
    a = f = 0
    for s in sids:
        for m in mlist:
            key=(s,m)
            if key not in fc: fc[key]=forecast_one(rows[s], m)["blend"]
            a += ser[s][m]; f += fc[key]
    return math.log(a/f)
for h in (1,2,3):
    for nm, sids in names.items():
        xs=[surprise(sids, months(q)[:h]) for q in qs]
        print(f"h={h} {nm:9s} corr={statistics.correlation(xs,yy):+.2f}  corr_vs_resid_beat={statistics.correlation(xs,[y-statistics.median(yy[:i+1]) for i,y in enumerate(yy)]):+.2f}")
print("---- zero-parameter level models: MAE of log(fc/actual), expanding baseline")
for h in (1,2,3):
  for nm in ("comp","TSMC","Quanta","Wiwynn"):
    sids=names[nm]; eb=[]; es=[]; ec=[]
    for i,q in enumerate(qs):
        if i < 4: continue
        med = statistics.median(yy[:i])
        base = math.log(b[q]["guide_mid_usd"]) + med
        sup = math.log(revq[prevq(q)]) + math.log(sum(ser[s][m] for s in sids for m in months(q)[:h])/sum(ser[s][m] for s in sids for m in months(prevq(q))[:h]))
        a = math.log(revq[q])
        eb.append(abs(base-a)); es.append(abs(sup-a)); ec.append(abs((base+sup)/2-a))
    print(f"h={h} {nm:7s} n={len(eb)} baseline={100*statistics.mean(eb):.1f}% supplier={100*statistics.mean(es):.1f}% 50/50={100*statistics.mean(ec):.1f}%")
print("---- USD composite")
fx = sources.usd_twd_monthly()
for h in (1,2,3):
  for nm in ("comp","TSMC"):
    sids=names[nm]; eb=[]; es=[]; ec=[]; signed=[]
    for i,q in enumerate(qs):
        if i < 4: continue
        med = statistics.median(yy[:i])
        base = math.log(b[q]["guide_mid_usd"]) + med
        usd = lambda ms: sum(ser[s][m]/fx[m] for s in sids for m in ms)
        sup = math.log(revq[prevq(q)]) + math.log(usd(months(q)[:h])/usd(months(prevq(q))[:h]))
        a = math.log(revq[q])
        eb.append(abs(base-a)); es.append(abs(sup-a)); ec.append(abs((base+sup)/2-a)); signed.append(((base+sup)/2-a, base-a, q))
    print(f"h={h} {nm:5s} baseline={100*statistics.mean(eb):.1f}% supplier={100*statistics.mean(es):.1f}% 50/50={100*statistics.mean(ec):.1f}%  wins={sum(c<b_ for c,b_ in zip(ec,eb))}/{len(eb)}")
    if h==3 and nm=="comp":
        for c,b_,q in signed: print(f"   {q} combo={100*c:+.1f}% base={100*b_:+.1f}%")
print("---- beat-decay: expanding vs trailing-4 median")
for w in (None, 4, 6):
    e=[];sg=[]
    for i,q in enumerate(qs):
        if i<4: continue
        hist = yy[:i] if w is None else yy[max(0,i-w):i]
        f = math.log(b[q]["guide_mid_usd"]) + statistics.median(hist); a=math.log(revq[q])
        e.append(abs(f-a)); sg.append(f-a)
    print(w, f"MAE={100*statistics.mean(e):.1f}% bias={100*statistics.mean(sg):+.1f}%")
