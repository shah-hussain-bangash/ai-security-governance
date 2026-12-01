# Healthcare-Operations-AI-Platform: Security and Governance

[All projects](../../README.md#development-projects) · [Review method](../../docs/review-method.md)

**Reviewed:** 1 December 2026. **Source revision:** `10498513741599b7e6f7c7f448e35e2dc985fe31`.

## Scope

Patient referral operations, facility-scoped staff access, messaging and consent-gated FHIR exchange.

This is a focused review of the sources listed below, not an exhaustive security audit. No application security tests were executed for this inventory. A source or test being present does not establish deployed enforcement or a passing run.

## Security controls

| Control | Purpose and implementation detail | Evidence status | Sources |
| --- | --- | --- | --- |
| OIDC membership | Admit only provisioned people. The server validates configured HTTPS identity discovery and binds verified issuer/subject claims to active users. | Source inspected | [C](#reviewed-sources), [D](#reviewed-sources) |
| Session lifetime and revocation | Limit stale access. The deployment guide documents absolute/idle timeouts, sign-out and provisioning-based access disablement. | Documented; configured deployment unverified | [D](#reviewed-sources) |
| Facility and patient scope | Protect referral information. The README defines patient/staff responsibilities; the identity test includes production provisioning and consent-gated exchange scenarios. | Documented plus tests present | [R](#reviewed-sources), [T](#reviewed-sources) |
| Consent and exchange | Require permission for the intended recipient. The guide requires active consent and explicit reviewer initiation; retries reuse a stable business identifier and do not follow redirects. | Documented; receiver validation required | [D](#reviewed-sources) |
| Storage and audit | Protect referral records and accountability. The guide calls for encrypted restricted storage and consistent SQLite backups; app audit is append-only with external protected copies needed for independent retention. | Partial; deployment controls required | [D](#reviewed-sources) |

## Governance

- Observed: clinical reviewers, coordinators, auditors and patients have different responsibilities; identity-provider MFA and recovery remain provider responsibilities.
- Observed: consent withdrawal stops new sends/retries but cannot retract records already received or guarantee cancellation of an in-flight send.
- Proposed: assign privacy, facility access, retention, recipient-approval and incident roles before handling live patient data.

Role assignments described as proposed are recommendations, not appointments or evidence of an approved policy.

## Existing verification evidence

The existing identity test contains OIDC/provisioning/revocation and consent-gated FHIR exchange coverage; it was inspected but not run.

**Current review execution status:** not run. Historical observations mentioned above belong only to the cited original run and environment. This review does not establish a new pass, certification or production release approval.

## Open gaps and next review

- Validate recipient FHIR profiles, identifiers, authorization and conditional creation against the actual receiver.
- Confirm encryption, proxy limits, restricted logs and backup restoration in deployment.
- Approve retention/residency and patient-data handling procedures; no regulatory certification is established by these sources.

**Risk to assess:** Referral information could reach the wrong facility or recipient, especially across consent changes and uncertain sends.

Before closing a gap, record its accountable owner, due date, source revision, tested environment and outcome. Named owners and deadlines have not been assigned in this initial review. See the [common review categories](../../docs/review-method.md#review-categories) for additional areas not assessed here.

## Reviewed sources

- **C — Implementation source:** [src/server.js](https://github.com/shah-hussain-bangash/Healthcare-Operations-AI-Platform/blob/10498513741599b7e6f7c7f448e35e2dc985fe31/src/server.js)  
  Reviewed blob: `4757e971cae29dade75bffb7e35d0d862fbe86c8`.
- **D — Security or operations guide:** [docs/deployment.md](https://github.com/shah-hussain-bangash/Healthcare-Operations-AI-Platform/blob/10498513741599b7e6f7c7f448e35e2dc985fe31/docs/deployment.md)  
  Reviewed blob: `aa7d84172614f67acaa6255caedbc5fbc3e57b64`.
- **T — Existing security tests:** [test/identity.test.js](https://github.com/shah-hussain-bangash/Healthcare-Operations-AI-Platform/blob/10498513741599b7e6f7c7f448e35e2dc985fe31/test/identity.test.js)  
  Reviewed blob: `1d5de4ec6812435fa1bdeb556b1af3705d0d7952`.
- **R — Project overview:** [README.md](https://github.com/shah-hussain-bangash/Healthcare-Operations-AI-Platform/blob/10498513741599b7e6f7c7f448e35e2dc985fe31/README.md)  
  Reviewed blob: `57744b5bce2d0d91d7bc3c4e1e57d8ed4076aaf5`.

Source links identify evidence; this repository contains review documents, not copies of the application. Some source references require authorized repository access.
