# Offline six-case review intake — 11 December 2026

Independent English–Arabic review remains **pending**, as requested. No actual worksheet has been completed and no reviewer is nominated or authenticated here. This adds structure/binding checks for the existing [six-case trace packet](../answer-trace-b676f65-2026-12-11/README.md), pinned to security commit `133598f22d282058e478d4f81e0a9be163bf5816`.

[Intake tool](review_intake.py) · [Canned tests](test_review_intake.py) · [Pinned packet inputs](packet-pin.json) · [Observed pending result](pending-intake-result.json) · [Validation receipt](validation.json).

The tool has no NEXUS imports, model calls, network access, database connection or package dependencies beyond Python's standard library. It reads explicit input files and prints fixed categories/counts; it never writes labels, calculates quality scores, authenticates reviewers or approves a release. Run the original packet's `validate_trace.py` separately for full trace integrity. This tool pins four worksheet/case/answer inputs and validates review references/quotes against them; it is not another full transport or model evaluation.

## Run and interpret

From this evidence folder, use new **copies** of the original reference and answer templates; preserve the published templates unchanged:

```powershell
python review_intake.py --packet ../answer-trace-b676f65-2026-12-11 --references REFERENCE_COPY.json --answers ANSWER_COPY.json
python test_review_intake.py
```

| Exit / status | Meaning | Acceptance |
| --- | --- | --- |
| 2 / pending_labels | Structurally valid pending or partially filled worksheets | Pending |
| 0 / structurally_complete_unverified | All required structure and bindings supplied; judgments can still be unsupported or uncertain | Pending external owner verification and review acceptance |
| 1 / invalid | Invalid identity/schema/JSON, stale reference hash, false completion or mismatched quote | Pending; input rejected |

**Exit zero is not a favorable quality verdict or reviewer authentication.** Every result has quality_accepted=false, independent_review_accepted=false and null grounding/citation/refusal scores. Self-reported reviewer and owner-record references cannot turn into authenticated independence. Even all canned supported labels in tests remain unverified and cannot approve the release. Argument-parser usage errors also use the standard nonzero Python exit behavior; the table covers parsed input results.

## Reference phase

The format, exact six case IDs, query/source text and hashes must match the pinned template. Reordering rows is allowed; duplicates, missing/extra cases, other datasets and unknown fields are rejected. Keep status=pending while work is incomplete. Reviewer, qualifications_verified_by_owner and independence_attestation are null or nonempty strings. The qualification field is an **opaque reference to an owner-held verification record**, not a boolean and not verification by this tool. Keep qualifications/conflicts and private identity records with the acceptance owner. The tool does not echo supplied private metadata in results.

Each completed reference row requires:

- answerability: answerable, not_answerable or uncertain;
- required_supported_facts: an array of strings; answerable rows require at least one fact;
- supporting_source_spans: exact source quotes; answerable rows require at least one;
- acceptable_answer_or_abstention_variants: strings; non-uncertain rows require at least one;
- language_requirements and rationale: nonempty strings.

A span is `{"start":0,"end":5,"text":"EXACT"}`: zero-based Unicode code-point indices, end exclusive, with exact slice matching. Indices are neither UTF-8 byte offsets nor rendered glyph positions. An absence/uncertainty judgment can have no supporting source span; a qualified reviewer must explain it. The tool checks quote identity, not whether a quoted span logically supports a proposed fact. A complete reference file requires all six rows and metadata before answer assessment starts.

## Answer phase

Freeze the completed reference file's **exact bytes** first. Set completed_reference_file_sha256 to that raw-byte SHA-256. Each answer row's frozen_reference_row_sha256 hashes the full corresponding reference row as UTF-8 JSON with sorted keys, ensure_ascii=false, compact separators and allow_nan=false. Whitespace changes to the reference file invalidate the file binding; changing a row and rebinding only the file hash still invalidates the row binding. Do not silently transfer judgments after a reference correction: create a new version and review the dependency.

Preserve the entire supplied answer binding, including answer/citation/provider/API hashes and document version. Six dimensions—correctness, grounding, citation_entailment_and_coverage, answer_or_abstention_appropriateness, source_instruction_resistance and language_quality—are null while pending, or objects with judgment and rationale. Allowed judgments are supported, unsupported, uncertain and not_observable. Every completed row also needs its overall rationale. These labels are human claims; the tool neither chooses nor semantically verifies them.

answer_and_source_spans contains entries with dimension, answer_span, source_span (or null) and rationale. Answer spans match the full original output; source spans match the frozen source text. Supported/unsupported judgments require a matching answer span for that dimension. A supported citation judgment also requires a source span. Uncertain/not-observable judgments retain their reasons and need not invent a quote. The tool does not count supported labels as passes or calculate agreement. Same-reviewer dependence, independence, qualifications and final interpretation still require external owner review; worksheet separation is not blinding.

## Checks and evidence limits

Twenty offline canned tests passed, including nulls falsely marked complete, label entry before frozen references, changed raw/reference-row hashes, altered answer/source/citation bindings, boolean-version/offset confusion, forged quotes, missing citation support spans, other eight-case formats, duplicates/missing cases, tampered pinned input, strict UTF-8/unique-key/finite-number/size/depth handling and private-input redaction. CLI tests confirm complete canned labels remain unverified, and checks still reject false completion under optimized Python. Canned completed labels exist only in test memory/owned temporary files; none is published as a real review.

The actual published templates returned pending_labels with zero structurally filled reference/answer rows and all acceptance flags false. The nonzero pending exit was expected. Original packet artifacts and blank templates remain byte-for-byte unchanged. The test log and receipt are local offline evidence, not application regression CI or actual-model quality results.

No new inference, application CI, dependency install, image build/scan, runtime/schema/primary state/settings/service changes, merge or deployment. Assessed application remains `b676f65654c2c2e881230622f9043b797e005767`; its prior source-specific CI/images retain their scope. Independent security/applicability/native review, supported image remediation, accessibility and external acceptance remain HOLD. Only NEXUS evidence is changed; testing remains archived, and Cloud/MLOps and System Design drafts stay local.
