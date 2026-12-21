"""Verify every R case estimate independently from the original frozen panel."""
import csv,math
from datetime import date
from pathlib import Path
from collections import defaultdict
root=Path(__file__).resolve().parents[1]
def read(path):
    with path.open() as f: return list(csv.DictReader(f))
groups=defaultdict(list)
for r in read(root/"data/panel.csv"): groups[r["ticker"]].append(r)
arr={(r["ticker"],r["quarter"]):r for r in read(root/"data/observations.csv") if r["metric"]=="reported_arr_usd"}
observed={(r["ticker"],r["quarter"]):r for r in read(root/"results/proxy_candidates.csv")}
expected={}
for ticker,rows in groups.items():
    rows.sort(key=lambda x:x["quarter"])
    for i in range(4,8):
        current,prior=rows[i],rows[i-4]
        a,b=arr.get((ticker,current["quarter"])),arr.get((ticker,prior["quarter"]))
        if not a or not b or a["scope"]!=b["scope"]: continue
        if any(v["evidence"]!="primary_source_reviewed" for v in (a,b)): continue
        if a["period_end"]!=current["financial_period_end"] or b["period_end"]!=prior["financial_period_end"]: continue
        window=rows[i-3:i+1]
        if not all(x["financials_complete_same_end"]=="yes" and all(x[m+"_evidence"]=="primary_source_reviewed" for m in ("revenue_usd","gross_profit_usd","sales_marketing_usd")) for x in window): continue
        dates=[date.fromisoformat(x["financial_period_end"]) for x in rows[i-4:i+1]]
        if not all(70 <= (d2-d1).days <= 110 for d1,d2 in zip(dates,dates[1:])): continue
        delta=float(a["value"])-float(b["value"])
        rev=sum(float(x["revenue_usd"]) for x in window)
        gp=sum(float(x["gross_profit_usd"]) for x in window)
        spend=sum(float(x["sales_marketing_usd"]) for x in window)
        if delta<=0 or rev<=0 or gp<=0 or gp>rev or spend<0: continue
        expected[(ticker,current["quarter"])]=12*spend*rev/(delta*gp)
assert len(expected)==15 and {k[0] for k in expected}=={"S","PATH","CRWD","PD"}, expected
assert expected.keys()==observed.keys()
for key,v in expected.items():
    assert math.isclose(float(observed[key]["blended_net_arr_efficiency_months"]),v,rel_tol=1e-10)
print(f"PASS: {len(expected)} R proxy case calculations independently verified; no peer-level conclusions.")
