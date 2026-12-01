# AI-Projects-Development: Security and Governance

[All projects](../../README.md#development-projects) · [Review method](../../docs/review-method.md)

**Reviewed:** 1 December 2026. **Source revision:** `b7e49ffca3e1bf7a5217ec46157ebd77a55979e6`.

## Scope

The UAE Sovereign Agentic AI local learning platform, with tenant-scoped evidence, procurement review and optional models.

This is a focused review of the sources listed below, not an exhaustive security audit. No application security tests were executed for this inventory. A source or test being present does not establish deployed enforcement or a passing run.

## Security controls

| Control | Purpose and implementation detail | Evidence status | Sources |
| --- | --- | --- | --- |
| OIDC sign-in | Bind identity to a trusted issuer and provisioned subject. The auth source implements state/PKCE/nonce, trusted-origin discovery and callback validation; the operations guide defines the provisioning boundary. | Source inspected | [C](#reviewed-sources), [D](#reviewed-sources) |
| Session and request scope | Restrict mutations and evidence access. The operations guide documents per-request membership, CSRF/Origin checks and tenant/role-scoped evidence. | Documented plus tests present | [D](#reviewed-sources), [T](#reviewed-sources) |
| Production mode guard | Prevent a demo configuration being mistaken for deployment identity. The operations guide says production refuses demo authentication, demo seeding and HTTP web origin; corresponding workspace checks exist. | Documented plus tests present | [D](#reviewed-sources), [T](#reviewed-sources) |
| Independent review and replay | Keep workflow decisions bound to the right revision. The workspace suite contains independent approval, stale revision, run-idempotency and revoked-membership checks. | Tests present; not run | [T](#reviewed-sources) |
| Evidence and recovery | Protect original versions and restoration. The guide describes bounded parsing, scoped publication, leases and hash-verified restore into a new directory; parser limits are not full malware isolation. | Partial / documented | [D](#reviewed-sources) |

## Governance

- Observed: local demo sign-in and synthetic procurement outcomes are learning features rather than government or purchasing authority.
- Observed: optional model use is constrained by classification allowlists; source citations do not validate general factual accuracy.
- Proposed: assign source-policy authority, model-route approval, retention, reviewer membership and operational recovery owners.

Role assignments described as proposed are recommendations, not appointments or evidence of an approved policy.

## Existing verification evidence

The inspected workspace suite includes CSRF/Origin, tenant read/write/search isolation, approval independence, stale revisions, role denial and production/demo guards.

**Current review execution status:** not run. Historical observations mentioned above belong only to the cited original run and environment. This review does not establish a new pass, certification or production release approval.

## Open gaps and next review

- Accept production identity, MFA, trust rotation, provisioning and recovery through a real operating review.
- Validate malicious-file isolation, production storage protection and permissioned bilingual model quality.
- Do not infer distributed external-effect recovery: the documented platform has no external purchasing/payment execution.

**Risk to assess:** A synthetic workflow or cited model answer could be mistaken for authorized real procurement or verified policy interpretation.

Before closing a gap, record its accountable owner, due date, source revision, tested environment and outcome. Named owners and deadlines have not been assigned in this initial review. See the [common review categories](../../docs/review-method.md#review-categories) for additional areas not assessed here.

## Reviewed sources

- **C — Implementation source:** [project/backend/src/uae_ai/api/auth.py](https://github.com/shah-hussain-bangash/AI-Projects-Development/blob/b7e49ffca3e1bf7a5217ec46157ebd77a55979e6/project/backend/src/uae_ai/api/auth.py)  
  Reviewed blob: `87b28c95ea3ac1f52812502a74649eb56ea37121`.
- **D — Security or operations guide:** [project/docs/implementation/02_OPERATIONS_AND_LIMITS.md](https://github.com/shah-hussain-bangash/AI-Projects-Development/blob/b7e49ffca3e1bf7a5217ec46157ebd77a55979e6/project/docs/implementation/02_OPERATIONS_AND_LIMITS.md)  
  Reviewed blob: `2c9c17ba267a97e5c5ac1e25dbb6e9441ee4ce14`.
- **T — Existing security tests:** [project/tests/integration/test_workspace.py](https://github.com/shah-hussain-bangash/AI-Projects-Development/blob/b7e49ffca3e1bf7a5217ec46157ebd77a55979e6/project/tests/integration/test_workspace.py)  
  Reviewed blob: `57ef453f71762d541baffc54c367e1e3865849bc`.
- **R — Project overview:** [README.md](https://github.com/shah-hussain-bangash/AI-Projects-Development/blob/b7e49ffca3e1bf7a5217ec46157ebd77a55979e6/README.md)  
  Reviewed blob: `6064a3044add74ad2e00d596503f6c539de6483c`.

Source links identify evidence; this repository contains review documents, not copies of the application. Some source references require authorized repository access.
