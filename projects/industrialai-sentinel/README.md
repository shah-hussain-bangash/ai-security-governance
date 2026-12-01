# IndustrialAI-Sentinel: Security and Governance

[All projects](../../README.md#development-projects) · [Review method](../../docs/review-method.md)

**Reviewed:** 1 December 2026. **Source revision:** `a15ec8def646fd184b75aa414548fe1c2c148e46`.

## Scope

Site-scoped equipment monitoring, team administration, maintenance review and local administrator MFA.

This is a focused review of the sources listed below, not an exhaustive security audit. No application security tests were executed for this inventory. A source or test being present does not establish deployed enforcement or a passing run.

## Security controls

| Control | Purpose and implementation detail | Evidence status | Sources |
| --- | --- | --- | --- |
| Team and site access | Keep account administration within authorized scope. The team guide requires a full-site administrator and server-side denial for scoped administrators/other roles. | Documented local implementation | [D](#reviewed-sources) |
| Access-change revocation | Invalidate stale browser access after role/site changes. The guide documents session revocation and version-token conflict checks for account edits. | Documented local implementation | [D](#reviewed-sources) |
| Administrator MFA | Protect privileged account use. The inspected MFA source includes enrollment, challenge handling, account-version binding and policy management. | Source inspected; runtime unverified | [C](#reviewed-sources) |
| MFA lifecycle checks | Cover replay, recovery and policy changes. Existing tests cover enrollment, backup codes, replay, expiry, CSRF, account changes and administrator enrollment policy. | Tests present; not run | [T](#reviewed-sources) |
| Account audit | Preserve accountable access changes. The team guide documents before/after role and site audit data while excluding passwords, hashes and edit tokens. | Documented | [D](#reviewed-sources) |

## Governance

- Observed: another full-company administrator must change an acting administrator's own access; account history is not hard-deleted.
- Observed: device gateway credentials are independent and need separate revocation from a user's browser sessions.
- Proposed: assign site owners, administrator enrollment/recovery ownership, maintenance approvers and incident escalation.

Role assignments described as proposed are recommendations, not appointments or evidence of an approved policy.

## Existing verification evidence

The inspected administrator MFA suite includes cryptographic vectors, enrollment, backup/replay, expiry, CSRF, policy requirements and device replacement.

**Current review execution status:** not run. Historical observations mentioned above belong only to the cited original run and environment. This review does not establish a new pass, certification or production release approval.

## Open gaps and next review

- Reconcile the older team guide's 'MFA future' statement with the later MFA source and tests; production enforcement still needs validation.
- Validate HTTPS, deployed concurrency, operator onboarding and recovery exercises.
- Document service/device revocation separately from human offboarding and track already-running requests.

**Risk to assess:** A user access change may leave device credentials or already-running work active; stale documentation can obscure actual MFA scope.

Before closing a gap, record its accountable owner, due date, source revision, tested environment and outcome. Named owners and deadlines have not been assigned in this initial review. See the [common review categories](../../docs/review-method.md#review-categories) for additional areas not assessed here.

## Reviewed sources

- **C — Implementation source:** [backend/mfa.py](https://github.com/shah-hussain-bangash/IndustrialAI-Sentinel/blob/a15ec8def646fd184b75aa414548fe1c2c148e46/backend/mfa.py)  
  Reviewed blob: `5466cfc89e783a2d9b61fd84a5f3f826e2f9c3e8`.
- **D — Security or operations guide:** [docs/TEAM_ACCESS_INCREMENT_2.md](https://github.com/shah-hussain-bangash/IndustrialAI-Sentinel/blob/a15ec8def646fd184b75aa414548fe1c2c148e46/docs/TEAM_ACCESS_INCREMENT_2.md)  
  Reviewed blob: `02a39ad5f9aed7f243439770a614ed528fcb6f6d`.
- **T — Existing security tests:** [tests/test_admin_mfa.py](https://github.com/shah-hussain-bangash/IndustrialAI-Sentinel/blob/a15ec8def646fd184b75aa414548fe1c2c148e46/tests/test_admin_mfa.py)  
  Reviewed blob: `89464c0e0889584d3258bc854cfa3c120e87cc73`.
- **R — Project overview:** [README.md](https://github.com/shah-hussain-bangash/IndustrialAI-Sentinel/blob/a15ec8def646fd184b75aa414548fe1c2c148e46/README.md)  
  Reviewed blob: `df736d3c3d585b1a1bd8fb2b593268e7632d650d`.

Source links identify evidence; this repository contains review documents, not copies of the application. Some source references require authorized repository access.
