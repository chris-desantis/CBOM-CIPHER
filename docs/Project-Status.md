# Project Cipher — Current Status

[Plan and roadmap](Plan-and-Roadmap.md)

**As of December 7, 2026 (Mountain Time)**

## Latest verified update — December 8, 2026 (MT)

[Run #13](https://github.com/chris-desantis/CBOM-CIPHER/actions/runs/48225866011) passed all stages: six rules, 13 findings, six assets, two restricted, four needs-review, two PQC candidates, eight tests passed. Policy is report-only; enforcement, FIPS evidence, AWS inventory and dashboard remain future work. MD5 and SHA-1 now have independent asset IDs. Next: metadata enrichment and context-aware assessment. See [findings](Findings-and-Notes.md) and [user guide](User-Guide.md). The earlier status below is retained as historical evidence.

## Executive summary
The automated discovery-to-CBOM pipeline has successfully completed its first integrated run. GitHub Actions confirms CycloneDX 1.6 schema validation and upload of both artifacts.

| Metric | Verified result |
|---|---:|
| Workflow run | 4 |
| Discovery rules | 5 |
| Configuration errors | 0 |
| Files scanned | 2 |
| Findings | 13 |
| Cryptographic asset groups | 5 |
| CBOM schema validation | Passed |
| Overall workflow | Success |

## Milestone tracker
- [x] Repository and synthetic test application
- [x] Python cryptographic discovery rules
- [x] Automated GitHub Actions workflow
- [x] Fix Semgrep startup dependency failure
- [x] Successful discovery scan and JSON report
- [x] CBOM converter implementation
- [x] Integrated CBOM generation and schema validation
- [ ] Independently reconcile individual findings and CBOM contents
- [ ] Add regression tests and improve algorithm specificity
- [ ] FIPS 140-3 assessment
- [ ] Post-quantum risk assessment
- [ ] Dashboard and team demonstration

## Evidence and implementation
- [Run #4 — successful](https://github.com/chris-desantis/CBOM-CIPHER/actions/runs/47970151640)
- [CBOM artifact](https://github.com/chris-desantis/CBOM-CIPHER/actions/runs/47970151640/artifacts/16127591651)
- [Discovery artifact](https://github.com/chris-desantis/CBOM-CIPHER/actions/runs/47970151640/artifacts/16127122803)
- [Discovery rules](../rules/crypto-discovery.yml)
- [Converter](../scripts/generate_cbom.py)
- [Pipeline](../.github/workflows/crypto-scan.yml)

Artifacts are retained for seven days; rerun the workflow to regenerate them.

| Commit | Change |
|---|---|
| 5127aa7 | Initial discovery rules |
| 67debdc | Automated scanner |
| 67ea743 | Compatible setuptools pin |
| 15bc9fd | CBOM generator |
| 460f5e4 | CBOM pipeline and schema validation |

## Risks and limitations
- Schema validation is verified from job logs; individual JSON asset contents have not yet been independently reconciled.
- The scanner is partial static Python discovery, not exhaustive runtime or dependency analysis.
- FIPS status is not assessed. Module validation and approved operating mode need independent evidence.
- Semgrep and GitHub Actions dependency deprecation warnings remain technical debt.
- Repository was last observed public; verify or change visibility before adding sensitive data.

## Next move
Validate finding-to-asset traceability and add regression fixtures before implementing the FIPS evidence assessment. Then extend the inventory for post-quantum migration planning.

## Update cadence
Update this page after meaningful milestones, recording the workflow run, commit, test evidence, open risks and next action.
