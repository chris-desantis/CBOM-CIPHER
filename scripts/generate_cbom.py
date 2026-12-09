"""Convert Project Cipher discovery findings into CycloneDX 1.6 JSON."""
import argparse
import json
import re
import uuid
from datetime import datetime, timezone
from pathlib import Path

FAMILIES = {
    "cipher-python-md5": ("MD5", "hash"),
    "cipher-python-sha1": ("SHA-1", "hash"),
    "cipher-python-legacy-hash": ("Legacy hash (MD5 or SHA-1)", "hash"),
    "cipher-python-sha2": ("SHA-2", "hash"),
    "cipher-python-aes": ("AES", None),
    "cipher-python-rsa": ("RSA", None),
    "cipher-python-elliptic-curve": ("ECC", None),
}

def convert(report):
    if report.get("errors"):
        raise ValueError("Semgrep reported errors; refusing incomplete inventory")
    assets = {}
    findings = report["results"]
    for hit in findings:
        rule = hit["check_id"].split(".")[-1]
        if rule not in FAMILIES:
            raise ValueError(f"Unmapped discovery rule: {rule}")
        family, primitive = FAMILIES[rule]
        snippet = hit.get("extra", {}).get("lines", "")
        # Only refine when the scanner supplies an unambiguous matched call.
        if rule in ("cipher-python-legacy-hash", "cipher-python-sha2"):
            matches = set(re.findall(r"\b(md5|sha1|sha256|sha384|sha512)\s*\(", snippet, re.I))
            names = {x.lower() for x in matches}
            allowed = {"md5", "sha1"} if rule.endswith("legacy-hash") else {"sha256", "sha384", "sha512"}
            if len(names) == 1 and names <= allowed:
                family = {"md5":"MD5","sha1":"SHA-1","sha256":"SHA-256","sha384":"SHA-384","sha512":"SHA-512"}[names.pop()]
        key = family
        props = {"assetType": "algorithm"}
        if primitive:
            props["algorithmProperties"] = {"primitive": primitive}
        asset = assets.setdefault(key, {
            "type": "cryptographic-asset", "name": family,
            "bom-ref": "crypto:" + str(uuid.uuid5(uuid.NAMESPACE_URL, "project-cipher:" + key)),
            "cryptoProperties": props,
            "properties": [
                {"name":"cipher:fips-validation", "value":"not-assessed"},
                {"name":"cipher:discovery-rule", "value":rule},
            ],
        })
        location = f'{hit["path"]}:{hit["start"]["line"]}:{hit["start"]["col"]}'
        evidence = {"name":"cipher:source-location","value":location}
        if evidence not in asset["properties"]:
            asset["properties"].append(evidence)
    return {
        "$schema": "http://cyclonedx.org/schema/bom-1.6.schema.json",
        "bomFormat": "CycloneDX", "specVersion": "1.6", "version": 1,
        "serialNumber": "urn:uuid:" + str(uuid.uuid4()),
        "metadata": {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "component": {"type":"application","name":"Project Cipher","bom-ref":"cipher:application"},
            "properties": [
                {"name":"cipher:coverage","value":"Partial static discovery; algorithm variants and runtime use not verified"},
                {"name":"cipher:finding-count","value":str(len(findings))}
            ]
        },
        "components": sorted(assets.values(), key=lambda a: a["name"]),
        "dependencies": [{"ref":"cipher:application","dependsOn":sorted(a["bom-ref"] for a in assets.values())}]
    }

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    bom = convert(json.loads(args.input.read_text(encoding="utf-8")))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(bom, indent=2) + "\n", encoding="utf-8")
    print(f"Generated CBOM with {len(bom['components'])} cryptographic asset groups")

if __name__ == "__main__":
    main()
