import json
import unittest
from pathlib import Path
from scripts.assess_cbom import assess

POLICY = json.loads((Path(__file__).resolve().parents[1] / "policies/crypto-policy.json").read_text())

def bom(*names):
    return {"bomFormat": "CycloneDX", "specVersion": "1.6",
            "components": [{"type": "cryptographic-asset", "name": n} for n in names]}

class AssessmentTests(unittest.TestCase):
    def test_classifications(self):
        result = assess(bom("MD5", "SHA-1", "SHA-256", "AES-256-GCM", "RSA-1024",
                            "RSA-2048", "TLS 1.0", "AES", "unknown", "ECC"), POLICY)
        self.assertEqual(result["status-counts"], {"restricted": 4, "conditionally-acceptable": 3, "needs-review": 3})
        self.assertEqual(result["pqc-candidates"], 3)
        self.assertTrue(all(f["fips-validation"] == "not-assessed" for f in result["findings"]))
    def test_family_only(self):
        result = assess(bom("RSA", "SHA-2", "Legacy hash (MD5 or SHA-1)"), POLICY)
        self.assertEqual(result["status-counts"], {"needs-review": 2, "restricted": 1})
    def test_empty_inventory(self):
        self.assertEqual(assess(bom(), POLICY)["asset-count"], 0)
    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            assess({}, POLICY)
    def test_evidence(self):
        data = bom("MD5")
        data["components"][0]["properties"] = [{"name": "cipher:source-location", "value": "fixture.py:1:1"}]
        self.assertEqual(assess(data, POLICY)["findings"][0]["source-locations"], ["fixture.py:1:1"])

if __name__ == "__main__":
    unittest.main()
