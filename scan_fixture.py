"""Inventory crypto API calls in the synthetic Python fixture as CycloneDX 1.6."""
import argparse
import ast
import json
from pathlib import Path

RULES = {
    "hashlib.md5": "MD5",
    "hashlib.sha1": "SHA-1",
    "hashlib.sha256": "SHA-256",
    "AESGCM": "AES-GCM",
    "padding.PSS": "RSA-PSS",
    "ec.ECDSA": "ECDSA",
}


def scan(source):
    findings = {}
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Call):
            algorithm = RULES.get(ast.unparse(node.func))
            if algorithm:
                findings.setdefault(algorithm, set()).add(node.lineno)
    return findings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    args = parser.parse_args()
    components = []
    for name, lines in sorted(scan(args.source.read_text(encoding="utf-8")).items()):
        components.append({
            "type": "cryptographic-asset",
            "bom-ref": f"crypto:{name}",
            "name": name,
            "cryptoProperties": {"assetType": "algorithm"},
            "properties": [
                {"name": "cbom-cipher:source", "value": f"{args.source.as_posix()}:{line}"}
                for line in sorted(lines)
            ],
        })
    print(json.dumps({
        "bomFormat": "CycloneDX",
        "specVersion": "1.6",
        "version": 1,
        "components": components,
    }, indent=2))


if __name__ == "__main__":
    main()
