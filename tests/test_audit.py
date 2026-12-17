import json,tempfile,unittest
from pathlib import Path
from src.audit_report import risk,validate,generate
class AuditTests(unittest.TestCase):
    def setUp(self):self.eng=json.loads(Path("fixtures/engagement.json").read_text())
    def test_risk_bands(self):
        for l,i,band in [(1,5,"Low"),(2,3,"Medium"),(3,4,"High"),(4,5,"Critical")]:
            self.assertEqual(risk(l,i)[1],band)
        with self.assertRaises(ValueError):risk(0,5)
    def test_scope_and_order(self):
        rows=validate(self.eng)
        self.assertEqual(rows[0]["id"],"AUD-01");self.assertEqual(rows[0]["due_date"],"2026-12-24")
        self.eng["findings"][0]["asset"]="unapproved"
        with self.assertRaises(ValueError):validate(self.eng)
    def test_evidence(self):
        self.eng["findings"][0]["evidence_ids"]=["EV-X"]
        with self.assertRaises(ValueError):validate(self.eng)
    def test_exports(self):
        with tempfile.TemporaryDirectory() as d:
            out=Path(d);rows=generate(self.eng,out)
            self.assertEqual(len(rows),5)
            self.assertTrue((out/"security-audit-report.md").exists())
            self.assertTrue((out/"remediation-tracker.csv").exists())
