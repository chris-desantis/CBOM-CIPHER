# Project Cipher — Findings and Technical Notes

[Documentation home](Home.md) | [Status](Project-Status.md)

## Baseline and validation — December 8, 2026 (MT)

[Run #10](https://github.com/chris-desantis/CBOM-CIPHER/actions/runs/48128696588) and [run #13](https://github.com/chris-desantis/CBOM-CIPHER/actions/runs/48225866011) provide the baseline and updated evidence.

| Metric | #10 | #13 |
|---|---:|---:|
| Rules | 5 | 6 |
| Findings | 13 | 13 |
| Asset groups | 5 | 6 |
| Restricted | 1 | 2 |
| Needs review | 4 | 4 |
| PQC candidates | 2 | 2 |

Run #13 passed all eight tests, schema validation and artifact uploads. Counts verified from job logs; not every artifact independently reconciled.

| ID | Finding | Disposition |
|---|---|---|
| CIPHER-001 | Combined MD5/SHA-1 inventory | Resolved by independent rules and asset IDs; both remain restricted |
| CIPHER-002 | Four assets need review | Open: enrich key lengths, modes, curves and context |
| CIPHER-003 | Two PQC candidates | Open: prioritize RSA/ECC by usage and exposure |
| CIPHER-004 | Partial static Python coverage | Open |
| CIPHER-005 | FIPS module validation | Not assessed |
| CIPHER-006 | Deprecated CI dependencies | Open: Node 20 actions and pkg_resources warnings |
| CIPHER-007 | Seven-day artifact retention | Open: establish evidence retention plan |

## Investigation 001 — Legacy cryptography
The synthetic fixture deliberately calls hashlib.md5 and hashlib.sha1 with usedforsecurity=False. Detection is expected, not proof of an exploitable vulnerability. Retain both for regression testing.

## Investigation 002 — Inventory granularity
Separate rules identify MD5 and SHA-1 even without source snippets. The generator retains historical combined-rule support. Three new regression tests passed. No scan errors required correction. Policy remains report-only.

## Next steps
Enrich algorithm metadata and distinguish test/non-security usage from production usage. Assess FIPS module evidence separately; schema validity is not compliance. Review enforcement plans before enabling a gate.
