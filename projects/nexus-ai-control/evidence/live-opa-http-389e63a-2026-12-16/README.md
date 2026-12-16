# Real OPA HTTP decisions and explicit current-source skip audit

Assessed product **389e63ae15800f92ec19ced5c36a725ebc5514cb**, schema **12** / console **0.16.2**. [Original core CI/image/AI/UI evidence](../dispatch-envelope-389e63a-2026-12-16/README.md) stays unchanged. This supplement changes no runtime, dependency, policy, workflow or image; it claims no new full-suite CI, build or scan.

The [skip register](skip-register.json) parses the six retained XML reports from exact-source hosted run **49787108199**. They contain **62 skipped occurrences across 26 distinct qualified test names**. **16** of those names pass in another report with a different fixture/platform; this is alternative scoped evidence, not proof that fixtures/platforms are equivalent. **10** names have no pass in those selected hosted reports: **3 real OPA HTTP, 6 disposable Keycloak and 1 real OCR**. Original hosted XML/skip reasons stay untouched. The separate OPA job tests Rego rules in a container; rule tests alone do not execute the application's HTTP integration.

Protocol frozen/published at **8374e455576eca0a82d29f4eca51ccece1a014bc** before binary execution. [Protocol/source/binary bindings](protocol/protocol.json) · [Raw XML](results.xml) · [Run and selected teardown assertions](run.json) · [Selected persisted rows](selected-synthetic-rows.json) · [Runtime](environment.json) · [Download receipt](download.json) · [Cleanup](cleanup.json).

The original source test function is imported unchanged and runs three actual loopback OPA HTTP cases. Only its fixture is adapted to explicit owned hidden Windows processes, telemetry disabled, loopback health readiness, exact policies and added stored-row/audit/zero-effect assertions.

| Synthetic USD amount | Real OPA result | Saved action | Approval | Worker claims / receiver effects |
| --- | --- | --- | --- | --- |
| 5000.00 | allow | queued | none | 0 / 0 |
| 12500.00 | require_approval | awaiting_approval | pending, fingerprint matches | 0 / 0 |
| 30000.00 | deny | denied | none | 0 / 0 |

**3 passed, 0 failures/errors/skips**, one existing TestClient/httpx deprecation warning. Selected final intent/fingerprint/policy version/approval/audit agree with the declared decisions; no execution.started event or tool effect is present. This is policy/admission integration, not another complete worker/receiver purchase or independent approval run. Three direct owned OPA processes reported healthy and exited. The 98,898,268-byte disposable binary and 12 fixture files were removed from exact verified task paths; no global installation or existing service change.

OPA **1.0.1**, official Windows amd64 asset SHA-256 **100c670c28844018c8f5ed90e9fed4866f39eb03c79be59426dfd54ad79c9fc3**, matches its same-publisher checksum. It matches the **version** of the existing CI rule-test image, not that Linux image's artifact/build identity. This is a legacy compatibility fixture, **not a supported-version recommendation, independent signature/native provenance, security approval or adopted engine upgrade**. Retained release metadata reports publication in January 2025. No engine vulnerability scan was performed by this supplement. Both image holds remain unchanged.

Original hosted skips remain **62**, not retroactively changed to passes. The new three local OPA cases are separate evidence. **Six Keycloak and one OCR case remain unexecuted in these reviewed current-source scopes**; no qualified organization IdP/MFA acceptance is inferred. OCR expansion is outside the prioritized procurement workflow. Earlier historical provider tests are not relabeled as current-source proof.

The [official OPA REST specification](https://www.openpolicyagent.org/docs/rest-api) distinguishes API evaluation from direct rule testing. [OPA security guidance](https://www.openpolicyagent.org/docs/security) covers interface binding, TLS, authentication and authorization. This disposable fixture binds loopback and does not claim TLS/mTLS, hostile-local-process isolation, protected policy-management APIs, intended-environment authorization or production topology acceptance. Application request input/HTTP behavior remains the assessed source's behavior; no security hardening is implied by the fixture flags.

`python -B verify.py --application-checkout <matching-checkout>` checks hashes, retained sibling core XMLs, original frozen test/source and selected JSON/XML consistency offline. It executes no API, OPA binary, SQL, model, network or scan. The manifest is unsigned; checksum/fixture/report consistency is not independently trusted provenance or acceptance. `skip_register_collector.py` preserves the original one-off collection source for review; the standalone verifier is the supported offline entry point.

All **14 release gates stay unaccepted**, both image adoptions **HOLD**, all findings **OPEN**, independent English–Arabic review **PENDING BY USER DECISION**. No reviewer assignment/contact, primary upgrade, merge, paid resource or deployment. Testing stays archived; unrelated drafts stay local. Synthetic local/hosted checks are not production acceptance.
