# Project Cipher — CBOM Dashboard

[Repository home](../README.md) | [Latest Actions runs](../../actions) | [Technical findings](../docs/Findings-and-Notes.md)

## Last documented successful baseline

December 8, 2026 — [workflow run #13](https://github.com/chris-desantis/CBOM-CIPHER/actions/runs/48225866011).

These are historical results recorded in the project status, not a live scan. New results will be available in the Actions summary; the repository snapshot will update when automatic publishing succeeds.

| Metric | Baseline |
|---|---:|
| Discovery findings | 13 |
| Cryptographic asset groups | 6 |
| Restricted assets | 2 |
| Needs review | 4 |
| PQC migration candidates | 2 |
| Regression tests passed | 8 |

## Policy distribution

| Status | Distribution |
|---|---|
| Restricted | 🟥🟥 2 |
| Needs review | 🟨🟨🟨🟨 4 |

## Latest scan evidence

[Open latest published dashboard](latest.md) (created by the workflow after its first successful publication).

## Assessment boundaries

- Policy is report-only, not an enforcement gate.
- FIPS 140-3 validation is not assessed.
- PQC candidates are migration indicators, not confirmed vulnerabilities.
- Static discovery is partial; a failed scan is not a clean scan.

[Dashboard generator](../scripts/render_dashboard.py) | [Scan workflow](../.github/workflows/crypto-scan.yml)
