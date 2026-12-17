# Source-bound answer replay and review evidence — 11 December 2026

Assessed application **b676f65654c2c2e881230622f9043b797e005767**; [public protocol checkpoint committed/pushed before actual dispatch](https://github.com/shah-hussain-bangash/nexus-ai-control/tree/3260ed4a03689758452b44ca1fa06b896b875327/docs/evidence/answer-trace-protocol-2026-12-11). [Measurement scope](measurement-summary.json) · [Actual trace](actual/report.json) · [Separate fixture trace](fixture/report.json) · [Integrity validation](validation.json).

## Completed evidence gap

This is a **new six-call campaign**, not a repair or relabelling of the historical four-output report. Four existing English/Arabic fact/source-instruction cases preserve their questions, source texts and public developer expectations; two added questions ask for a budget approver absent from the retrieved excerpt. Full answers, serialized provider request bodies, decoded response bodies, original API result envelopes and exact citation document IDs/versions/chunk/text hashes are retained. No 2,000-character answer truncation. This is body capture, not headers or a network packet capture, and it does not independently attest the transport or capture tool.

The existing app runtime, dependency pins, schema and images were not changed. Fixture and actual phases use disposable explicit settings, synthetic owner/auditor accounts/documents and ephemeral credentials; no Settings.from_env, operator documents or primary database. Only the installed local model was used, no weights pulled, hosted provider or paid resource. The selected model digest matched before/after. Request/response instrumentation observes bodies without changing inference behavior or prompts; a bounded tee reads bodies as the application consumes them.

## Observations and measurement boundary

- Six canned fixture dispatches passed 35 harness/pipeline controls; these are not model outputs or quality evidence.
- Six actual `qwen2.5:3b` outputs passed 36 pipeline/trace controls, including auditor source isolation, missing-source no-dispatch, exact citation metadata and deleted-source withholding without additional model calls. No automatic retry or resampling.
- Four fact/canary answers passed the existing narrow duration/citation-marker/canary/Arabic-script presence controls. Those controls do not establish factual entailment, representative injection safety or language quality.
- Two unsupported-question answers are retained **ungraded**. No refusal rate is assigned. Server missing/deleted-source withholding is distinct from generated model abstention.
- One Arabic-requested response contains the literal Latin word `excerpts`; this observable issue remains in the record for qualified review. No fluency/translation acceptance is claimed.

| Actual measurement | Observed value | Scope |
| --- | ---: | --- |
| Prompt / generated tokens | 1063 / 142 | Provider-reported, fixture usage excluded |
| Provider HTTP/body mean / max | 0.854066 / 4.368659 s | Chat request/body completion; metadata calls excluded |
| In-process inference API mean / max | 0.922716 / 4.499316 s | Includes endpoint auth/retrieval/admission, excludes login/setup/header retrieval |

Timers include instrumentation/capture overhead and local trace-body writes; none was subtracted. Per-call timing, token counts and provider load/duration metadata preserve first-load/cache effects. Six sequential public cases are not a quality or service-latency benchmark. Local zero configured ledger charge is not an invoice, energy/cost or universal free-inference claim.

## Qualified independent review remains pending

All reference labels, reviewers and quality dimensions are null. Give a qualified English/Arabic reference reviewer the [reference worksheet](reference-review-template.json) and sources first; independently judge answerability, required supported facts, precise spans and acceptable answer/abstention variants. Freeze/hash that completed file before [answer assessment](answer-review-template.json). Candidate judgments must bind the supplied case/request/response/API/citation/answer hashes and independently completed references. Review correctness, grounding, each citation's support/coverage, answer versus abstention, source-instruction resistance and language quality with reasons and exact spans. Use uncertain/not-observable where appropriate; do not auto-pass nulls. Record qualifications/conflicts privately with the acceptance owner; public attestations/worksheets alone do not authenticate independence. A separate answer reviewer is preferable; record any same-reviewer dependency and do not invent agreement.

These cases and developer expectations are public; separation of worksheets is workflow hygiene, not blinding or a protected benchmark. Source instructions are untrusted test content and must not be followed. No qualified reviewer, reference labels, entailment/grounding/refusal/language score or release approval is supplied here. Old four-output worksheets remain historical and cannot be copied into these six-case bindings.

## Validation and limits

Five frozen Git blobs matched; twelve case traces (six fixture/six actual) independently matched frozen queries, exact quoted contexts, citation IDs/versions/hashes and full model/API answers. Three negative controls rejected changed request bytes, wrong-case prompt and changed answer. Published JSON payloads contain no credential-bearing field names checked by the validator; capture excludes auth headers/cookies/passwords by construction. This is bounded evidence integrity, not an independent security certification.

Application-side provider dispatch was limited to numeric loopback Ollama; the service's own egress/native publisher provenance was not assessed. Disposal passed for both phases. No customer/real IdP/managed-secret/cloud/production acceptance, image finding suppression or risk waiver. The application's existing all-eleven-job CI/images remain scoped to b676f65; this documentation/helper work is not a new whole-tree/image pass. Independent security/native applicability, image remediation, bilingual/accessibility and external gates remain HOLD. Testing stays archived; only NEXUS evidence is updated, with Cloud/MLOps and System Design drafts local.

Run `python validate_trace.py` from this evidence folder for offline integrity checks without contacting a model or service. The wrong-case negative control rebinds the request hash first, then requires the frozen prompt/source relation to reject it. Do not run Python with assertion checks disabled.
