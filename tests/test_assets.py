import pathlib, unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]

class FabricAssetTests(unittest.TestCase):
    def test_medallion_and_reconciliation_logic(self):
        text = (ROOT/"notebooks/ingest_retail.py").read_text()
        for expected in ("retail_bronze", "retail_sales", "retail_quarantine", "DeltaTable", "source_rows"):
            self.assertIn(expected, text)
        self.assertIn('metrics["source_rows"] == metrics["valid_rows"] + metrics["quarantine_rows"]', text)

    def test_incremental_merge_has_business_key(self):
        text = (ROOT/"notebooks/ingest_retail.py").read_text()
        for key in ("InvoiceNo", "StockCode", "CustomerID", "InvoiceDate"):
            self.assertIn(key, text)
        self.assertIn("whenNotMatchedInsertAll", text)

    def test_semantic_measures_have_safe_division(self):
        text = (ROOT/"semantic_model/measures.dax").read_text()
        self.assertIn("Average Order Value", text)
        self.assertIn("DIVIDE(", text)

    def test_deployment_assets_have_no_credentials(self):
        text = "\n".join(path.read_text() for path in ROOT.glob("deployment/*") if path.is_file())
        self.assertIn("${FABRIC_WORKSPACE_ID}", text)
        self.assertNotIn("client_secret", text.lower())

if __name__ == "__main__": unittest.main()
