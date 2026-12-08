"""Assess Project Cipher CBOM assets without enforcing a deployment gate."""
import argparse
import json
import re
from collections import Counter
from pathlib import Path

def assess(bom, policy):
    if bom.get("bomFormat") != "CycloneDX" or bom.get("specVersion") != "1.6":
        raise ValueError("Expected CycloneDX 1.6 input")
    if not isinstance(bom.get("components"), list):
        raise ValueError("Missing components list")
    findings = []
    def walk(components):
        for asset in components:
            if asset.get("type") == "cryptographic-asset":
                name = asset["name"]
                status = policy["rules"].get(name, "needs-review")
                pqc = any(re.match(r"^" + re.escape(family) + r"(?:$|[- ])", name, re.I)
                          for family in policy["pqcFamilies"])
                rsa = re.fullmatch(r"RSA[- ](\d+)", name, re.I)
                if rsa:
                    status = "restricted" if int(rsa.group(1)) < 2048 else "conditionally-acceptable"
                tls = re.fullmatch(r"TLS[- ]?(\d+)\.(\d+)", name, re.I)
                if tls:
                    status = "restricted" if tuple(map(int, tls.groups())) < (1, 2) else "needs-review"
                findings.append({
                    "name": name, "bom-ref": asset.get("bom-ref"),
                    "status": status, "pqc-migration-candidate": pqc,
                    "fips-validation": "not-assessed",
                    "source-locations": [p["value"] for p in asset.get("properties", [])
                                         if p.get("name") == "cipher:source-location"]
                })
            walk(asset.get("components", []))
    walk(bom["components"])
    return {"policy-version": policy["version"], "mode": "report-only",
            "asset-count": len(findings), "status-counts": dict(Counter(f["status"] for f in findings)),
            "pqc-candidates": sum(f["pqc-migration-candidate"] for f in findings),
            "coverage": "Partial static inventory; absence of findings is not proof of compliance",
            "findings": findings}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--policy", type=Path, default=Path(__file__).resolve().parents[1] / "policies/crypto-policy.json")
    args = parser.parse_args()
    result = assess(json.loads(args.input.read_text(encoding="utf-8")),
                    json.loads(args.policy.read_text(encoding="utf-8")))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in result.items() if k != "findings"}, indent=2))

if __name__ == "__main__":
    main()
