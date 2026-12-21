import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from seed import P,read
from efficiency import rho
class TestEfficiency(unittest.TestCase):
    def test_rank_ties(self):
        self.assertAlmostEqual(rho([1,2,2,4],[4,2,2,1]),-1)
        self.assertIsNone(rho([1,1,1],[1,2,3]))
    def test_financial_and_retention_audit(self):
        p=read(P/"data/expansion_financial_pairs.csv")
        self.assertEqual(len(p),100)
        self.assertEqual(len(set(r["source_url"] for r in p)),100)
        register=read(P/"data/expansion_source_register.csv")
        self.assertEqual(len(register),208)
        self.assertEqual(len({(r["ticker"],r["quarter"]) for r in register}),208)
        self.assertTrue(all(r["financial_source_url"].startswith("https://") for r in register))
        for r in p:
            for s in ("current","prior"):
                if r["ticker"]=="APPF":
                    self.assertFalse(r[s+"_gross_profit"])
                else:
                    self.assertLessEqual(abs(float(r[s+"_revenue"])-float(r[s+"_cost_of_revenue"])-float(r[s+"_gross_profit"])),1.1)
    def test_efficiency_snapshot(self):
        c=read(P/"results/efficiency_cases.csv")
        self.assertEqual(len(c),50)
        self.assertEqual(len({r["ticker"] for r in c}),50)
        self.assertEqual(sum(r["gross_profit_efficiency"]!="" for r in c),49)
        self.assertEqual(sum(r["retention_group"]=="strict" for r in c),15)
        self.assertTrue(all(r["baseline_nrr_pct"] for r in c if r["retention_group"]!="excluded"))
        for r in c:
            self.assertAlmostEqual(float(r["revenue_efficiency"]),float(r["delta_ltm_revenue_usd"])/float(r["current_ltm_sm_usd"]),places=10)
        for r in read(P/"results/efficiency_correlations.csv"):
            self.assertGreaterEqual(int(r["companies"]),15)
            self.assertGreater(float(r["ci_95_high"]),float(r["ci_95_low"]))
if __name__=="__main__":unittest.main()
