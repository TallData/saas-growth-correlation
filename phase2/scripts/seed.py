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
    write(P/"data/seed_observations.csv",FIELDS,sorted(out,key=lambda r:(r["ticker"],r["quarter"],r["metric"])))
if __name__=="__main__": seed()
