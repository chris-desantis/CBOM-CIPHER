# Project Cipher — User Guide: Running a CBOM Scan

[Documentation home](Home.md) | [Findings](Findings-and-Notes.md)

Version 0.1 — December 8, 2026. Proof of concept, not production certification.

## Purpose
Discover cryptographic implementations in source code, generate a CycloneDX 1.6 Cryptographic Bill of Materials (CBOM), assess prototype policy and identify post-quantum migration candidates.

## How it works
Source checkout → regression tests → Semgrep rule validation → static scan → CycloneDX CBOM generation → schema validation → report-only policy assessment → evidence upload.

## Prerequisites
GitHub account, access to this private repository, GitHub Actions enabled and permission to run workflows. No local installation is needed for the hosted workflow.

## Run a scan
1. Open the [Actions tab](https://github.com/chris-desantis/CBOM-CIPHER/actions).
2. Select **Project Cipher - Cryptographic Discovery**.
3. Select **Run workflow**, choose main, then select the green Run workflow button.
4. Open the resulting run and wait for completion.
5. Review the job summary and download artifacts.

Scans also run automatically on pushes to main and pull requests targeting main. The current workflow scans the checked-out repository, not an arbitrary external URL.

## Scan another application
With authorization, integrate the rules, scripts, policies, tests and workflow into an approved repository containing the target source. Review paths, permissions and data handling first. Use synthetic/non-sensitive examples for this prototype. Never upload employer code, credentials, controlled or classified data to unauthorized systems. External repository scanning is not yet implemented.

## Supported discovery
Python patterns for MD5, SHA-1, SHA-2, AES, RSA and ECC. Coverage is partial and does not establish runtime or dependency completeness.

## Reports
Open the completed run, scroll to Artifacts, download each ZIP and extract its JSON file.

| Artifact | Contents |
|---|---|
| cipher-crypto-findings | Raw Semgrep findings and source locations |
| cipher-cbom | CycloneDX 1.6 inventory |
| cipher-crypto-assessment | Policy classifications and PQC flags |

Artifacts expire after seven days. Retain authorized evidence separately if needed.

## Interpret results
Restricted means review against policy and usage context; needs-review means evidence is incomplete; conditionally-acceptable means prototype policy conditions are met. PQC candidacy is an overlapping flag, not a separate status. FIPS validation is not assessed. A green workflow means execution succeeded, not that the application is secure. Policy is reporting-only and does not block deployment.

## Example
[Run #13](https://github.com/chris-desantis/CBOM-CIPHER/actions/runs/48225866011): six rules, 13 findings, six asset groups, two restricted, four needs-review, two PQC candidates, eight tests passed and schema validation passed. MD5/SHA-1 are intentional non-security fixture calls.

## Review and remediation
Trace findings to source, verify usage, key length, mode, curve and module evidence where available; prioritize risks and PQC migration, document decisions, retain evidence and rescan after changes.

## Troubleshooting
- Failed workflow: inspect failed step logs.
- No findings: verify source and language coverage.
- Generator/schema error: inspect raw report and converter logs.
- Restricted asset: review context rather than assuming exploitability.
- Missing artifacts: verify upload status and retention; rerun if needed.

## Limitations
No comprehensive dependency or runtime discovery, complete key/mode extraction, automated FIPS 140-3 validation, remediation or production compliance certification. Absence of findings is not proof of security.
