# Durable procurement cancellation and readable uncertainty guidance — 11 December 2026

Assessed application **76494590b6fcb68de83003d1f895b21a9e9e1c8a**, schema 12, console 0.16.2. Hosted checkout **8e5a175f6eb5dbf8524b8341207f6836edda9ad6**, shared tree **48827df713590ec6e738fc9545c48f24f37e7300**. [All eleven CI jobs passed](https://github.com/shah-hussain-bangash/nexus-ai-control/actions/runs/48773652230). [Complete CI/image/dependency receipt](ci-completion.json) · [Local reproducer/reports/source hashes](local-validation.json) · [Stored cancellation outcomes](cancellation-facts.json) · [Workflow assertion map](procurement-workflow-ci-map.json).

## Fix and regression

The light-theme paragraph rule overrode the foreground of the dark durable-run uncertainty notice. It measured **1.975:1** text contrast, below the 4.5:1 check. A scoped rule now pins readable foreground/background/border for durable permission/recovery notices, measuring **12.286:1** in both tested themes and widths. Backend runtime, schema, dependency pins, cancellation/dispatch boundaries and existing receiver/receipt/approval guards are unchanged from 45cd82f.

The first six functional cases passed without a contrast assertion. Four uncertain cases then measured the warning: two light failures and two dark passes; eight other cases were deselected, not skipped. The two contrast failures stopped before reconciliation. Final committed-source testing passes all twelve cases, including complete stored-effect/audit checks after reconciliation. Both original probes and raw sanitized reports are retained. These stages overlap and must not be summed into independent scenarios.

## What cancellation proves

Three-step fixtures are admitted through authenticated API calls: checkpoint, governed purchase, output. Separate reviewer sessions approve the business action where required. The production-built UI performs cancellation and authoritative reconciliation. Existing flow/action worker functions run in process; the background OS worker is stopped, and fixture-only next_poll changes make checkpoints eligible. This is not full UI run creation, the default supplier/workflow-review sequence, OS restart/crash, a real identity provider or console-purchase cancellation acceptance.

| Scenario | Observed final run/action | Stored MockBusiness calls/results |
| --- | --- | --- |
| Cancel queued run | Cancelled run; no action or approval admitted | 0 / 0 |
| Cancel pending business approval | Cancelled run/action/approval; no dispatch started | 0 / 0 |
| Cancel after committed response loss | Remains unknown with cancellation requested; unsafe retry rejects; reconciliation verifies the original action, then run becomes cancelled | 1 / 1, unchanged through polling and reconciliation |

Every result is tied to the original synthetic operation and USD 12,500 payload. The cancellation event is correlated with run ID; the uncertain action has one started, unknown and reconciled audit event and one attempt. No second business call occurs. These are actual MockBusiness calls/results rows, not a customer purchase table or independent external receiver. Separate reference/TLS tests retain their own stored-effect scope; no universal exactly-once guarantee.

Twelve cases cover 390/1440px and light/dark themes, keyboard confirmation opening, current-version controls, absent unsafe-retry UI, rejected unsafe-retry API, no horizontal overflow and no page errors. [Twenty-eight final screenshots](ui-review-notes.json) have three selected visual reviews. The initial narrow capture was taken during the sidebar closing transition; the probe now waits for it to leave the viewport and scrolls the run header into view. No product navigation behavior changed. A transient reconciliation notice covers part of one final viewport; the external reference is asserted in the DOM, not claimed fully visible in that screenshot. Actual screen-reader/device/RTL and complete accessibility acceptance remain pending.

## Fresh exact-source CI and image evidence

All eleven job source-log identities were checked and seven ZIP hashes independently recomputed. Six raw JUnits retain exact skips; suites overlap:

| Report | Passed | Skipped | Failure/error |
| --- | ---: | ---: | --- |
| postgresql-tests/postgresql-ci-results.xml | 2733 | 17 | 0/0 |
| postgresql-tests/postgresql-recovery-ci-results.xml | 24 | 0 | 0/0 |
| backend-tests-3.14/test-results.xml | 2752 | 22 | 0/0 |
| backend-tests-3.12/test-results.xml | 2752 | 22 | 0/0 |
| windows-local-tests/windows-local-results.xml | 22 | 1 | 0/0 |
| browser-tests/browser-results.xml | 60 | 0 | 0/0 |

All twelve added durable cases pass with prior supplier, dispatch, negative-action and strict-receipt coverage. Node22/24, OPA, Compose and both image jobs pass. Duplicate push run cancelled; full PR run retained.

- **default:** build identifier `sha256:5e4e4bc4e91c4177851c245685ebd0ea61b1d5bb4c21904b5516573a3d8398ed`; findings `{"High": 58, "Low": 12, "Medium": 68, "Negligible": 55}`; scan timestamp `2026-12-11T11:31:50.934296796Z`.
- **experimental:** build identifier `sha256:1483e86ba880e2af2b7d20776b40d566abb426ecdb0d56320997f8db21dd650f`; findings `{"Low": 6, "Medium": 188}`; scan timestamp `2026-12-11T11:32:04.827025487Z`.

Images are freshly rebuilt/scanned for this source. Build/config/manifest/repository IDs stay distinct, with scan/SBOM hashes and Syft/Grype/database versions/date/checksum. Critical-only success is not risk acceptance; no external registry deployment. [Raw scan comparison](scan-delta.json) retains both source-specific assessments; it does not transfer older scans or prove whole-image equivalence. [Vendor-row binding](vendor-row-binding.json) links current High identities/version/fix records to the dated 17-advisory matrix, retaining its 76255f2 source, original retrieval times/hashes and mapping limits. No new vendor/APT query or supported drop-in upgrade verified.

[Fresh byte bindings](immutable-artifact-rebinding.json) correlate 66 selected native files to earlier wheel bytes: 50 linked to prior expected-publisher verification, 16 index-only. Eight current catalog payloads match four prior signed archives. Original cryptographic verification times and trust limits remain; no new online signature/revocation or whole-image/OS/CPython/compiler/header/source-to-binary proof. Experimental runtime retains fresh selected RECORD/native checks and 39 encrypted synthetic recovery checks. [Six local build/config/manifest lookups](local-image-availability.json) resolved none; exact-image filesystem/module/alternatives checks stay skipped, without substitute image pulls/builds/containers or file-absence inference.

**Both images HOLD.** No finding suppression, waiver, accepted disposition or closure. Independent security/applicability/native review and supported remediation remain required.

## Historical and external scopes

Fresh local setup and 52/1 local backup/recovery at 45cd82f, workload measurements at 76255f2 and actual-model traces at b676f65 retain their original source/date; they were not rerun here. The current CI PostgreSQL fixture restore/expected SQL-conflict rollback and Windows shutdown keep their own scope, not customer cutover, abrupt crash or measured RPO/RTO. No new actual-model runs or quality score. Independent English–Arabic reference/answer review stays pending as requested.

Qualified accessibility/device review, customer sandbox/real IdP/managed-secret/cloud/representative operations/production acceptance remain pending. Next required release decision is independent security disposition/remediation of the current findings. Both PRs stay drafts; older overlapping PRs remain open/unmerged pending candidate review. No main merge, primary schema/environment/credentials/data/settings/services upgrade, paid resource or deployment. Task-owned fixture state was removed after testing; reports/screenshots retained. Testing stays archived with its proposed NEXUS-only update in the application PR; Cloud/MLOps and System Design drafts remain local. Synthetic acceptance is not production acceptance.
