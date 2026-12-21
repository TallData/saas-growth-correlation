"""Collect standardized SEC companyfacts, without inventing missing metrics.
Live only by explicit invocation. Output candidates, not audited observations.
"""
import argparse, json, os, time
from datetime import date
from pathlib import Path
from urllib.request import Request,urlopen
from urllib.error import HTTPError,URLError
from seed import P,read,write,FIELDS
from build_panel import assign_quarter,QUARTERS,ENDS
CUTOFF="2026-12-20"
TAGS={
"revenue_usd":["RevenueFromContractWithCustomerExcludingAssessedTax","SalesRevenueNet","Revenues"],
"gross_profit_usd":["GrossProfit"],
"sales_marketing_usd":["SellingAndMarketingExpense"],
}
FORMS={"10-K","10-Q","20-F","40-F","6-K"}
UA=os.getenv("SEC_USER_AGENT","SaaS Growth Correlation Research https://github.com/TallData/saas-growth-correlation")
class AccessStopped(Exception): pass

def get(url):
    time.sleep(1)
    try:
        with urlopen(Request(url,headers={"User-Agent":UA,"Accept":"application/json"}),timeout=35) as r:
            return json.load(r)
    except HTTPError as e:
        if e.code in (403,429): raise AccessStopped(f"HTTP {e.code}; stopped, no automatic retries") from e
        raise
    except URLError as e:
        raise AccessStopped(f"Network unavailable: {e.reason}; stopped") from e

def days(a,b):
    return (date.fromisoformat(b)-date.fromisoformat(a)).days+1

def choose(facts,tags,q):
    """Choose one period and tag; direct quarter preferred, then annual minus 9 months.
    Restrict to filings available by cutoff. Do not use YTD as quarterly."""
    potential=[]
    for rank,tag in enumerate(tags):
        entries=facts.get(tag,{}).get("units",{}).get("USD",[])
        usable=[x for x in entries if x.get("start") and x.get("end") and x.get("filed","9999")<=CUTOFF and x.get("form","").replace("/A","") in FORMS and x.get("accn") and isinstance(x.get("val"),(int,float))]
        for x in usable:
            if assign_quarter(x["end"])!=q: continue
            duration=days(x["start"],x["end"])
            if 70<=duration<=110:
                potential.append((rank,0,x,None,tag))
            elif 340<=duration<=385:
                prior=[y for y in usable if y["start"]==x["start"] and 245<=days(y["start"],y["end"])<=305 and 70<=(date.fromisoformat(x["end"])-date.fromisoformat(y["end"])).days<=110 and y["filed"]<=x["filed"]]
                if prior:
                    y=max(prior,key=lambda a:(a["filed"],a["end"],a["accn"]))
                    potential.append((rank,1,x,y,tag))
    if not potential: return None
    # Pick nearest actual end before tag priority and filed freshness; prefer direct if same end.
    nominal=ENDS[QUARTERS.index(q)]
    potential.sort(key=lambda p:(p[2]["filed"],p[2]["accn"]),reverse=True)
    rank,method,x,y,tag=min(potential,key=lambda p:(abs((date.fromisoformat(p[2]["end"])-nominal).days),p[1],p[0]))
    return x,y,tag

def collect(out):
    universe=read(P/"data/universe.csv")
    rows=[]; audit=[]; stop=""
    try:
        mapping=get("https://www.sec.gov/files/company_tickers.json")
        cikmap={x["ticker"].upper():x["cik_str"] for x in mapping.values()}
    except (AccessStopped,HTTPError,ValueError) as e:
        stop=f"ticker lookup failed: {e}"; cikmap={}
    for co in universe:
        ticker=co["ticker"]; cik=cikmap.get(ticker)
        status="not_attempted"; note=stop; count=0
        if not stop:
            if not cik: status="ticker_not_resolved"; note="Check historical ticker and CIK manually"
            else:
                try:
                    data=get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json")
                    facts=data.get("facts",{}).get("us-gaap",{})
                    for q in QUARTERS:
                        for metric,tags in TAGS.items():
                            result=choose(facts,tags,q)
                            if not result: continue
                            x,y,tag=result
                            value=x["val"]-(y["val"] if y else 0)
                            if metric in ("revenue_usd","sales_marketing_usd") and value<0: continue
                            url=f"https://www.sec.gov/Archives/edgar/data/{cik}/{x['accn'].replace('-','')}/"
                            note_fact=f"us-gaap:{tag}; filed {x['filed']}; period {x['start']} to {x['end']}; accession {x['accn']}"
                            if y: note_fact+=f"; annual less YTD through {y['end']}; YTD accession {y['accn']}"
                            rows.append(dict(zip(FIELDS,[ticker,q,x["end"],metric,value,"USD","consolidated GAAP tag candidate","sec_standard_candidate",url,note_fact])))
                            count+=1
                    status="candidates_extracted" if count else "no_matching_standard_facts"; note="Unreviewed; reconcile tags and statements"
                except AccessStopped as e:
                    stop=str(e); status="access_stopped"; note=stop
                except (HTTPError,ValueError,KeyError) as e:
                    status="fetch_failed"; note=str(e)
        audit.append({"ticker":ticker,"cik":cik or "","status":status,"candidate_facts":count,"note":note})
    write(out/"sec_observations.csv",FIELDS,rows)
    write(out/"sec_collection_log.csv",list(audit[0]),audit)
    print(f"SEC candidates: {len(rows)}; companies with candidates: {sum(a['candidate_facts']>0 for a in audit)}; stop: {stop or 'none'}")
    if stop: print("SEC collection incomplete; see collection log. Audit status is not a financial-data finding.")
if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--out",required=True,type=Path)
    collect(ap.parse_args().out)
