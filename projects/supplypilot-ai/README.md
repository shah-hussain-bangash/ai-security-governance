# SupplyPilot-AI: Security and Governance

[All projects](../../README.md#development-projects) · [Review method](../../docs/review-method.md)

**Reviewed:** 1 December 2026. **Source revision:** `3ffcfa2bff4fd5920e7a3fe0b37035084e5e2732`.

## Scope

Supplier documents, buyer workflows, independent purchase approvals and simulated ERP dispatch.

This is a focused review of the sources listed below, not an exhaustive security audit. No application security tests were executed for this inventory. A source or test being present does not establish deployed enforcement or a passing run.

## Security controls

| Control | Purpose and implementation detail | Evidence status | Sources |
| --- | --- | --- | --- |
| Identity verification | Bind requests to known active users. The security source verifies local tokens or OIDC issuer/audience/expiry/subject and resolves users from persisted identity. | Source inspected | [C](#reviewed-sources), [D](#reviewed-sources) |
| Role and supplier scope | Separate buying, approving and supplier visibility. The security guide describes persisted tenant scoping, supplier-only offers/documents and separate buyer/approver/receipt/invoice roles. | Documented; deployment unverified | [D](#reviewed-sources) |
| Dispatch approval | Recheck authorization before a purchase effect. Existing tests cover expiry at dispatch, locked duplicate commits, revoked technical proof and cancellation after possible external effects. | Tests present; not run | [T](#reviewed-sources) |
| Document intake | Reject unsupported or unsafe inputs. The guide documents bounded PDF checks and quarantine; antivirus and parser process sandboxing are absent. | Partial | [D](#reviewed-sources) |
| Audit and AI boundary | Keep model suggestions separate from business authority. The guide describes appended actor/time/revision events and a disabled-by-default model route that cannot change records or call tools. | Documented; audit not WORM | [D](#reviewed-sources) |

## Governance

- Observed: buyer and approver duties are separate; administrator status alone is not purchasing authority.
- Observed: model field suggestions need human review; matching source text is not proof the value is correct.
- Proposed: assign supplier onboarding, spend authority, connector ownership, document retention and reconciliation responsibilities.

Role assignments described as proposed are recommendations, not appointments or evidence of an approved policy.

## Existing verification evidence

The inspected dispatch-boundary suite checks expired approvals, duplicate commits, revoked proof and cancellation after uncertain external effects.

**Current review execution status:** not run. Historical observations mentioned above belong only to the cited original run and environment. This review does not establish a new pass, certification or production release approval.

## Open gaps and next review

- Validate real identity-provider provisioning/revocation and organizational/site-level access policies.
- Add or validate malware isolation, managed private storage and protected audit retention.
- Exercise real-adapter uncertainty/reconciliation, secret rotation, deployment recovery and independent access review before a pilot.

**Risk to assess:** An expired approval or uncertain retry could produce an unauthorized or duplicate purchase.

Before closing a gap, record its accountable owner, due date, source revision, tested environment and outcome. Named owners and deadlines have not been assigned in this initial review. See the [common review categories](../../docs/review-method.md#review-categories) for additional areas not assessed here.

## Reviewed sources

- **C — Implementation source:** [backend/supplypilot/security.py](https://github.com/shah-hussain-bangash/SupplyPilot-AI/blob/3ffcfa2bff4fd5920e7a3fe0b37035084e5e2732/backend/supplypilot/security.py)  
  Reviewed blob: `ee1f56b9008e8e8cdba2d737ff5790603807b794`.
- **D — Security or operations guide:** [docs/reference/SECURITY.md](https://github.com/shah-hussain-bangash/SupplyPilot-AI/blob/3ffcfa2bff4fd5920e7a3fe0b37035084e5e2732/docs/reference/SECURITY.md)  
  Reviewed blob: `b4d8b14d84c7b9fa3ad036e893bbd0d05892d713`.
- **T — Existing security tests:** [backend/tests/test_dispatch_boundary.py](https://github.com/shah-hussain-bangash/SupplyPilot-AI/blob/3ffcfa2bff4fd5920e7a3fe0b37035084e5e2732/backend/tests/test_dispatch_boundary.py)  
  Reviewed blob: `210e6e0b26a8d8660eaff4c10dbdae97e62949e1`.
- **R — Project overview:** [README.md](https://github.com/shah-hussain-bangash/SupplyPilot-AI/blob/3ffcfa2bff4fd5920e7a3fe0b37035084e5e2732/README.md)  
  Reviewed blob: `006c806c6b1a16a6024896941c76a7f483ae483c`.

Source links identify evidence; this repository contains review documents, not copies of the application. Some source references require authorized repository access.
