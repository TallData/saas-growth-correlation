import csv,sys,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import build_panel as p
import collect_sec as s
from seed import P,read
def fact(start,end,val,filed="2026-11-15",accn="0001-26-000001"):
    return dict(start=start,end=end,val=val,filed=filed,accn=accn,form="10-Q")
def series(*rows):
    return {"Revenues":{"units":{"USD":list(rows)}}}
class TestPanel(unittest.TestCase):
    def test_quarter_alignment(self):
        self.assertEqual(p.assign_quarter("2026-10-31"),"2026Q3")
        self.assertEqual(p.assign_quarter("2026-01-31"),"2025Q4")
        self.assertIsNone(p.assign_quarter("2027-01-31"))
    def test_grid_and_missing(self):
        with tempfile.TemporaryDirectory() as tmp:
            rows=p.build(Path(tmp))
            self.assertEqual(len(rows),400)
            self.assertEqual(len({r["ticker"] for r in rows}),50)
            self.assertEqual(sum(r["ticker"]=="ASAN" and r["financials_complete_same_end"]=="yes" for r in rows),8)
            self.assertTrue(all(r["reported_new_logo_cac_payback_months"]=="" for r in rows))
            self.assertEqual(sum(r["ticker"]=="S" and r["reported_arr_usd"]!="" and r["financials_complete_same_end"]=="yes" for r in rows),8)
            self.assertEqual(sum(r["reported_arr_usd"]!="" for r in rows),11)
            self.assertEqual(sum(r["phase1_chart_payback_months"]!="" for r in rows),24)
            self.assertEqual(read(Path(tmp)/"results/availability_by_metric.csv"),read(P/"results/availability_by_metric.csv"))
    def test_no_lookahead_or_ytd(self):
        v=s.choose(series(fact("2026-07-01","2026-09-30",10),fact("2026-01-01","2026-09-30",30),fact("2026-07-01","2026-09-30",99,"2027-02-01")),["Revenues"],"2026Q3")
        self.assertEqual(v[0]["val"],10); self.assertIsNone(v[1])
    def test_q4_from_same_year(self):
        annual=fact("2025-01-01","2025-12-31",100,"2026-02-12")
        nine=fact("2025-01-01","2025-09-30",72,"2025-11-12")
        other=fact("2025-01-02","2025-09-30",900,"2025-11-12")
        v=s.choose(series(annual,nine,other),["Revenues"],"2025Q4")
        self.assertEqual(v[0]["val"]-v[1]["val"],28)
    def test_explicit_access_stop(self):
        with tempfile.TemporaryDirectory() as tmp,patch.object(s,"get",side_effect=s.AccessStopped("HTTP 403")) as m:
            s.collect(Path(tmp))
            self.assertEqual(m.call_count,1)
            self.assertEqual(len(read(Path(tmp)/"sec_collection_log.csv")),50)
            self.assertEqual(len(read(Path(tmp)/"sec_observations.csv")),0)
    def test_unique_seed_with_source(self):
        records=read(P/"data/seed_observations.csv")
        self.assertEqual(len(records),len({(x["ticker"],x["quarter"],x["metric"]) for x in records}))
        self.assertTrue(all(x["source_url"].startswith("https://") and x["scope"] for x in records))
if __name__=="__main__": unittest.main()
