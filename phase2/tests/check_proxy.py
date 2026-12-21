"""Independent calculation for the frozen SentinelOne seed, checked against R."""
import csv,math
from pathlib import Path
root=Path(__file__).resolve().parents[1]
with (root/"data/panel.csv").open() as f:
    rows=[r for r in csv.DictReader(f) if r["ticker"]=="S"]
with (root/"results/proxy_candidates.csv").open() as f:
    observed=list(csv.DictReader(f))
assert len(observed)==4 and {r["ticker"] for r in observed}=={"S"}
for i,o in enumerate(observed,4):
    current=rows[i]
    prior=rows[i-4]
    window=rows[i-3:i+1]
    delta=float(current["reported_arr_usd"])-float(prior["reported_arr_usd"])
    rev=sum(float(x["revenue_usd"]) for x in window)
    gp=sum(float(x["gross_profit_usd"]) for x in window)
    spend=sum(float(x["sales_marketing_usd"]) for x in window)
    expected=12*spend*rev/(delta*gp)
    assert o["quarter"]==current["quarter"]
    assert math.isclose(float(o["blended_net_arr_efficiency_months"]),expected,rel_tol=1e-10)
print("PASS: 4 R proxy case calculations independently verified; no peer-level conclusions.")
