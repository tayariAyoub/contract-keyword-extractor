import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from contract_extractor.config import SAMPLE_RECORDS
from contract_extractor.reports import export_csv, export_excel, export_html, export_pdf
from contract_extractor.service import BusinessService
from contract_extractor.storage import JsonRepository

class ProjectTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.service = BusinessService(JsonRepository(self.root / "records.json"))

    def tearDown(self): self.temp.cleanup()

    def test_sample_workflow_and_reports(self):
        records = self.service.replace_all(SAMPLE_RECORDS)
        self.assertEqual(len(records), len(SAMPLE_RECORDS))
        self.assertTrue(self.service.summary())
        export_csv(records, self.root / "report.csv")
        export_excel(records, self.service.summary(), self.root / "report.xlsx")
        export_html(records, self.service.summary(), self.root / "report.html")
        export_pdf(records, self.root / "report.pdf")
        for name in ("report.csv","report.xlsx","report.html","report.pdf"):
            self.assertGreater((self.root / name).stat().st_size, 20)

    def test_missing_field_is_rejected(self):
        with self.assertRaises(ValueError): self.service.prepare({})

    def test_special_feature(self):
        from contract_extractor.features import extract_business_terms
        result = extract_business_terms("Payment EUR 200 on 2026-07-01. Supplier shall deliver.")
        self.assertEqual(result["dates"], ["2026-07-01"])
        self.assertTrue(result["obligations"])

if __name__ == "__main__": unittest.main()
