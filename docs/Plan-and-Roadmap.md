# Project Cipher — Plan and Roadmap

[Current project status](Project-Status.md) · [Pipeline](../.github/workflows/crypto-scan.yml)

## Mission
Build a repeatable proof of concept that discovers cryptographic assets in software, generates a CycloneDX Cryptographic Bill of Materials (CBOM), and provides evidence for cryptographic governance, FIPS review, and post-quantum migration planning.

## Scope and architecture
Start with a synthetic Python application and local Semgrep rules. Extend coverage only after validating the baseline.

```mermaid
flowchart TD
 A[Source code] --> B[Semgrep discovery]
 B --> C[Findings JSON]
 C --> D[CBOM converter]
 D --> E[CycloneDX 1.6 validation]
 E --> F[CBOM artifact]
 F --> G[FIPS evidence assessment]
 F --> H[Post-quantum assessment]
 G --> I[Dashboard]
 H --> I
```

## Roadmap
| Phase | Deliverable | Exit criteria |
|---|---|---|
| 1. Foundation | Repository and synthetic test application | Repeatable test inputs |
| 2. Discovery | Python rules for legacy hashes, SHA-2, AES, RSA and ECC | Expected positive and negative fixtures tested |
| 3. Automation | GitHub Actions and JSON artifacts | Successful push and manual runs; errors surfaced |
| 4. CBOM | CycloneDX 1.6 conversion and schema validation | Valid artifact; source evidence and counts reconciled |
| 5. FIPS 140-3 | Evidence-based assessment | Record module/version, certificate, approved mode and operating environment; unknown evidence stays unknown |
| 6. Post-quantum | Crypto-agility and migration inventory | Identify vulnerable public-key algorithms and prioritize by usage, data lifetime and exposure |
| 7. Dashboard | Inventory, findings, trends and drill-down | Demonstrate traceability from source to CBOM and assessment |
| 8. Team demonstration | Repeatable walkthrough and handoff | Run pipeline, inspect evidence, discuss coverage and next steps |

## Design principles
- Discovery is not compliance certification. Approved algorithms alone do not establish FIPS module validation.
- Distinguish findings (occurrences) from deduplicated asset groups.
- Do not infer key size, mode, curve, runtime use or module validation when evidence is missing.
- Use synthetic test data only while repository visibility is public; verify privacy before introducing internal material.
- Keep raw discovery evidence and schema-validated output traceable to commits.

## Next engineering work
1. Reconcile first generated CBOM with individual Semgrep findings.
2. Add regression fixtures and precise algorithm metadata.
3. Implement evidence-based FIPS assessment with explicit unknown states.
4. Add post-quantum classifications, then build dashboard.

## Success criteria for the proof of concept
A teammate can trigger a scan, download the JSON findings and valid CBOM, trace detected assets to source, and understand which risk and compliance conclusions require further evidence. No production approval or complete coverage is claimed.
