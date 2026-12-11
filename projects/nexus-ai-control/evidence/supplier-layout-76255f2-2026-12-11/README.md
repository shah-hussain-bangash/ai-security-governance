# Readable narrow supplier references — 11 December 2026

Assessed application **76255f28b16475fdd494cb01539d8ca243ada7ce**, schema 12, console 0.16.2. Actual CI checkout **6b50f3ac59e5eb6b5bcd83fbb36d052a35f1e754**, shared tree **f84be822fdb5d2cffc1d420ce86705b894124a50**. [All eleven hosted jobs passed](https://github.com/shah-hussain-bangash/nexus-ai-control/actions/runs/48755729891). [Complete source/image/report identity receipt](ci-completion.json) · [Local reproducer and source hashes](local-validation.json).

## Fix and direct evidence

The synthetic supplier select shared half the narrow dialog row with purchase amount, clipping the complete selected reference. Only this procurement dialog grid now stacks at the existing <=650px breakpoint. Wider layout and other form grids retain their layout. The backend runtime, schema, business contract, dependency pins and prior dispatch/receipt fixes are unchanged from b9570b0.

Two corrected pre-fix geometry cases failed against the unchanged rebuilt baseline at 390px, in light/dark themes. Option text measured 112.867px, with 89px available after padding and a conservative two-em native-arrow allowance. The fixed control has 250px available. [All actual width/theme measurements](supplier-value-geometry.json) retain each tested value, not just a CSS-class assertion.

Eight new cases cover 320/390/650/1440px in light/dark appearance, keyboard selection of both complete synthetic options, and no dialog/page horizontal overflow. One additional 390px journey submits the purchase, rejects requester self-approval, independently approves in a separate session, restarts a different owned worker PID and verifies one synthetic purchase at the original amount. Native select arrow rendering remains platform-dependent; geometry checks are corroborated by selected screenshots, not universal device acceptance.

Local focused production-built run: twelve passes/zero skips. Clean committed-source capture run: twenty passes/zero skips and 39 sanitized screenshots, with reused dependencies. Four selected images were visually inspected: [notes and exact image hashes](ui-review-notes.json). The prior selected-value clipping is corrected in the tested cases and inspected captures. Actual screen-reader/device/RTL and complete accessibility acceptance remain pending. Preparatory locator/refresh probe failures were corrected before the two geometry failures were counted; details remain in local-validation.json.

## Exact-source hosted verification

All eleven job source-log identities were checked, seven artifact ZIP hashes independently recomputed and six raw JUnits retained with exact skips. All nine added browser cases pass; backend suites and PostgreSQL retain the two prior tool-registration and fifteen strict-receipt cases. Suites overlap:

| Report | Passed | Skipped | Failure/error |
| --- | ---: | ---: | --- |
| postgresql-tests/postgresql-ci-results.xml | 2733 | 17 | 0/0 |
| postgresql-tests/postgresql-recovery-ci-results.xml | 24 | 0 | 0/0 |
| backend-tests-3.14/test-results.xml | 2752 | 22 | 0/0 |
| browser-tests/browser-results.xml | 36 | 0 | 0/0 |
| backend-tests-3.12/test-results.xml | 2752 | 22 | 0/0 |
| windows-local-tests/windows-local-results.xml | 22 | 1 | 0/0 |

Node 22/24 checks/builds, OPA, Compose and both image gates passed. The duplicate push run was cancelled; the full PR-triggered run above was retained.

## Fresh image evidence and unchanged release holds

- **default:** recorded build identifier `sha256:952f6feba90fb05ba52d7286f8a9f31c66e8859cde7d8d7bb01d091c122319db`; findings `{"High": 58, "Low": 12, "Medium": 68, "Negligible": 55}`. Scan timestamp `2026-12-11T09:38:49.651239881Z`. Full config/manifest/repository identities and scan/SBOM hashes are retained separately.
- **experimental:** recorded build identifier `sha256:24d20d16b8e209371492284f73a1735c3152dc85bad84a395733aef58eb53295`; findings `{"Low": 6, "Medium": 188}`. Scan timestamp `2026-12-11T09:39:20.740715641Z`. Full config/manifest/repository identities and scan/SBOM hashes are retained separately.

Both images were rebuilt/scanned for this changed source. Syft/Grype versions, database version/date and all source identities are recorded; a passing Critical-only gate is not risk acceptance or an external registry deployment. [Scan comparison](scan-delta.json) compares fresh raw records against the previous b9570b0 packet without relabelling its results. No finding is suppressed, closed, waived or accepted.

[Fresh identity/path/size/SHA256 correlations](immutable-artifact-rebinding.json) bind selected native measurements to immutable prior wheel bytes and signed-archive payloads. Prior cryptographic verification dates and trust limits remain, with no new online signature/revocation verification. This is not complete native/compiler/header/source-to-binary provenance or whole-image authentication. [Read-only local image checks](local-image-availability.json) record whether these exact CI image identifiers are locally available; skipped filesystem/module/alternatives checks are not inferred from earlier images. No supported drop-in upgrade or configured APT candidate is verified.

## Fresh local setup

[Fresh local Windows setup receipt](fresh-local-setup.json) records a new local clone at the exact source, a new Python environment, public-registry dependency installation, production UI build and schema-12 initialization. The source was cloned locally, not downloaded anew from GitHub. The documented npm setup stage took 72.919 seconds in this run; the API governance smoke took 1.914 seconds, including assertions. Python/Node and all installed distribution versions are retained. Fourteen production asset hashes match the existing-dependency capture build exactly.

The fresh-environment smoke serves the built index/SVG, denies anonymous access and self-approval, independently approves a synthetic request, dispatches through in-process run_once, and observes verified state, one stored mock calls-ledger row and correlated audit events. It does not assert an independent receiver purchase table or run a separate OS worker; those have separate browser/reference scopes. Generated credentials/output stay private. The task-owned checkout, environment, caches, local data and new credentials were removed after successful checks; only sanitized evidence remains. No existing settings/account/data/service changed.

## Operational and AI boundaries

[Two bounded local workload points](bounded-workload-summary.json) use fresh disposable in-process TestClient/SQLite mock purchases below approval threshold, with admission then deliberate queue hold/drain. Setup/auth/fault probes are outside timing; host was not isolated. Zero timed/sampling errors and cleanup passed. Worker fault probes preserve original effect counts through reconciliation and do not replay expired claims. These are not representative network/reviewer latency, causal scaling, safe capacity or sustained-load acceptance.

[Local backup/recovery module results](local-backup-recovery.json) separately retain disposable Windows SQLite backup/encryption/recovered-API/isolated-copy checks and their negative cases. They overlap the hosted suite; they are not one independent restore per test or PostgreSQL/customer cutover/RPO/RTO acceptance. Existing dependencies were used, with no operator settings/data/keys loaded or changed.

The exact-source PostgreSQL report separately exercises a small fixture restore/expected SQL-conflict rollback plus safety controls. Browser controlled worker replacement and native Windows graceful shutdown are distinct from abrupt-crash/failover/customer cutover or measured RPO/RTO. Historical actual-model English-Arabic traces and reference/answer worksheets retain their b676f65 source scope, were not rerun and have no qualified quality score. Independent review remains pending per user instruction.

**Both image paths HOLD.** Independent security/applicability/native review and supported remediation, qualified bilingual/accessibility review, and authorized customer sandbox/real IdP/managed-secret/cloud/representative operations/production acceptance remain pending. No main merge, primary schema/environment/credential/data/service change, deployment or paid resource. Testing remains archived with a labeled NEXUS-only application draft; Cloud/MLOps and System Design drafts stay local. Synthetic acceptance is not production acceptance.
