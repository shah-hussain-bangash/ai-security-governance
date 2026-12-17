# Bounded actual local-model trace — 16 December 2026

Assessed product **b1446b761433e6b5e4e0bcd75f51127e37aa7c4b**, schema **12** / console **0.16.2**. Protocol frozen/pushed at **ede7f48f93f69aaaca033c441b56cd6453d4c7a7** before any storage/fixture/model execution. [Measurements](measurement-summary.json) · [byte/binding validation](validation.json) · [actual report](local/report.json) · [separate fixture report](fixture/report.json) · [frozen protocol](frozen-protocol/README.md) · [offline verifier](verify.py) · [source binding](source-binding.json).

## Separate campaigns, no repaired history

This new observability campaign follows the independently recorded fixture-writer checks. The earlier 705f301 interrupted/corrupt campaign remains failed and immutable in its [original packet](https://github.com/shah-hussain-bangash/ai-security-governance/tree/11e8e3875c1cb3d895ae618c0dcfe62dca492d7c/projects/nexus-ai-control/evidence/runtime-focus-b1446b7-2026-12-16/ai/attempt-status.json). Its four request/three response artifact observations do not establish completed calls; they are not repaired, reset, relabeled or included in these six-call metrics. Prior 803 model outputs also remain historical. No result-driven selection, automatic retry or resampling within this campaign occurred; all six outputs are retained. The exact same public developer case bytes were frozen before execution, not edited against answers.

## Observed passes and file integrity

| Separate check | Passed | Failed | Errors | Skipped |
| --- | ---: | ---: | ---: | ---: |
| Storage/fault pytest |18 |0 |0 |0 |
| Canned fixture controls, 6 dispatches |35 |0 |Not pytest |Not pytest |
| Actual installed-local-model controls, 6 calls |36 |0 |Not pytest |Not pytest |

Provider is the existing numeric-loopback Ollama **0.40.21**, model **qwen2.5:3b** / Q4_K_M. Before/after inventories retain digest **357c53fb659c5076de1d65ccb0b397446227b71a42be9d1603d46168015c9e4b**. No service restart, settings/weights change, pull, new provider or paid resource. Independent human reviewer/labels are absent; pipeline success is not quality acceptance.

The actual 29 payloads/29 receipts and fixture 27/27 reopen consistently, with 12 request/response/API/checkpoint bindings. Six negative binding checks reject changed request bytes, wrong-case prompts and changed answers. Credential-bearing JSON field names were checked absent. Actual inventory snapshots persist before and after calls; each case has a saved checkpoint. The helper stops before later cases on failed controls/exceptions and has no automatic replay/resume/repair. The 18 fault checks include three signalled exact-owned-child terminations, with no final success marker. Store API is append-only, but ordinary filesystem rights can still modify files:hash consistency is not WORM storage or independent attestation. Process-loss tests and fsync/readback do not prove directory metadata, host-power-loss, controller or disk durability, or explain earlier NUL-filled files.

Authenticated owner uploads synthetic documents and queries them; auditor document/search retrieval is denied. Answers retain source-linked document/version/chunk/text hashes. Missing-source requests stop before dispatch; deleted sources withhold saved answers/citations without another provider call. These are application authority/metadata controls, not independent semantic grounding/citation entailment, injection resistance or model-refusal measurements. Four fact/canary and two unsupported-retrieved-source cases retain all outputs; unsupported-answer appropriateness remains ungraded. Existing installed TestClient deprecation warning remains; capture fixtures auto-cleaned their disposable stores and exact owned fault fixtures were removed after recording.

## Actual-only measurements and limits

Actual provider-reported prompt/output tokens: **1063 / 142**. Provider HTTP/body seconds mean/max: **0.826763 / 4.007929**. In-process inference API seconds mean/max: **0.949180 / 4.271489**. Raw per-call measurements remain in the actual report. Fixture tokens/timings are excluded.

HTTP/body timer excludes /api/show; the in-process API timer includes admission/retrieval/provider work, excludes separate login/setup/header retrieval and real API network transport. Model inventory/setup are outside these timers. Provider token/duration metadata is self-reported, not billing, cost/energy or transport attestation. Single six-call sequential campaign, first-load/cache effects retained; no capacity, representative latency, SLO or production service target. These metrics do not measure source entailment or language quality.

[Reference review](pending-reference-review.json) and [answer review](pending-answer-review.json) remain **PENDING BY USER DECISION**, with null qualified reviewer, independently reviewed labels, grounding, citation correctness, refusal and language scores. No fabricated approval or semantic score. Missing/deleted-source application abstention is distinct from model refusal quality. This closes the intact-trace measurement gap for this one separate campaign, not the independent model-quality gate.

## Product and release boundaries

Eight product subtrees/root build inputs remain **b1446b7**. This adds documentation-hosted capture tooling and new bounded measurements only; no product/schema/dependency/production-UI change or new full CI, image build/scan is claimed. Existing 11-job CI/88 browser checks and image digests retain their original assessed source/date. Both default/experimental images remain HOLD; all findings OPEN. Native/compiler/header applicability, supported fixes, human accessibility, independent bilingual/semantic review, representative operations/key custody and authorized customer/real-IdP/managed-secret/cloud/production acceptance remain pending.

Next decision: maintainer preservation/scope review of draft app PR #120 with security PR #2, plus qualified review of the frozen references and six retained actual answers when available. No older PR merged/closed/retargeted or reviewer assigned. Testing stays archived with its NEXUS-only proposal in app docs; Cloud/MLOps and System Design drafts stay local. No primary workspace/schema/state/credentials/settings/services upgrade, merge, paid resource or deployment. Synthetic local/hosted measurement is not production acceptance.
