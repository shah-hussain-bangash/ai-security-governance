# nexus-ai-control: Security and Governance

[All projects](../../README.md#development-projects) · [Review method](../../docs/review-method.md)

**Reviewed:** 1 December 2026. **Source revision:** `573a059b0f2d5390cf6b7659c9306c0c9a7fb948`.

## Scope

Policy-controlled AI tool requests, independent approval, worker execution and document access.

This is a focused review of the sources listed below, not an exhaustive security audit. No application security tests were executed for this inventory. A source or test being present does not establish deployed enforcement or a passing run.

## Security controls

| Control | Purpose and implementation detail | Evidence status | Sources |
| --- | --- | --- | --- |
| Workspace and environment binding | Stop an authenticated session being retargeted. The inspected security module checks workspace selectors, environment membership and bound session context. | Source inspected | [D](#reviewed-sources) |
| Policy evaluation | Restrict tool actions and amounts. The policy module implements reference policy evaluation and an optional policy-service route with policy-version data. | Source inspected | [C](#reviewed-sources) |
| Approval binding | Prevent stale or altered requests being executed. The project README describes payload-hash, policy-version and expiry-bound approval with dispatch revalidation. | Documented; runtime unverified | [R](#reviewed-sources) |
| OIDC protection | Reject untrusted or replayed identity responses. Existing tests cover PKCE, invalid claims, untrusted signing keys, single-use transactions and browser binding. | Tests present; not run | [T](#reviewed-sources) |
| Execution accountability | Avoid duplicate or uncertain side effects. The README describes persisted steps, worker claims, idempotency and reconciliation; these paths were not fully audited here. | Documented; bounded review | [R](#reviewed-sources) |

## Governance

- Observed: a requester and an independent reviewer perform separate roles before a controlled action executes.
- Observed: policy versions and workspace/environment context are part of the documented execution boundary.
- Proposed: name tool-grant owners, approve connector egress and spending limits, and review policy changes and emergency revocation.

Role assignments described as proposed are recommendations, not appointments or evidence of an approved policy.

## Existing verification evidence

The inspected OIDC suite checks signatures, claims, transaction replay, browser binding, discovery boundaries and schema readiness.

**Current review execution status:** not run. Historical observations mentioned above belong only to the cited original run and environment. This review does not establish a new pass, certification or production release approval.

## Open gaps and next review

- Verify actual configured policy routes, identity-provider trust and connector permissions in the intended environment.
- Exercise grant revocation and policy changes between approval, queueing and dispatch.
- Record operational recovery evidence and accountable incident/secret-rotation ownership.

**Risk to assess:** A stale approval, context switch or connector retry could authorize the wrong tool action.

Before closing a gap, record its accountable owner, due date, source revision, tested environment and outcome. Named owners and deadlines have not been assigned in this initial review. See the [common review categories](../../docs/review-method.md#review-categories) for additional areas not assessed here.

## Reviewed sources

- **C — Implementation source:** [backend/nexus/policy.py](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/573a059b0f2d5390cf6b7659c9306c0c9a7fb948/backend/nexus/policy.py)  
  Reviewed blob: `d17e389f2385a1c85789ac549170770842bf9137`.
- **D — Security or operations guide:** [backend/nexus/security.py](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/573a059b0f2d5390cf6b7659c9306c0c9a7fb948/backend/nexus/security.py)  
  Reviewed blob: `7cb9c33a0c8c206f0dfb5b458f0ea7fb0aea0ee2`.
- **T — Existing security tests:** [backend/tests/test_oidc_security.py](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/573a059b0f2d5390cf6b7659c9306c0c9a7fb948/backend/tests/test_oidc_security.py)  
  Reviewed blob: `465b2f1110d3f99efca8dcd7c40307f5736bbb04`.
- **R — Project overview:** [README.md](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/573a059b0f2d5390cf6b7659c9306c0c9a7fb948/README.md)  
  Reviewed blob: `011fc15e14b174e763a4b139904d92cec19abb66`.

Source links identify evidence; this repository contains review documents, not copies of the application. Some source references require authorized repository access.
