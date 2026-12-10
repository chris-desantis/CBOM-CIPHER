# CBOM-CIPHER

## Dashboard

[Open the CBOM security dashboard](dashboard/README.md) | [Latest scan snapshot](dashboard/latest.md)

## Project documentation

- [Documentation home](docs/Home.md)
- [Plan and Roadmap](docs/Plan-and-Roadmap.md)
- [Project Status](docs/Project-Status.md)
- [Findings and Technical Notes](docs/Findings-and-Notes.md)
- [User Guide — Running a CBOM Scan](docs/User-Guide.md)

The latest verified implementation is documented in Project Status; the original planning text below is retained.

A learning-oriented proof of concept for cryptographic asset discovery, Cryptographic Bill of Materials (CBOM) generation, and risk assessment.

Five-week prototype, **Dec 7, 2026 through Jan 14, 2026**, to show the cyber/CCM team a cryptography inventory. This is not a new application. The work scans the synthetic fixture in this repo, stores the CBOM in GitHub, fails a pull request when weak crypto shows up, then adds a sandbox AWS inventory and a results page for the demo.

Christmas and New Year’s are hold weeks. Work that has to be real before **Dec 18** is one scanned CBOM on `main` and a failing pull-request check. AWS and the results page are January. Demo date is **Wednesday, Jan 14**.

## Scope

Use synthetic, non-sensitive examples only. Never commit credentials, private keys, employer code, controlled information, or operational configurations. This prototype is not a compliance certification or production security tool.

The scan target in this repository is `samples/crypto_demo.py`. The first scan is on branch `first-cbom-scan` (pull request #1): a fixture scanner, a CycloneDX 1.6 CBOM at `reports/crypto-demo.cdx.json`, and notes in `reports/first-scan.md`.

## Timeline

| Week | Dates | Focus days | Outcome |
| --- | --- | --- | --- |
| Scan | Dec 7–11 | 5 | Baseline CBOM on `main` |
| Rules | Dec 14–18 | 3–4 | Action fails the check on weak crypto |
| Hold | Dec 21–25 | 0–1 | No new scope. SEWOL if it lands. |
| Hold | Dec 28–Jan 1 | 0–1 | No demo, no AWS cutover. |
| Integrate | Jan 4–8 | 4 | OIDC job adds sandbox KMS and ACM inventory |
| Demo | Jan 11–14 | 4 | Results page and live walkthrough |

Focus days are days on this prototype.

## What to create in GitHub

| Order | Object | Purpose | When |
| --- | --- | --- | --- |
| 1 | Private repo | System of record for the scanner command, CBOM, rules, and workflows | Done |
| 2 | Four milestones | Scan, Rules, Integrate, Demo. Issues stay inside the current milestone. | Dec 7 |
| 3 | Pull request with the baseline CBOM | First evidence the scanner ran. Output is `reports/crypto-demo.cdx.json`. | Dec 7–11 |
| 4 | `.github/workflows/cbom.yml` | Runs on `pull_request`. Uploads the CBOM as an artifact. | Dec 14–18 |
| 5 | Branch protection on `main` | Requires the CBOM check. Turn this on only after the check exists. | Dec 18 |
| 6 | OIDC job | Reads sandbox KMS and ACM. Trust policy limited to this repo. Publish summaries only. | Jan 4–8 |
| 7 | Pages site or committed summary | The screen left up during the demo | Jan 11–14 |

## 1. Scan (Dec 7–11)

`main` holds one CBOM from the synthetic fixture.

- Add four milestones: Scan, Rules, Integrate, Demo.
- Merge pull request #1 after review, so `scan_fixture.py`, `samples/crypto_demo.py`, and `reports/crypto-demo.cdx.json` are on `main`.
- Reproduce the scan from `reports/first-scan.md` on a second machine.

**Done when:** the commands in `reports/first-scan.md` regenerate the same CBOM.

## 2. Rules (Dec 14–18)

A pull request check reads the CBOM and fails when a versioned rule matches.

- Freeze the first rule pack: MD5 and SHA-1, RSA under 2048 bits, TLS below 1.2.
- Leave post-quantum policy as a follow-up issue.
- Store the rules as YAML in the repo.
- Add a GitHub Action on `pull_request` that runs the scanner and the rules.
- Add a fixture change that turns the check red.
- Protect `main` so the CBOM check is required. Turn protection on only after the check exists.

**Done when:** the demo can show one red pull request and one green pull request.

If a SEWOL deliverable lands this week, keep the week to review and the red check. The check is still due Dec 18.

## 3. Hold (Dec 21–Jan 1)

No new scope. No demo. No AWS cutover.

## 4. GitHub and AWS (Jan 4–8)

The same Action run reports source crypto and a sandbox inventory of KMS keys and ACM certificates.

- Get a sandbox AWS account with permission to read KMS and ACM.
- Name one additional repository that is in bounds. Keep the scope off the rest of the org.
- Add a GitHub OIDC trust policy limited to this repository.
- Publish the source CBOM and the cloud inventory as workflow artifacts named with the commit SHA. Commit summaries only. Keep keys, account configs, and operational detail out of git.
- If OIDC is blocked, file the blocker. Keep long-lived AWS keys out of the repo.

**Done when:** one Actions run shows application crypto and cloud crypto side by side.

If the sandbox account is not ready on Jan 4, demo the pull-request check and the source CBOM. Leave cloud inventory out of the script.

## 5. Demo (Jan 11–14)

A 20-minute walkthrough for the cyber/CCM team, driven from GitHub.

- Publish a results page from GitHub Pages, or commit a summary the workflow updates.
- Write a 20-minute script: what a CBOM is, what the check caught, what the AWS job added.
- State the boundary in the script: one synthetic fixture, not an org-wide rollout or a production gate.
- Rehearse the live failing pull request and the results page.
- Fix only defects that would break that script.
- Label anything unfinished as a follow-up issue.

**Done when:** the demo is delivered on Jan 14.

## Constraints

| Constraint | What to do |
| --- | --- |
| Scanner will not install on the corporate image | File the blocker in the repo the same day. The prototype pauses on tooling until that install works. |
| GitHub Advanced Security is not licensed | Skip SARIF upload. A failing Action check and a downloadable CBOM are enough for the demo. |
| A SEWOL deliverable lands in the week of Dec 14 | Keep the week to review and the red check. The check is still due Dec 18. |
| Sandbox AWS account is not ready on Jan 4 | Demo the pull-request check and the source CBOM. Leave cloud inventory out of the script. |
| Scope starts to include the whole org | Stay on this fixture, then one extra repository. Org rollout is a follow-up issue. |
