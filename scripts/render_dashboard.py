"""Render a GitHub Actions Markdown dashboard from actual scan evidence."""
import json
import os
from pathlib import Path

def cell(value):
    return str(value).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("|", "&#124;").replace("\n", " ").replace("\r", " ").replace("`", "&#96;")

def render(root=Path("reports")):
    lines = ["# Project Cipher | CBOM dashboard", "",
             "Run: " + cell(os.getenv("GITHUB_RUN_NUMBER", "local")),
             "Commit: " + cell(os.getenv("GITHUB_SHA", "local")), ""]
    try:
        scan = json.loads((root / "crypto-findings.json").read_text())
        bom = json.loads((root / "cbom.json").read_text())
        assessment = json.loads((root / "crypto-assessment.json").read_text())
        if scan.get("errors") or os.getenv("CIPHER_SCAN_OUTCOME", "success") != "success":
            raise ValueError("Scan or assessment did not complete successfully")
        hits = scan["results"]
        assets = assessment["findings"]
        if len(assets) != assessment["asset-count"]:
            raise ValueError("Assessment count mismatch")
        lines += ["**Evidence available — report-only policy**", "",
                  "| Metric | Count |", "|---|---:|",
                  f"| Discovery findings | {len(hits)} |",
                  f"| Cryptographic assets | {len(assets)} |",
                  f"| PQC migration candidates | {assessment['pqc-candidates']} |"]
        for status, count in sorted(assessment["status-counts"].items()):
            lines.append(f"| {cell(status)} | {count} |")
        lines += ["", "## Algorithm inventory", "",
                  "| Algorithm | Policy status | PQC candidate | FIPS evidence | Source locations |",
                  "|---|---|---|---|---|"]
        for a in assets:
            locations = "; ".join(map(cell, a["source-locations"]))
            lines.append(f"| {cell(a['name'])} | {cell(a['status'])} | {a['pqc-migration-candidate']} | {cell(a['fips-validation'])} | {locations} |")
        lines += ["", "## Discovery findings", "", "| Rule | File | Line |", "|---|---|---:|"]
        for h in hits:
            lines.append(f"| {cell(h['check_id'])} | {cell(h['path'])} | {cell(h['start']['line'])} |")
        lines += ["", "CBOM timestamp: " + cell(bom["metadata"]["timestamp"]),
                  "", "Policy version: " + cell(assessment["policy-version"])]
    except (OSError, ValueError, KeyError, TypeError) as exc:
        lines += ["**Incomplete or failed scan — results unavailable.**", "",
                  "Review the workflow logs. No zero-findings or compliance claim is made.",
                  "", "Diagnostic: " + cell(type(exc).__name__)]
    lines += ["", "Partial static discovery only. FIPS validation is not assessed. PQC candidates are migration indicators, not proof of vulnerability.", ""]
    return "\n".join(lines)

if __name__ == "__main__":
    output = render()
    Path("reports").mkdir(exist_ok=True)
    Path("reports/dashboard.md").write_text(output, encoding="utf-8")
    if os.getenv("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write(output)
    print(output)
