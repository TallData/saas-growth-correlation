"""Materialize the full candidate grid, retaining missingness and provenance."""
import argparse
from collections import Counter, defaultdict
from datetime import date
from seed import P, read, write, FIELDS

QUARTERS=["2024Q4","2025Q1","2025Q2","2025Q3","2025Q4","2026Q1","2026Q2","2026Q3"]
ENDS=[date.fromisoformat(x) for x in ["2024-12-31","2025-03-31","2025-06-30","2025-09-30","2025-12-31","2026-03-31","2026-06-30","2026-09-30"]]
CORE=["revenue_usd","gross_profit_usd","sales_marketing_usd","reported_arr_usd","nrr_pct","large_account_count","large_account_growth_yoy_pct","reported_new_logo_cac_payback_months"]
OTHER=["large_account_count_500k","subscription_arr_usd","digital_media_arr_usd","next_generation_security_arr_usd","cloud_arr_usd","cloud_nrr_pct","phase1_chart_arr_usd_billions","phase1_chart_payback_months"]
METRICS=CORE+OTHER

def assign_quarter(d):
    d=date.fromisoformat(d) if isinstance(d,str) else d
    distances=[abs((d-x).days) for x in ENDS]
    i=distances.index(min(distances))
    return QUARTERS[i] if distances[i]<=45 else None

def build(out, sec_path=None):
    u=read(P/"data/universe.csv")
    seed=read(P/"data/seed_observations.csv")
    sec=read(sec_path) if sec_path and sec_path.exists() else []
    lookup={}
    tickers={r["ticker"] for r in u}
    for row in sec+seed:  # curated observations take priority over unreviewed automated candidates
        k=(row["ticker"],row["quarter"],row["metric"])
        assert k[0] in tickers and k[1] in QUARTERS and k[2] in METRICS,k
        assert row["source_url"].startswith("https://"),k
        assert row["value"]!="" and float(row["value"])==float(row["value"]),k
        if row["period_end"]: assert assign_quarter(row["period_end"])==k[1],k
        if k in lookup and row["evidence"]=="sec_standard_candidate": raise ValueError(k)
        lookup[k]=row
    panel=[]
    for co in u:
        for q in QUARTERS:
            row=dict(co,quarter=q,nominal_end=ENDS[QUARTERS.index(q)].isoformat())
            for m in METRICS:
                o=lookup.get((co["ticker"],q,m),{})
                row[m]=o.get("value","")
                row[m+"_evidence"]=o.get("evidence","not_collected")
                if m in CORE: row[m+"_scope"]=o.get("scope","")
            fin=[lookup.get((co["ticker"],q,m),{}) for m in CORE[:3]]
            dates={o.get("period_end","") for o in fin if o}
            row["financial_period_end"]=next(iter(dates)) if len(dates)==1 else ""
            compatible=all(fin) and len(dates)==1 and "" not in dates
            row["financials_complete_same_end"]="yes" if compatible else "no"
            rev=float(row["revenue_usd"]) if row["revenue_usd"] else 0
            row["gross_margin_pct"]=round(100*float(row["gross_profit_usd"])/rev,6) if compatible and rev>0 else ""
            row["sales_marketing_pct"]=round(100*float(row["sales_marketing_usd"])/rev,6) if len(dates)==1 and row["sales_marketing_usd"] and rev>0 else ""
            panel.append(row)
    assert len(panel)==400 and len({(r["ticker"],r["quarter"]) for r in panel})==400
    # No derived ARR payback without verified total ARR and a reconciled financial history.
    write(out/"data/panel.csv",list(panel[0]),panel)
    write(out/"data/observations.csv",FIELDS,sorted(lookup.values(),key=lambda r:(r["ticker"],r["quarter"],r["metric"])))
    by_metric=[]
    for m in METRICS:
        c=Counter(r[m+"_evidence"] for r in panel)
        by_metric.append(dict(metric=m,possible=400,primary_reviewed=c["primary_source_reviewed"],phase1_carried_forward=c["phase1_carried_forward"],sec_standard_candidate=c["sec_standard_candidate"],not_collected=c["not_collected"],present=400-c["not_collected"]))
    write(out/"results/availability_by_metric.csv",list(by_metric[0]),by_metric)
    for field in ["ticker","quarter"]:
        groups=defaultdict(list)
        for row in panel: groups[row[field]].append(row)
        summaries=[]
        for label,rows in groups.items():
            summaries.append({field:label,"candidate_rows":len(rows),"rows_with_any_core_metric":sum(any(r[m]!="" for m in CORE) for r in rows),"financials_complete_same_end":sum(r["financials_complete_same_end"]=="yes" for r in rows),**{m+"_present":sum(r[m]!="" for r in rows) for m in CORE}})
        write(out/f"results/availability_by_{'company' if field=='ticker' else field}.csv",list(summaries[0]),summaries)
    print(f"Grid: {len(u)} companies x {len(QUARTERS)} quarters = {len(panel)}. Rows with at least one core metric: {sum(any(r[m]!='' for m in CORE) for r in panel)}.")
    print(f"Evidence: {Counter(r['evidence'] for r in lookup.values())}")
    return panel

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--out",default=str(P),type=__import__("pathlib").Path)
    ap.add_argument("--sec",type=__import__("pathlib").Path)
    args=ap.parse_args()
    build(args.out,args.sec)
