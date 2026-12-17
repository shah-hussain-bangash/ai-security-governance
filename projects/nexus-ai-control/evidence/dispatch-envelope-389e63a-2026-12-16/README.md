# Current procurement candidate: stored-envelope integrity

Assessed product **389e63ae15800f92ec19ced5c36a725ebc5514cb**, full tree **92046d8ebc0c2a4ab247454fb777a88875e1864f**, schema **12** / console **0.16.2**. [Source bindings](source/binding.json) · [CI/images](ci-completion.json) · [Baseline/fixed rows](integrity/fixed/selected-synthetic-rows.json) · [Local scopes](local-summary.json) · [AI measurements](model/measurement-summary.json) · [Screenshots](captures/receipt.json) · [Offline verifier](verify.py).

## Confirmed defect and fix

The worker read envelope['action'] before validating stored JSON integrity. Three direct synthetic stored-state mutations—missing action,array,null—raised KeyError/TypeError,rolled back the claim and left both the corrupt oldest action and healthy approved follower queued with zero effects. [All three baseline failures](integrity/baseline/results.xml) and [read-only baseline rows](integrity/baseline/selected-synthetic-rows.json) are retained at b1446b7;protocol frozen/pushed at **7791221e50f3b6f52ebac336a61275234e1f215b** before execution. This is stored-state corruption after admission,not evidence of a public API authentication bypass or arbitrary database-byte recovery.

The worker now checks object/action shape and the immutable fingerprint before indexing fields. It blocks the invalid row with DISPATCH_AUTHORIZATION_CHANGED,keeps its corrupted envelope/original approval/hash for inspection,records execution.blocked without execution.started,and permits the next independently approved purchase to progress. [Same three fixed tests](integrity/fixed/results.xml) pass. Each has zero corrupt-row receiver effects and exactly one healthy stored purchase/call/claim with matching receipt. The permanent regression is byte-identical after newline normalization to the frozen test. Only worker.py and that regression changed in product trees;schema,dependencies,frontend,SDK,policy/contracts/infrastructure/workflows remain unchanged. Existing authority-at-dispatch and stale-completion fences stay in place.

## Fresh hosted evidence

[CI49787108199](https://github.com/shah-hussain-bangash/nexus-ai-control/actions/runs/49787108199) has **11 successful jobs**,11 agreeing source guards and7 verified artifact-ZIP digests. Actual hosted checkout **884b3dbebdeb04e1bdc944e72845c0a64cc05cc3** has the assessed full tree. Python3.12/3.14 each **2771 passed/22 skipped**,PostgreSQL **2752 passed/17 skipped** plus recovery **24/0**,browser **88/0**,Windows **22/1**,Node22/24 each **219 passes**. Final hosted failures/errors0. Three new envelope cases and three preserved dispatch-cutoff cases pass in each selected backend/PostgreSQL report. Original skip reasons remain in XML/summary;overlapping suites are not added into a unique business-workflow count. Duplicate same-source push49787098852 is cancelled/excluded,not counted as another pass.

Fresh default image receipt **sha256:7ca8abcd79c6d7b9cba810f29f420a8ffcebcec3acdc002823bccca1d684c9b7**:59 High/68 Medium/14 Low/55 Negligible/6 Unknown. Fresh experimental receipt **sha256:d12aadbcc075a41fa5ecbc6fb97b69aa80467f5eb63506bcb32b46f399c00108**:190 Medium/6 Low. **Both HOLD;all findings OPEN.** Exact config/image/manifest/repository identities,source checkout,SBOM/scan hashes,Syft1.57.2/Grype0.122.1/database6.1.10 built16Dec06:19:50Z and scan timestamps are retained per image. Each has21 governed-image checks;critical-only CI success is not adoption or risk acceptance. [Finding comparison](image-comparison.json) confirms equality of selected finding tuple multisets against b1446b7;this is not remediation,full artifact equivalence or native provenance. Old scans are not used as new-source proof. Default [runtime applicability](pilot-image-evidence/runtime-applicability.json) and experimental [native/recovery evidence](candidate-image-evidence/runtime-native-recovery.json) retain build/runtime hashes and limitations. Earlier official vendor-page reviews remain dated historical observations,no new supported installed-fix/native applicability acceptance is claimed. No suppression,waiver,VEX or invented acceptance. Artifacts are report/SBOM files,not an adopted image release or reconstructable image-layer archive.

## New source-bound local checks

| Separate protocol | Passed | Failures / errors / skips |
| --- | ---: | --- |
| Integrity regression after fix | 3 | 0 / 0 / 0 |
| components | 18 | 0 / 0 / 0 |
| native | 3 | 0 / 0 / 0 |
| inflight | 1 | 0 / 0 / 0 |
| keyboard | 14 | 0 / 0 / 0 |
| stale | 4 | 0 / 0 / 0 |
| unmatched | 4 | 0 / 0 / 0 |

Components18 are TLS2,negative TLS4,encrypted recovery3,bounded batch2,signed metadata1 and stale-claim6. Native3 are two same-state owned launcher restarts and one recorded-unknown restart. In-flight1 kills only its owned worker after a real TLS receiver commit;replacement observes natural60s lease expiry,then original-operation GET verifies one stored effect/claim. Keyboard14,stale4 and unmatched4 use production-built UI with guarded keyboard input at supported320/1440 light/dark states. These scopes overlap and are not unique accepted workflows or representative load/fairness/capacity/SLO/RPO/RTO. Existing TestClient deprecation warnings are retained in component/native/in-flight/fixed/model phases;the existing >500kB build chunk warning is retained. No dependency upgrade was used to silence them.

[Fresh production build](local/build/run.log) matches all14 unchanged frontend assets. [Fresh setup](local/fresh-setup/report.json) completes8 stages in a new exact-source local clone/new venv/isolated public-registry caches,schema12 synthetic init and authenticated governance smoke with one stored MockBusiness call. It is not a new GitHub download,OS restart or customer acceptance. All exact fixture roots and generated credential/database/clone/cache state were removed after collection;cleanup records retain scope. No primary state/settings/services/credentials/schema was selected or changed. [Runner preparation error](verification-preparation.json) is retained:an initial shell assembly failed before either model/setup runner existed,so it dispatched no model or setup calls;file-based syntax-checked runners were then used for their first campaigns.

Selected12 raw synthetic PNGs were visually inspected:four independent business-review,four unknown and four recovered views across two sizes/themes. Source/build hashes and actual800/1000px heights are in the [capture receipt](captures/receipt.json). Viewport/scroll positions are bounded;off-frame canonical fields/lower timeline are not authenticated by a screenshot. Other keyboard captures have retained hashes without a visual-inspection claim. No image editing,new pixel-contrast recomputation,human/AT/spoken-screen-reader or whole-WCAG acceptance.

Signed metadata uses an explicit disposable fixture public key. It authenticates bounded event IDs/types/actors/action/trace references/timestamps only,not request fingerprints,arguments,audit detail or receiver receipt contents. The selected receipt/rows are an unsigned join through action IDs;fixture key distribution does not close organizational trust,custody,immutability,independent timestamping,completeness,current-state,retention or off-host archive gates.

## New bounded AI campaign,independent review pending

Frozen/pushed final protocol **b27db438b09e444c1c9eb01f3400bbfd11a32ca7** precedes18 storage/fault passes,one six-dispatch canned phase/35 controls and one six-call actual local-model phase/36 controls. Same frozen English–Arabic developer case bytes **3f0edce828e05cd6fed798fb4292e89a42eb4cd2ce43d198e269caa72639521c**;all outputs retained,zero automatic retries or result-driven selection. Actual29/29 and fixture27/27 payload/receipt sets reopen consistently,12 trace/checkpoint bindings and6 negative controls verified. Existing Ollama0.40.21/qwen2.5:3b digest357c53fb659c5076de1d65ccb0b397446227b71a42be9d1603d46168015c9e4b matches before/after;no service/settings/weights change or pull.

Actual provider-reported prompt/output usage **1063/142** tokens. HTTP/body seconds mean/max **0.58382/2.715001**;in-process API **0.682391/2.936368**. Timers have distinct scopes;fixture usage/timing excluded. HTTP excludes /api/show;API includes retrieval/admission/provider but excludes login/setup/header retrieval and real API transport. Six sequential synthetic cases,self-reported usage/cache/first-load effects: not billing,representative latency/capacity/SLO or a causal performance improvement from the worker fix. Missing/deleted-source application withholding is not model refusal quality.

[Reference form](model/pending-reference-review.json) and [saved-answer form](model/pending-answer-review.json) keep reviewer,reference labels,grounding,citation/refusal/language judgments and quality acceptance null/false. Independent English–Arabic review remains **PENDING BY USER DECISION**,no reviewer appointed/contacted. Earlier failed/interrupted/model and b1446b7 campaigns remain unchanged and historical,not repaired or substituted current-source proof.

## Review and authorization boundaries

PR115→116→118 ancestry and original PR119 canonical regression remain preserved. Source/AST operator facts confirm current operate/approve roles,GET-only original-operation lookup and unchanged60s lease boundary;these are static facts,not independent security acceptance. The216-function catalogue remains design scope. Both image holds,supported native/vendor remediation,independent semantic/bilingual and human accessibility review,representative operations/key custody/off-host and authorized customer/real-IdP/managed-secret/cloud/production gates remain pending. Maintainer preservation/scope review remains next;no older PR is merged,closed,retargeted or assigned. Testing remains archived with NEXUS-only app-doc proposal;Cloud/MLOps and System Design stay local. **No merge,primary upgrade,paid resource or deployment. Synthetic local/hosted evidence is not production acceptance.**

With the existing declared application Python environment and local clones:

```powershell
python -B projects/nexus-ai-control/evidence/dispatch-envelope-389e63a-2026-12-16/verify.py --security . --application ../nexus-ai-control
```

The [offline verifier](verify.py) checks retained Git/hash/AST/XML/JSON/PNG-header/store/fixture-signature consistency. It uses the existing cryptography dependency and executes no new API/worker/receiver/SQL/model/browser/CI/build/scan or independent attestation. Unsigned checksums and fixture signatures do not supply organizational trust or production signoff.
