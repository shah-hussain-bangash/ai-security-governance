# dubai-property-developers: Security and Governance

[All projects](../../README.md#development-projects) · [Review method](../../docs/review-method.md)

**Reviewed:** 1 December 2026. **Source revision:** `4f4b404d3762df3e12596cbeba41311dd18fa2ac`.

## Scope

Customer enquiries, tenant-scoped agent workflows, portal account sessions and controlled outbound actions.

This is a focused review of the sources listed below, not an exhaustive security audit. No application security tests were executed for this inventory. A source or test being present does not establish deployed enforcement or a passing run.

## Security controls

| Control | Purpose and implementation detail | Evidence status | Sources |
| --- | --- | --- | --- |
| Role permissions | Restrict business tools to permitted roles. The RBAC source defines principal permissions and a limited automation/system principal. | Source inspected | [C](#reviewed-sources) |
| Tenant and approval boundaries | Keep records and business actions scoped. The security guide documents tenant-filtered repositories, checked approvals and configurable human approval before outbound actions. | Documented; deployed paths unverified | [D](#reviewed-sources) |
| Portal session privacy | Limit security controls to the current member. The inspected portal tests check token/digest exclusion, own-session revocation and denial of foreign session references. | Tests present; not run | [T](#reviewed-sources) |
| Input and webhook controls | Reduce unsafe input and replay. The guide documents sanitization, signed-webhook verification, replay-store behavior and the limits of process-local storage. | Documented; integration scope limited | [D](#reviewed-sources) |
| Data minimization | Avoid leaking customer information into operational records. The guide documents redacted summaries/logs and configurable PII masking; retention enforcement is listed as planned. | Partial | [D](#reviewed-sources) |

## Governance

- Observed: automation/system authority is intentionally constrained; a prompt cannot assign permissions.
- Observed: retention configuration and a functioning deletion/enforcement service are distinct controls.
- Proposed: assign enquiry-consent, source-approval, outreach-approval, privacy and incident owners.

Role assignments described as proposed are recommendations, not appointments or evidence of an approved policy.

## Existing verification evidence

The inspected portal account-security suite checks self-service sessions, cross-member denial, malformed references and expired-session behavior.

**Current review execution status:** not run. Historical observations mentioned above belong only to the cited original run and environment. This review does not establish a new pass, certification or production release approval.

## Open gaps and next review

- Resolve foundation documentation versus newer portal identity features before claiming complete end-to-end authentication.
- Verify shared replay protection, actual provider configuration and approved outbound flows in deployment.
- Implement or validate retention/deletion, protected approval payloads and independent security review.

**Risk to assess:** Customer data or outbound messaging authority may escape its tenant or approval scope.

Before closing a gap, record its accountable owner, due date, source revision, tested environment and outcome. Named owners and deadlines have not been assigned in this initial review. See the [common review categories](../../docs/review-method.md#review-categories) for additional areas not assessed here.

## Reviewed sources

- **C — Implementation source:** [core/security/rbac.py](https://github.com/shah-hussain-bangash/dubai-property-developers/blob/4f4b404d3762df3e12596cbeba41311dd18fa2ac/core/security/rbac.py)  
  Reviewed blob: `7e0a45b772e82861d785964faa14a3d8747f27d8`.
- **D — Security or operations guide:** [docs/security/README.md](https://github.com/shah-hussain-bangash/dubai-property-developers/blob/4f4b404d3762df3e12596cbeba41311dd18fa2ac/docs/security/README.md)  
  Reviewed blob: `7f583a229deff445ca5a77e58bc891ef18558c36`.
- **T — Existing security tests:** [apps/dashboard/src/__tests__/PortalSecurity.test.ts](https://github.com/shah-hussain-bangash/dubai-property-developers/blob/4f4b404d3762df3e12596cbeba41311dd18fa2ac/apps/dashboard/src/__tests__/PortalSecurity.test.ts)  
  Reviewed blob: `0d825ccfac701704a4cd676d7c393f9181499c5a`.
- **R — Project overview:** [README.md](https://github.com/shah-hussain-bangash/dubai-property-developers/blob/4f4b404d3762df3e12596cbeba41311dd18fa2ac/README.md)  
  Reviewed blob: `b482a64509ece9188879f5e76dbd2797abf8d477`.

Source links identify evidence; this repository contains review documents, not copies of the application. Some source references require authorized repository access.
