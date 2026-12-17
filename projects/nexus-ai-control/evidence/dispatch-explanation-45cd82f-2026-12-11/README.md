# Procurement dispatch explanation and negative UI journeys — 11 December 2026

Assessed application **45cd82fb84bc89be106fe7d50cce985b7876d763**, schema 12, console 0.16.2. Actual hosted checkout **812c6ff60e3e7584d7796f248d19e014204822a2** shares tree **522ec1b8d0f68bbe84badcc67c1f86ac82b70fdb**. [All eleven CI jobs passed](https://github.com/shah-hussain-bangash/nexus-ai-control/actions/runs/48766001321). [Full report/image/dependency receipt](ci-completion.json) · [Local regressions](local-validation.json) · [Recorded negative outcomes](negative-outcome-facts.json) · [Workflow assertion map](procurement-workflow-ci-map.json).

## Fix and evidence

The worker already prevented dispatch when a previously authorized reviewer was revoked. Two pre-fix browser probes failed because the action-evidence dialog showed Blocked without its recorded authorization reason. Four rejected/expired cases passed. This was a UI explanation gap, not unauthorized execution. The dialog now explains that dispatch stopped before the business call, directs the operator to review current authorization and shows the stored reason code. The backend runtime is byte-identical to 76255f2, with unchanged schema, dependency pins, dispatch cutoff, receiver contract and existing receipt/tool/reviewer safeguards.

Twelve added browser cases cover rejection, expired approval and revoked reviewer access, at 390/1440px in both light/dark themes. They inspect actual synthetic action/approval/audit rows, zero mock calls, no started/verified event, correct visible status, disabled expired decisions, keyboard opening of the evidence dialog and no horizontal overflow. The revoked reviewer scenario retains the earlier approved record while the worker blocks its claim. Each worker replacement uses a different owned PID before dispatch, not an abrupt-crash experiment. Expiry is set in the fixture's own Approval.expires; revocation sets its own User.active after approval. Neither is real IdP revocation or an elapsed-deadline acceptance run.

Final committed-source local run: **15 passes, no skips/failures/errors**, covering the twelve negative cases plus the three existing normal/after-commit-timeout/before-commit-failure journeys. Forty sanitized screenshots follow a fresh production UI build using reused dependencies. [Three inspected final views](ui-review-notes.json) show narrow dispatch explanation, disabled expired review and a reconciled synthetic operation. Minimum measured new-explanation text contrast is **6.653:1** across the four width/theme combinations. These automated/selected visual checks do not establish actual screen-reader/device/RTL acceptance.

## Exact-source CI and image assessment

Seven downloaded artifact ZIP hashes were independently recomputed. All eleven source-log identities match the recorded checkout/tree; six raw JUnit reports retain exact skips. Suites overlap:

| Report | Passed | Skipped | Failure/error |
| --- | ---: | ---: | --- |
| postgresql-tests/postgresql-ci-results.xml | 2733 | 17 | 0/0 |
| postgresql-tests/postgresql-recovery-ci-results.xml | 24 | 0 | 0/0 |
| backend-tests-3.12/test-results.xml | 2752 | 22 | 0/0 |
| backend-tests-3.14/test-results.xml | 2752 | 22 | 0/0 |
| windows-local-tests/windows-local-results.xml | 22 | 1 | 0/0 |
| browser-tests/browser-results.xml | 48 | 0 | 0/0 |

All twelve added browser cases and prior supplier/dispatch/strict-receipt cases pass. Node 22/24, OPA, Compose and both image jobs passed; the duplicate push run was cancelled while this full PR run was retained. No skipped check is treated as acceptance.

- **default:** build identifier `sha256:419ce0dbbe4c806ad63d1bf53615510512d24792b73af23693ce670cc23c2b9e`; findings `{"High": 58, "Low": 12, "Medium": 68, "Negligible": 55}`; scan timestamp `2026-12-11T10:44:02.714795037Z`.
- **experimental:** build identifier `sha256:4af2156bc9ad2d89d488f810823929d04435114f6a61b03b1d8e5c4ff05de783`; findings `{"Low": 6, "Medium": 188}`; scan timestamp `2026-12-11T10:43:35.227446297Z`.

Build/config/manifest/repository identities remain distinct in ci-completion.json. Both images were rebuilt/scanned for this changed source. Scanner/database versions, dates/checksum and exact scan/SBOM hashes are retained. The Critical-only gate is not risk acceptance; no external registry deployment is claimed. [New raw scan comparison](scan-delta.json) has no added/removed/changed match records versus 76255f2; it does not transfer older scans or prove whole-image equivalence.

[Explicit current vendor-row binding](vendor-row-binding.json) maps all 58 current High match identities/version/fix records to the immutable complete 17-advisory matrix. Its original retrieval timestamps/hashes and 76255f2 source remain explicit; no new vendor HTTP query or configured APT candidate check occurred here. Source-version limitations, no-dsa/postponed policy and unverified module/reachability applicability remain. No supported drop-in fix is established by a fix for another release/source package.

[Fresh native-byte correlations](immutable-artifact-rebinding.json) match all 66 selected native files to prior wheel bytes, 50 linked to earlier expected-publisher verification and 16 index-only. Eight current catalog payloads match four prior signed Ubuntu archives. Original cryptographic verification dates/commit hashes/trust limits remain; there is no new online signature/revocation check or whole-image/OS/CPython/compiler/header/source-to-binary proof. Selected native/RECORD measurements and 39 encrypted synthetic recovery checks are fresh in the experimental image.

[Six local identity lookups](local-image-availability.json) query each new build/config/manifest ID using an empty task configuration. None resolved. Local exact-image filesystem/module/alternatives/applicability checks remain skipped; no substitute pull/build/container/service change or file-absence inference. Zero findings suppressed, waived, accepted or closed. **Both image paths HOLD.**

## Local setup and recovery

[Fresh local setup](fresh-local-setup.json) uses a new task-owned local source clone, new Python environment and fresh public-registry dependency installation at this exact source. It is not a new GitHub network clone. The documented setup took 88.832 s; its in-process governance smoke took 1.492 s, including assertions. It served production index/SVG, denied anonymous/self-approval, independently approved and verified one synthetic action, and observed one built-in MockBusiness calls-ledger row and matching audit. It did not directly inspect an independent receiver purchase table or start an OS worker. All fourteen production asset hashes match the capture build. Installed distributions/Python/Node/pin hashes are retained; its generated credentials, synthetic data, environment, source clone and package caches were removed.

[Local backup/recovery](local-backup-recovery.json) passes 52 existing cases with one Windows symlink privilege skip. Four modules cover disposable SQLite backup/encryption/recovered API/isolated copies and negative controls, using existing Python dependencies. One existing TestClient deprecation warning is recorded. Suites overlap; this is not one restore per test or customer/PostgreSQL cutover/key custody/RPO/RTO proof. No privilege/settings change was attempted. The hosted PostgreSQL fixture restore/expected SQL-conflict rollback and Windows shutdown reports retain their distinct scopes.

Earlier 76255f2 bounded workload measurements remain historical and were not rerun. Earlier b676f65 actual local-model traces are separate from canned fixtures, not new model runs or graded quality scores. Qualified independent English–Arabic review remains pending per user instruction. Independent reference/answer and citation-quality judgments remain unreviewed.

## Remaining release gates and scope

The cancellation assertion map covers durable /v1/agent-runs controls, including preserving uncertain effects. It does not establish a console-purchase cancel button or one UI journey exercising every failure group. Separate synthetic reference/TLS tests inspect stored receiver effects; built-in mock browser/setup checks keep their narrower scope. No universal exactly-once execution is claimed.

Independent security/applicability/native review and supported remediation, qualified bilingual/accessibility review, and authorized customer sandbox/real IdP/managed-secret/cloud/representative operations/production acceptance remain pending. Next required release decision: independent security disposition/remediation of the current image findings. Both PRs remain drafts; older overlapping PRs remain open/unmerged pending candidate review. No primary schema/environment/credentials/databases/settings/services changed; no merge, deployment or paid resource. Testing remains archived with a NEXUS-only proposed update in the application PR. Cloud/MLOps and System Design drafts stay local. Synthetic acceptance is not production acceptance.
