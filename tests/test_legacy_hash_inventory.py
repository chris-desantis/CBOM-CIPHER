import json
import unittest
from pathlib import Path
from scripts.generate_cbom import convert
from scripts.assess_cbom import assess

def hit(rule, line, snippet=""):
    return {"check_id": "rules." + rule, "path": "samples/crypto_demo.py",
            "start": {"line": line, "col": 5}, "extra": {"lines": snippet}}

class LegacyHashInventoryTests(unittest.TestCase):
    def test_distinct_assets_without_source_snippets(self):
        bom = convert({"results": [hit("cipher-python-md5", 10),
                                   hit("cipher-python-sha1", 11),
                                   hit("cipher-python-md5", 12)]})
        assets = {a["name"]: a for a in bom["components"]}
        self.assertEqual(set(assets), {"MD5", "SHA-1"})
        self.assertNotEqual(assets["MD5"]["bom-ref"], assets["SHA-1"]["bom-ref"])
        self.assertEqual(len(bom["dependencies"][0]["dependsOn"]), 2)
        self.assertEqual(sum(p["name"] == "cipher:source-location"
                             for p in assets["MD5"]["properties"]), 2)
        policy = json.loads((Path(__file__).resolve().parents[1] /
                             "policies/crypto-policy.json").read_text())
        result = assess(bom, policy)
        self.assertEqual(result["status-counts"], {"restricted": 2})
        self.assertEqual(result["pqc-candidates"], 0)

    def test_historical_combined_rule_still_supported(self):
        bom = convert({"results": [hit("cipher-python-legacy-hash", 10)]})
        self.assertEqual(bom["components"][0]["name"], "Legacy hash (MD5 or SHA-1)")

    def test_rule_identity_does_not_depend_on_ambiguous_snippet(self):
        bom = convert({"results": [hit("cipher-python-md5", 10, "hashlib.md5(x); hashlib.sha1(x)"),
                                   hit("cipher-python-sha1", 10, "hashlib.md5(x); hashlib.sha1(x)")]})
        self.assertEqual({a["name"] for a in bom["components"]}, {"MD5", "SHA-1"})
