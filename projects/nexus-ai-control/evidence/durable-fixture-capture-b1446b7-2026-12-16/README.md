# Durable fixture-only AI capture — 16 December 2026

Assessed product **b1446b761433e6b5e4e0bcd75f51127e37aa7c4b**, schema **12** / console **0.16.2**. New protocol frozen/pushed at **034faf6e04408c1e905075f612dbbd08bdd75f09** before execution. [Frozen helper/store/tests](frozen-protocol/README.md) · [validation](validation.json) · [fault report](fault-results.xml) · [fixture report](fixture/report.json) · [source binding](source-binding.json) · [offline verifier](verify.py).

The earlier 705f301 protocol/corrupt capture stays immutable in the [prior packet](https://github.com/shah-hussain-bangash/ai-security-governance/tree/11e8e3875c1cb3d895ae618c0dcfe62dca492d7c/projects/nexus-ai-control/evidence/runtime-focus-b1446b7-2026-12-16). This work neither recovers those bytes nor proves why they became NUL-filled. It does not convert that incomplete actual-model campaign into a pass.

## What changed

The separate capture tool now validates bounded finite JSON, writes, flushes/fsyncs and reads back staged bytes, then publishes using a same-directory no-clobber hard link. A separate immutable hash/size receipt follows each payload. A completed case gets its own checkpoint; a final enumeration must match all reopened artifacts and receipts. A crash between payload and receipt leaves explicit incomplete evidence. Read-only inspection never retries, resumes, repairs, dispatches or infers that a saved request reached a provider. This is local process-loss consistency; no directory-fsync, power-loss/controller/disk durability or adversarial root-replacement guarantee is made. Unsupported filesystem primitives fail visibly.

CLI accepts **fixture mode only**. A real invocation with --mode local exits 2 before creating its output directory. Six unchanged developer-authored English–Arabic cases use canned MockTransport. No actual model/service-inventory calls, settings/weights changes, retry or resampling occurred.

## Observed results

| Separate check | Passed | Failed | Errors | Skipped |
| --- | ---: | ---: | ---: | ---: |
| Storage/fault pytest cases |18 |0 |0 |0 |
| Canned fixture pipeline controls |35 |0 |0 |Not a pytest suite |

Six canned dispatches completed with authorized retrieval, source-linked metadata, missing-source no-dispatch and deleted-source withholding. All **27 payloads and 27 receipts** reopen consistently; six request/response/API/checkpoint bindings match. Three negative binding controls reject changed request bytes, wrong-case prompt and changed answer. Final COMPLETE means byte completeness, not model/pipeline quality acceptance. Fixture pipeline success is checked separately. The installed TestClient deprecation warning remains in capture stderr; it is not a failed control. Raw fixture usage/timers describe canned transport and are excluded from actual-model metrics.

Storage checks retain malformed/zeroed/changed/missing/oversized files, path escapes, duplicate writes and three exact-owned-child terminations: after request receipt, during response staging, and after response before receipt. Parent holds each child Popen and waits for its explicit checkpoint before terminating only that child; all are reaped. Each lost-child store is INCOMPLETE with its earlier request preserved and no final marker. Deliberate orphan/malformed states do not get repaired or mislabeled successful. These tests do not establish host power-loss or remote execution recovery.

Actual model calls **0**. Actual usage/latency, semantic grounding/citation correctness/refusal/language scores remain NOT MEASURED. Independent reference/answer review stays PENDING BY USER DECISION, with null reviewer/labels/scores. This campaign supplies intact fixture evidence only; an intact independently reviewable actual-model campaign remains a release gate.

## Unchanged release boundaries

Eight product subtrees and root/build/lock inputs remain b1446b7. No new runtime product patch, schema migration,dependency upgrade,frontend rebuild,CI,image build/scan,model or external acceptance is claimed. Existing 11-job CI/88 browser checks and default/experimental image identities retain their original source/date. Both images HOLD, all findings OPEN. Supported remediation/native applicability,human accessibility,independent bilingual review,representative operations/key custody and authorized customer/real-IdP/managed-secret/cloud/production gates remain pending.

Only NEXUS evidence/docs are published to existing draft app PR #120/security PR #2. Testing remains archived; its NEXUS proposal is in app docs. Cloud/MLOps and System Design drafts stay local. No merge,primary workspace/schema/settings/credentials/services upgrade,paid resource or deployment. Synthetic fixture acceptance is not production acceptance.
