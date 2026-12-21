"""Reproduce frozen efficiency cases and association snapshot with stdlib Python.
The R implementation independently checks all cases and estimates in CI."""
from collections import defaultdict
from datetime import date
import math
from seed import P,read,write
from build_panel import QUARTERS
MIN_N=15
SEED=20261220
B=2000
def ranks(xs):
    order=sorted(range(len(xs)),key=lambda i:xs[i]); r=[0.]*len(xs)
    i=0
    while i<len(xs):
        j=i+1
        while j<len(xs) and xs[order[j]]==xs[order[i]]:j+=1
        for k in order[i:j]:r[k]=(i+j+1)/2
        i=j
    return r
def rho(x,y):
    a,b=ranks(x),ranks(y); ma=sum(a)/len(a);mb=sum(b)/len(b)
    va=sum((v-ma)**2 for v in a);vb=sum((v-mb)**2 for v in b)
    return sum((v-ma)*(w-mb) for v,w in zip(a,b))/math.sqrt(va*vb) if va and vb else None
def quantile(x,p):
    pos=(len(x)-1)*p;i=int(pos);return x[i]+(pos-i)*(x[min(i+1,len(x)-1)]-x[i])
def bootstrap(x,y):
    state=SEED; estimates=[];n=len(x)
    for _ in range(B):
        indices=[]
        for _ in range(n):
            state=(state*16807)%2147483647
            indices.append(state%n)
        r=rho([x[i] for i in indices],[y[i] for i in indices])
        if r is not None:estimates.append(r)
    estimates.sort();return quantile(estimates,.025),quantile(estimates,.975),len(estimates)
def build():
    groups=defaultdict(list)
    for r in read(P/"data/panel.csv"):groups[r["ticker"]].append(r)
    obs={(r["ticker"],r["quarter"],r["metric"]):r for r in read(P/"data/observations.csv")}
    audit={r["ticker"]:r for r in read(P/"data/retention_scope_audit.csv")}
    cases=[]
    for t,rs in sorted(groups.items()):
        rs.sort(key=lambda r:r["quarter"]);assert [r["quarter"] for r in rs]==QUARTERS
        fs=("revenue_usd","sales_marketing_usd")
        ds=[date.fromisoformat(r["financial_period_end"]) for r in rs]
        valid=all(70<=(b-a).days<=110 for a,b in zip(ds,ds[1:])) and all(r[m+"_evidence"]=="primary_source_reviewed" and obs[t,r["quarter"],m]["period_end"]==r["financial_period_end"] for r in rs for m in fs)
        assert valid,t
        rev0=sum(float(r["revenue_usd"]) for r in rs[:4]);rev1=sum(float(r["revenue_usd"]) for r in rs[4:])
        sm0=sum(float(r["sales_marketing_usd"]) for r in rs[:4]);sm1=sum(float(r["sales_marketing_usd"]) for r in rs[4:])
        assert sm0>0 and sm1>0 and rev0>0,t
        gp=all(r["gross_profit_usd_evidence"]=="primary_source_reviewed" and obs[t,r["quarter"],"gross_profit_usd"]["period_end"]==r["financial_period_end"] for r in rs)
        delta=rev1-rev0
        gpd=sum(float(r["gross_profit_usd"]) for r in rs[4:])-sum(float(r["gross_profit_usd"]) for r in rs[:4]) if gp else None
        a=audit[t];k=obs.get((t,"2025Q3",a["metric"])) if a["metric"] else None
        if a["eligible_group"]!="excluded":
            assert k and k["evidence"]=="primary_source_reviewed" and k["scope"]==a["reviewed_scope"] and k["period_end"]==rs[3]["financial_period_end"],t
        cases.append(dict(ticker=t,baseline_end=rs[3]["financial_period_end"],outcome_end=rs[7]["financial_period_end"],prior_ltm_revenue_usd=int(rev0),current_ltm_revenue_usd=int(rev1),prior_ltm_sm_usd=int(sm0),current_ltm_sm_usd=int(sm1),delta_ltm_revenue_usd=int(delta),delta_ltm_gross_profit_usd=int(gpd) if gp else "",revenue_efficiency=delta/sm1,revenue_efficiency_prior_spend=delta/sm0,gross_profit_efficiency=gpd/sm1 if gp else "",baseline_nrr_pct=float(k["value"]) if k else "",retention_group=a["eligible_group"],retention_scope=a["reviewed_scope"],baseline_source_url=a["baseline_source_url"]))
    # Freeze test membership before ranking.
    tests=[
      ("primary_nrr_revenue_efficiency","strict","baseline_nrr_pct","revenue_efficiency"),
      ("sensitivity_nrr_gross_profit_efficiency","strict","baseline_nrr_pct","gross_profit_efficiency"),
      ("sensitivity_nrr_prior_spend_efficiency","strict","baseline_nrr_pct","revenue_efficiency_prior_spend"),
      ("sensitivity_broader_nrr_revenue_efficiency","broad","baseline_nrr_pct","revenue_efficiency"),
      ("diagnostic_baseline_revenue_all","all","prior_ltm_revenue_usd","revenue_efficiency"),
      ("diagnostic_baseline_revenue_primary_sample","strict","prior_ltm_revenue_usd","revenue_efficiency")]
    summaries=[]
    for name,subset,x,y in tests:
        z=[r for r in cases if (subset=="all" or subset=="broad" and r["retention_group"]!="excluded" or r["retention_group"]==subset) and r[x]!="" and r[y]!=""]
        n=len(z); xx=[r[x] for r in z]; yy=[r[y] for r in z]
        est=rho(xx,yy) if n>=MIN_N else None
        lo,hi,nb=bootstrap(xx,yy) if est is not None else ("","",0)
        summaries.append(dict(test=name,subset=subset,predictor=x,outcome=y,companies=n,spearman_rho=round(est,9) if est is not None else "",ci_95_low=round(lo,9) if est is not None else "",ci_95_high=round(hi,9) if est is not None else "",bootstrap_valid=nb,status="estimated_exploratory" if est is not None else "not_estimated_gate_or_constant",tickers=";".join(r["ticker"] for r in z)))
    write(P/"results/efficiency_cases.csv",list(cases[0]),[{k:round(v,12) if isinstance(v,float) else v for k,v in r.items()} for r in cases])
    write(P/"results/efficiency_correlations.csv",list(summaries[0]),summaries)
    for r in summaries: print(r["test"],r["companies"],r["spearman_rho"],r["ci_95_low"],r["ci_95_high"])
if __name__=="__main__":build()
