"""Recreate the source-linked starter observations. Values are not imputed."""
import csv
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
P = ROOT / "phase2"
FIELDS = ["ticker","quarter","period_end","metric","value","unit","scope","evidence","source_url","note"]
def read(path):
    with path.open(newline="",encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))
def write(path, fields, rows):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=fields,lineterminator="\n")
        w.writeheader(); w.writerows(rows)
def seed():
    out=[]
    def add(t,q,d,m,v,unit,scope,url,note="",evidence="primary_source_reviewed"):
        if v is None or v=="": return
        out.append(dict(zip(FIELDS,[t,q,d,m,v,unit,scope,evidence,url,note])))
    by_name={r["company"]:r["ticker"] for r in read(P/"data/universe.csv")}
    chart="https://lnkd.in/p/enp2kj9g"
    for r in read(ROOT/"data/raw/article_snapshot.csv"):
        t=by_name[r["company"]]; d=r["report_period_end"]; q="2026Q3"
        for col,m,unit in [("chart_arr_usd_billions","phase1_chart_arr_usd_billions","USD billions"),("chart_cac_payback_months","phase1_chart_payback_months","months")]:
            add(t,q,"",m,r[col],unit,"chart estimate; not issuer-reported",chart,"Phase 1 chart transcription; snapshot quarter label, not verified fiscal end","phase1_carried_forward")
        for col,m,unit in [("large_customer_growth_yoy_pct","large_account_growth_yoy_pct","percent"),("large_customer_current_count","large_account_count","accounts"),("nrr_pct","nrr_pct","percent")]:
            add(t,q,d,m,r[col],unit,"issuer-specific Phase 1 scope",r["source_for_disclosures"],r["note"] or "See Phase 1 source and definition; scope not harmonized","phase1_carried_forward")
        # Prior count from the later disclosure, not a contemporaneous filing.
        if r["large_customer_prior_count"] and d:
            add(t,"2025Q3",str(int(d[:4])-1)+d[4:],"large_account_count",r["large_customer_prior_count"],"accounts","issuer-specific Phase 1 scope",r["source_for_disclosures"],"Prior-year comparison disclosed in 2026; prior period end inferred from anniversary","phase1_carried_forward")
    asana=[
    ("2024Q4","2025-01-31",726,20,96,188334,168730,102261,"news-releases/news-release-details/asana-announces-fourth-quarter-and-fiscal-year-2025-results"),
    ("2025Q1","2025-04-30",728,20,95,187267,168040,99841,"news-releases/news-release-details/asana-announces-first-quarter-fiscal-2026-results"),
    ("2025Q2","2025-07-31",770,19,96,196936,176715,106677,"news-releases/news-release-details/asana-announces-second-quarter-fiscal-2026-results"),
    ("2025Q3","2025-10-31",785,15,96,201033,178726,100243,"node/11571/html"),
    ("2025Q4","2026-01-31",817,13,96,205570,180566,100191,"node/11756/html"),
    ("2026Q1","2026-04-30",817,12,96,205095,179681,92464,"node/12016/html"),
    ("2026Q2","2026-07-31",890,16,97,216429,186104,104384,"news-releases/news-release-details/asana-announces-second-quarter-fiscal-2027-results"),
    ("2026Q3","2026-10-31",941,20,97,219260,190516,106809,"news-releases/news-release-details/asana-announces-third-quarter-fiscal-2027-results")]
    def financial(t,q,d,rev,gp,sm,url):
        for m,val in [("revenue_usd",rev),("gross_profit_usd",gp),("sales_marketing_usd",sm)]:
            add(t,q,d,m,val*1000,"USD","consolidated GAAP quarter",url,"Statement of operations, USD thousands converted to USD")
    for q,d,count,growth,nrr,rev,gp,sm,path in asana:
        url="https://asana.gcs-web.com/"+path
        add("ASAN",q,d,"large_account_count",count,"accounts","annualized GAAP revenue >=100k USD",url)
        add("ASAN",q,d,"large_account_growth_yoy_pct",growth,"percent","annualized GAAP revenue >=100k USD",url,"Reported rounded year-over-year growth")
        add("ASAN",q,d,"nrr_pct",nrr,"percent","all customer dollar-based net retention; trailing four-quarter average",url)
        financial("ASAN",q,d,rev,gp,sm,url)
    def kpis(t,q,d,url,count,growth,nrr,scope,nscope):
        add(t,q,d,"large_account_count",count,"accounts",scope,url)
        add(t,q,d,"large_account_growth_yoy_pct",growth,"percent",scope,url,"Reported rounded year-over-year growth")
        add(t,q,d,"nrr_pct",nrr,"percent",nscope,url)
    kpis("GTLB","2026Q3","2026-10-31","https://ir.gitlab.com/news/news-details/2026/GitLab-Reports-Third-Quarter-Fiscal-Year-2027-Financial-Results/default.aspx",1643,17,119,"ARR >100k USD","dollar-based net retention")
    kpis("FRSH","2026Q3","2026-09-30","https://ir.freshworks.com/news/news-details/2026/Freshworks-Reports-Record-Third-Quarter-2026-Results/default.aspx",1821,25,104,"ARR >100k USD","net dollar retention; reported currency")
    wk="https://newsroom.workiva.com/press-releases/workiva-announces-third-quarter-2026-financial-results"
    kpis("WK","2026Q3","2026-09-30",wk,2853,20,110,"ACV >100k USD; not ARR","subscription and support net retention")
    add("WK","2025Q3","2025-09-30","large_account_count",2372,"accounts","ACV >100k USD; not ARR",wk,"Prior-year comparative in 2026 report")
    br="https://investors.braze.com/news/news-details/2026/Braze-Reports-Fiscal-Third-Quarter-2027-Results/default.aspx"
    for q,d,nrr,count,rev,gp,sm in [("2025Q3","2025-10-31",108,303,190842,128211,88596),("2026Q3","2026-10-31",111,375,236726,155341,101547)]:
        add("BRZE",q,d,"nrr_pct",nrr,"percent","all-customer dollar-based net retention",br,"2025 comparative reported in 2026")
        add("BRZE",q,d,"large_account_count_500k",count,"accounts","ARR >=500k USD; not 100k",br,"2025 comparative reported in 2026")
        financial("BRZE",q,d,rev,gp,sm,br)
    url="https://investors.intapp.com/investor-news/news-details/2026/Intapp-announces-fourth-quarter-and-fiscal-year-2026-financial-results/default.aspx"
    add("INTA","2026Q2","2026-06-30","cloud_arr_usd",495700000,"USD","cloud ARR only",url,"Reported USD millions; not companywide ARR")
    add("INTA","2026Q2","2026-06-30","cloud_nrr_pct",123,"percent","cloud NRR only",url)
    # Second reviewed batch: SentinelOne, all eight fiscal quarter disclosures.
    # Source-reported rounding is preserved; July 2025 has a more precise 10-Q.
    sentinel=[
        ("2024Q4","2025-01-31",920100000,1411,25,225521,168511,128065,"2025/SentinelOne-Announces-Fourth-Quarter-and-Fiscal-Year-2025-Financial-Results"),
        ("2025Q1","2025-04-30",948100000,1459,22,229029,172497,133881,"2025/SentinelOne-Announces-First-Quarter-Fiscal-Year-2026-Financial-Results"),
        ("2025Q2","2025-07-31",1001360000,1513,23,242183,181709,127879,"2025/SentinelOne-Announces-Second-Quarter-Fiscal-Year-2026-Financial-Results"),
        ("2025Q3","2025-10-31",1055300000,1572,20,258913,191062,126562,"2025/SentinelOne-Announces-Third-Quarter-Fiscal-Year-2026-Financial-Results"),
        ("2025Q4","2026-01-31",1119100000,1667,18,271153,196833,136829,"2026/SentinelOne-Announces-Fourth-Quarter-and-Fiscal-Year-2026-Financial-Results"),
        ("2026Q1","2026-04-30",1163000000,1702,17,276657,198692,132111,"2026/SentinelOne-Announces-First-Quarter-Fiscal-Year-2027-Financial-Results"),
        ("2026Q2","2026-07-31",1218000000,1715,13,291981,210418,123545,"2026/SentinelOne-Announces-Second-Quarter-Fiscal-Year-2027-Financial-Results"),
        ("2026Q3","2026-10-31",1276100000,1754,12,314676,228606,119409,"")]
    # Supersede the inherited count and growth with the reviewed disclosure,
    # without changing the original Phase 1 file.
    out=[r for r in out if not(r["ticker"]=="S" and r["quarter"]=="2026Q3" and r["metric"] in ("large_account_count","large_account_growth_yoy_pct"))]
    for q,d,arr,count,growth,rev,gp,sm,path in sentinel:
        url=("https://investors.sentinelone.com/press-releases/news-details/"+path+"/default.aspx") if path else "https://www.sec.gov/Archives/edgar/data/1583708/000158370826000062/sentineloneq327exhibit991.htm"
        arr_url="https://www.sec.gov/Archives/edgar/data/1583708/000158370825000148/s-20250731.htm" if q=="2025Q2" else url
        add("S",q,d,"reported_arr_usd",arr,"USD","companywide annualized subscription, consumption and usage agreements",arr_url,"Reported ARR; release precision retained; July 2025 exact 10-Q thousands")
        add("S",q,d,"large_account_count",count,"accounts","ARR >=100k USD; channel aggregators count as one customer",url)
        add("S",q,d,"large_account_growth_yoy_pct",growth,"percent","ARR >=100k USD; channel aggregators count as one customer",url,"Reported rounded year-over-year growth")
        financial("S",q,d,rev,gp,sm,url)
    for t,arr,url in [
        ("PATH",1998000000,"https://ir.uipath.com/news/detail/485/uipath-reports-third-quarter-fiscal-2027-financial-results"),
        ("CRWD",6260000000,"https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-reports-third-quarter-fiscal-year-2027-financial/"),
        ("PD",504000000,"https://www.pagerduty.com/newsroom/pagerduty-announces-third-quarter-fiscal-2027-financial-results/")]:
        add(t,"2026Q3","2026-10-31","reported_arr_usd",arr,"USD","reported companywide ARR",url,"Issuer-reported ARR; release rounding retained")
    # Original cohort quarterly GAAP history. Each pair records the quarter-only
    # current and prior-year comparative columns from one primary statement.
    out=[r for r in out if not (r["ticker"]=="BRZE" and r["metric"] in ("revenue_usd","gross_profit_usd","sales_marketing_usd"))]
    for p in read(P/"data/original_cohort_financial_pairs.csv")+read(P/"data/expansion_financial_pairs.csv"):
        factor=int(p["statement_multiplier"])
        for side in ("current","prior"):
            if p[side+"_gross_profit"]: assert abs(float(p[side+"_revenue"])-float(p[side+"_cost_of_revenue"])-float(p[side+"_gross_profit"])) <= 1.1
            for metric,col in [("revenue_usd","revenue"),("gross_profit_usd","gross_profit"),("sales_marketing_usd","sales_marketing")]:
                if not p[side+"_"+col]: continue
                value=round(float(p[side+"_"+col])*factor)
                note=f"Quarter-only statement; source units x{factor}; {p['source_locator']}; {side}-year column"
                if side=="prior": note+="; comparative published in later release before cutoff"
                if p["gross_profit_basis"]!="reported_GAAP" and metric=="gross_profit_usd":
                    note+="; gross profit derived from revenue less reported cost of revenue"
                add(p["ticker"],p[side+"_quarter"],p[side+"_period_end"],metric,value,"USD","consolidated GAAP quarter",p["source_url"],note)
    # Promote reviewed issuer KPI values over the original Phase 1 snapshot
    # where definitions were checked; the original data remains unchanged.
    new_kpis=read(P/"data/original_cohort_kpi_observations.csv")+read(P/"data/expansion_retention_observations.csv")
    key=lambda r:(r["ticker"],r["quarter"],r["metric"])
    keys={key(r) for r in new_kpis}
    out=[r for r in out if key(r) not in keys]
    out.extend(new_kpis)
    assert len(out)==len({key(r) for r in out})
    write(P/"data/seed_observations.csv",FIELDS,sorted(out,key=key))
    # Build one audit record per original-cohort quarter, including previously
    # verified SentinelOne history. Do not infer nondisclosure from nulls.
    register=read(P/"data/original_cohort_source_register_candidates.csv")
    for q,d,*_ in sentinel:
        fin=next(r for r in out if r["ticker"]=="S" and r["quarter"]==q and r["metric"]=="revenue_usd")
        n=sum(r["ticker"]=="S" and r["quarter"]==q and r["metric"] in ("reported_arr_usd","large_account_count","large_account_growth_yoy_pct") for r in out)
        register.append(dict(ticker="S",quarter=q,period_end=d,financial_source_url=fin["source_url"],financial_source_basis="current quarter primary source",kpi_candidate_url=fin["source_url"],kpi_review_status="selected_metrics_extracted",reviewed_kpi_observations=n,kpi_note="Previous reviewed SentinelOne batch; not an exhaustive disclosure audit."))
    assert len(register)==192 and len({(r["ticker"],r["quarter"]) for r in register})==192
    write(P/"data/original_cohort_source_register.csv",list(register[0]),sorted(register,key=lambda r:(r["ticker"],r["quarter"])))
    expansion={r["ticker"] for r in read(P/"data/universe.csv") if r["cohort"]!="phase1"}
    fin_pairs=read(P/"data/expansion_financial_pairs.csv")
    fin_meta={(r["ticker"],r[side+"_quarter"]):(r,side) for r in fin_pairs for side in ("current","prior")}
    reg=[]
    for r in out:
        if r["ticker"] not in expansion or r["metric"]!="revenue_usd": continue
        t,q=r["ticker"],r["quarter"]
        ret=[k for k in out if k["ticker"]==t and k["quarter"]==q and k["metric"] in ("nrr_pct","cloud_nrr_pct") and k["evidence"]=="primary_source_reviewed"]
        pair,side=fin_meta.get((t,q),(None,"current"))
        reg.append(dict(ticker=t,quarter=q,period_end=r["period_end"],financial_source_url=r["source_url"],financial_source_basis=side+" quarter statement column",gross_profit_status="not comparable: reported cost excludes D&A" if t=="APPF" else "primary source reviewed",retention_source_url=ret[0]["source_url"] if ret else "",retention_status="exact or approximate reviewed value; consult scope" if ret else "not resolved; no exact reviewed value",review_note="Financial source reviewed; retention targeted, missingness is not proof of nondisclosure."))
    assert len(reg)==208
    write(P/"data/expansion_source_register.csv",list(reg[0]),sorted(reg,key=lambda r:(r["ticker"],r["quarter"])))
if __name__=="__main__": seed()
