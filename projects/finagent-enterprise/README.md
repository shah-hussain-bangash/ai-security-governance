# finagent-enterprise: Security and Governance

[All projects](../../README.md#development-projects) · [Review method](../../docs/review-method.md)

**Reviewed:** 1 December 2026. **Source revision:** `2c70f1d23b69ff9b3f15ea7309ddefbec80aede4`.

## Scope

Synthetic financial-crime investigations and independent case review.

This is a focused review of the sources listed below, not an exhaustive security audit. No application security tests were executed for this inventory. A source or test being present does not establish deployed enforcement or a passing run.

## Security controls

| Control | Purpose and implementation detail | Evidence status | Sources |
| --- | --- | --- | --- |
| Case access | Limit case content to authorized staff. The policy defines role permissions, tenant context, assignment-based case scope and separation-of-duties checks. | Source inspected | [C](#reviewed-sources), [D](#reviewed-sources) |
| Privileged actions | Require stronger proof before sensitive operations. The access-control guide documents MFA step-up for approvals, exports, assignments and policy publication. | Documented; runtime unverified | [D](#reviewed-sources) |
| Browser identity | Prevent forged callbacks and exposed browser tokens. The auth suite includes origin validation, state/nonce/PKCE, encrypted record binding and expired-session rejection. | Tests present; not run | [T](#reviewed-sources) |
| Audit protection | Keep changes accountable. The guide describes separate migration/application DB roles and append-only audit grants and triggers; deployment enforcement was not independently checked. | Documented; deployment unverified | [D](#reviewed-sources) |
| Delegation and emergency access | Bound exceptional authority. The guide describes expiring delegation and disabled-by-default break-glass; some time limits are explicitly proposed. | Partial / policy values proposed | [D](#reviewed-sources) |

## Governance

- Observed: analysts and reviewers have different case responsibilities; administrative status alone does not grant case-content access.
- Observed: separation of duties is checked by the policy, rather than relying on an AI instruction.
- Proposed: assign accountable access-review, incident-response and retention owners; record review dates and approved exceptions.

Role assignments described as proposed are recommendations, not appointments or evidence of an approved policy.

## Existing verification evidence

Existing browser-auth tests cover forged origins, callback binding, encrypted sessions, expiry and session-store failures.

**Current review execution status:** not run. Historical observations mentioned above belong only to the cited original run and environment. This review does not establish a new pass, certification or production release approval.

## Open gaps and next review

- Validate the configured MFA baseline and deployed database grants in the target environment.
- Resolve proposed delegation and break-glass durations through an approved operating policy.
- Complete independent access, realistic workload, recovery and live-provider verification before release.

**Risk to assess:** Case disclosure or unauthorized approval if assignment, step-up or database boundaries are configured incorrectly.

Before closing a gap, record its accountable owner, due date, source revision, tested environment and outcome. Named owners and deadlines have not been assigned in this initial review. See the [common review categories](../../docs/review-method.md#review-categories) for additional areas not assessed here.

## Reviewed sources

- **C — Implementation source:** [src/finagent/security/authorization/policy.py](https://github.com/shah-hussain-bangash/finagent-enterprise/blob/2c70f1d23b69ff9b3f15ea7309ddefbec80aede4/src/finagent/security/authorization/policy.py)  
  Reviewed blob: `1dd437719ba18846de4b834b72266ff121465019`.
- **D — Security or operations guide:** [docs/security/access-control.md](https://github.com/shah-hussain-bangash/finagent-enterprise/blob/2c70f1d23b69ff9b3f15ea7309ddefbec80aede4/docs/security/access-control.md)  
  Reviewed blob: `b3e7b91ad0e97e2cd09aaef89eb72caf62d344da`.
- **T — Existing security tests:** [apps/web/tests/auth.test.mjs](https://github.com/shah-hussain-bangash/finagent-enterprise/blob/2c70f1d23b69ff9b3f15ea7309ddefbec80aede4/apps/web/tests/auth.test.mjs)  
  Reviewed blob: `344f52df7e33377bcbb416d820d67cd59bb398d4`.
- **R — Project overview:** [README.md](https://github.com/shah-hussain-bangash/finagent-enterprise/blob/2c70f1d23b69ff9b3f15ea7309ddefbec80aede4/README.md)  
  Reviewed blob: `773a4876b9feb5dc679ddd69efd57db04d028369`.

Source links identify evidence; this repository contains review documents, not copies of the application. Some source references require authorized repository access.
