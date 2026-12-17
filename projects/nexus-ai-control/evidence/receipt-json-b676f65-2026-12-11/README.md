# Procurement receipt JSON hardening — 11 December 2026

Application **b676f65654c2c2e881230622f9043b797e005767**, actual CI checkout **a8da6a055f326c37ed4b08dc1afd38f82c9c6ac9**, shared tree **0a660dc4e77a9dc2e84ca050074146264d369ca6**, schema 12. [All 11 hosted jobs](https://github.com/shah-hussain-bangash/nexus-ai-control/actions/runs/48721936306) passed. [Full source/image/report receipt](ci-completion.json) · [Local reproducer and validation](local-validation.json).

## Fix and observed recovery

The Business v1 adapter previously accepted duplicate JSON keys, UTF-16/32, overflowing numbers and excessive nesting in otherwise matching receipts. The new runtime reuses the existing strict decoder for purchase acknowledgements and authoritative operation lookups: UTF-8, unique keys, finite numbers and at most 64 nested containers. Invalid receipts preserve uncertainty; no automatic POST retry was added.

Thirteen added pre-fix checks failed as expected against the old runtime; the pre-fix test harness was uncommitted and is not a clean baseline release assessment. All 62 targeted post-fix checks passed, zero failures/errors/skips, with canonical runtime/test hashes bound to this commit. Sanitized before/final JUnit reports remove the local hostname and retain raw-private/published hashes. Two additional valid UTF-8/Arabic and quoted-bracket checks are encoding/contract tests, not bilingual model-quality evaluation.

The durable synthetic receiver test commits one purchase, then supplies ambiguous duplicate scope keys in its response. NEXUS stores outcome_unknown. Three worker polls do not repeat the purchase; an ambiguous GET is rejected; a later unambiguous GET verifies the stored effect. Assertions cover one operation/one purchase, one dispatch attempt, methods POST/GET/GET, one unknown audit event and one reconciled event, with no immediate verified event. This is MockTransport into a disposable persistent receiver, not customer TLS or universal exactly-once execution. Existing separate loopback TLS/restart/deduplication scenarios remain in the suites.

## Fresh hosted reports

Seven artifact ZIP hashes were independently recomputed; all 11 source-log identities match the recorded checkout/tree. Six raw JUnit reports retain exact skips; backend 3.12, 3.14 and the main PostgreSQL suite each contain all 15 new regression cases. Counts overlap and must not be summed as unique coverage.

| Report | Passed | Skipped | Failures/errors |
| --- | ---: | ---: | --- |
| backend-tests-3.14/test-results.xml | 2750 | 22 | 0/0 |
| postgresql-tests/postgresql-ci-results.xml | 2731 | 17 | 0/0 |
| postgresql-tests/postgresql-recovery-ci-results.xml | 24 | 0 | 0/0 |
| browser-tests/browser-results.xml | 27 | 0 | 0/0 |
| windows-local-tests/windows-local-results.xml | 22 | 1 | 0/0 |
| backend-tests-3.12/test-results.xml | 2750 | 22 | 0/0 |

Node 22/24 production builds and checks, OPA, Compose and Windows/browser jobs passed in their recorded scopes. No skipped external identity/OCR/live-integration check is called accepted.

## Fresh image assessment

- **default:** `sha256:aabaf923431eac1d3f4fd7417be0d4ef4d25ab899730aafb94a204adb2abac82`, findings `{"High": 57, "Low": 12, "Medium": 68, "Negligible": 55}`. Fresh scan/SBOM hashes, inventory identities and scanner/database versions/date are recorded separately in ci-completion.json.
- **experimental:** `sha256:b19ba298aea256e395436a5a63499b505331468d5a2c4bebcb18c3b5af4ddfd4`, findings `{"Low": 6, "Medium": 180}`. Fresh scan/SBOM hashes, inventory identities and scanner/database versions/date are recorded separately in ci-completion.json.

Both scans are fresh outputs for this source; the recorded Grype database build date remains its own dated feed scope. Findings are not suppressed or accepted. Default and experimental identifiers are distinct from config/manifest/repository fields retained in the raw receipts. Passing fail-on-Critical does not clear the 57 default High findings or approve experimental adoption.

The experimental runtime reports 66 selected native files with installed RECORD comparisons and 39 disposable encrypted recovery steps. These are fresh bounded measurements, not new independent publisher verification, OS/CPython provenance, exact compiler/header inputs, deployed restore/cutover, measured RPO/RTO or production acceptance. Prior signature and vendor reviews retain their original source/image/date; no old absence/provenance assertion is carried forward.

Fresh production-built UI captures for this source are linked from the application release map, with 11 selected capture checks/24 sanitized images. Actual screen-reader/device/RTL and qualified bilingual review remain pending. Historical actual-model measurements keep their old revision and were not rerun. Fresh bounded local workload receipts are appended separately with their own measurement limits.

**Adoption HOLD.** Independent security/applicability/native review, supported remediation, qualified bilingual/accessibility and external customer/IdP/managed-secret/cloud acceptance remain pending. No primary workspace/schema/credential/settings/service changes, merge, deployment or paid resource. Testing remains archived; its NEXUS-only proposed update stays in the application draft. Cloud/MLOps and System Design drafts remain local.

## Current bounded local workload

[Measurement scope and raw receipts](bounded-workload-summary.json). Two single-run points passed with zero timed action/sampling errors and disposable cleanup. These are below-approval-threshold synthetic mock purchases, not full approval/HTTP-adapter throughput.

| Actions / workers | Elapsed s | End-to-end p95 ms | Submission p95 ms | Observed actions/s |
| --- | ---: | ---: | ---: | ---: |
| 32 / 4 | 1.248 | 750.95 | 161.679 | 25.65 |
| 64 / 8 | 2.846 | 1634.244 | 1054.518 | 22.486 |

The 64-action point has higher tail latency and lower observed actions/s than the 32-action point, but action count and worker count both changed and there is only one run each. This does not establish causality or a scaling curve. The 64-action/eight-worker point is the script bound, not a measured capacity limit. The receipts retain per-worker claims, sampling scope and separate fault-effect counts; no universal exactly-once or customer acceptance.
