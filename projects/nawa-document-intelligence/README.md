# nawa-document-intelligence: Security and Governance

[All projects](../../README.md#development-projects) · [Review method](../../docs/review-method.md)

**Reviewed:** 1 December 2026. **Source revision:** `102f1ab2a67eb818044829b33d439a71cf6f23f2`.

## Scope

Document intake, quotation evidence and reviewed procurement comparisons. The Python demo, local portal and desktop application are separate evidence scopes.

This is a focused review of the sources listed below, not an exhaustive security audit. No application security tests were executed for this inventory. A source or test being present does not establish deployed enforcement or a passing run.

## Security controls

| Control | Purpose and implementation detail | Evidence status | Sources |
| --- | --- | --- | --- |
| Review integrity | Reject tampered or stale decisions. The demo review module uses revision checks, event digests, financial validation and source provenance. | Source inspected; demo scope | [C](#reviewed-sources), [T](#reviewed-sources) |
| Independent approval | Prevent an analyst approving their own comparison. A 30 November local staging rehearsal records an analyst approval denial and a separate reviewer approval. | Historical run documented | [D](#reviewed-sources) |
| Tenant isolation | Protect original evidence across workspaces. The same rehearsal records a different tenant receiving 404 for a pinned source. | Historical run documented | [D](#reviewed-sources) |
| Identity | Require authenticated, bound sessions. The portal rehearsal records real local Keycloak authorization-code flows with PKCE and verified local TLS. | Historical local run; not production acceptance | [D](#reviewed-sources) |
| Recovery accountability | Preserve source versions and audit records after restart. The rehearsal records queued-work recovery, exact original-file retention and persisted review/worker audit events. | Historical run documented | [D](#reviewed-sources) |

## Governance

- Observed: extracted values remain subject to human source review; event provenance and revisions accompany demo corrections.
- Observed: the portal rehearsal uses separate synthetic analyst/reviewer accounts and a disposable staging workspace.
- Proposed: assign document-classification, retention, reviewer-authorization and incident owners for the intended deployment.

Role assignments described as proposed are recommendations, not appointments or evidence of an approved policy.

## Existing verification evidence

The inspected demo review suite contains stale-revision, tampered-event, broken-chain, invalid-provenance and approval-validation checks. The portal rehearsal is separate historical evidence.

**Current review execution status:** not run. Historical observations mentioned above belong only to the cited original run and environment. This review does not establish a new pass, certification or production release approval.

## Open gaps and next review

- Do not transfer Python-demo integrity results to portal or desktop access controls without testing that application.
- Validate malicious-file handling, production storage permissions, identity administration and backup controls for the deployed version.
- Define permissioned OCR evaluation data, retention periods and publication approval for evidence.

**Risk to assess:** Incorrect or unauthorized source evidence could influence a procurement decision or be exposed across tenants.

Before closing a gap, record its accountable owner, due date, source revision, tested environment and outcome. Named owners and deadlines have not been assigned in this initial review. See the [common review categories](../../docs/review-method.md#review-categories) for additional areas not assessed here.

## Reviewed sources

- **C — Implementation source:** [demo/nawa_demo/review.py](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/102f1ab2a67eb818044829b33d439a71cf6f23f2/demo/nawa_demo/review.py)  
  Reviewed blob: `8ddd8e0a1317ec95ad52eae4f784f0af1498fb08`.
- **D — Security or operations guide:** [docs/07-case-study/AUTHENTICATED_PORTAL_RECOVERY_REHEARSAL.md](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/102f1ab2a67eb818044829b33d439a71cf6f23f2/docs/07-case-study/AUTHENTICATED_PORTAL_RECOVERY_REHEARSAL.md)  
  Reviewed blob: `5d6ff190f838700350a3e3f939f07863b63db450`.
- **T — Existing security tests:** [demo/tests/test_review.py](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/102f1ab2a67eb818044829b33d439a71cf6f23f2/demo/tests/test_review.py)  
  Reviewed blob: `3fc9ee9b63c52e954036cc6fd75916c1b89deebb`.
- **R — Project overview:** [README.md](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/102f1ab2a67eb818044829b33d439a71cf6f23f2/README.md)  
  Reviewed blob: `a709be12299c34b27710a28ae6bf6a9e05e8a641`.

Source links identify evidence; this repository contains review documents, not copies of the application. Some source references require authorized repository access.
