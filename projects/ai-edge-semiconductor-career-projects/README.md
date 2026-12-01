# AI-Edge-Semiconductor-Career-Projects.: Security and Governance

[All projects](../../README.md#development-projects) · [Review method](../../docs/review-method.md)

**Reviewed:** 1 December 2026. **Source revision:** `82bfe662d0750299b6c7fb8384cd182484548d1b`.

## Scope

EDGEOPS security policy demonstrations and local MQTT/FastAPI sandbox; physical hardware and production security require separate evidence.

This is a focused review of the sources listed below, not an exhaustive security audit. No application security tests were executed for this inventory. A source or test being present does not establish deployed enforcement or a passing run.

## Security controls

| Control | Purpose and implementation detail | Evidence status | Sources |
| --- | --- | --- | --- |
| Default-deny policy | Reject unsupported roles, actions or resources. The offline authorization function checks principal type, action, resource type, site/asset scope and own-device rules. | Source inspected; offline demonstrator | [C](#reviewed-sources) |
| Independent current-version review | Prevent self-approval and stale work-order decisions. The policy function requires creator separation and an exact non-boolean integer version match. | Source inspected; offline demonstrator | [C](#reviewed-sources), [T](#reviewed-sources) |
| Agent action limits | Keep AI outside equipment actuation and privilege changes. The policy suite includes denials for motor control, shell execution, role grants and unauthorized asset drafts. | Tests present; not run | [T](#reviewed-sources) |
| Device transport | Explore authenticated device traffic. EA-28 documents a disposable local mTLS broker, topic ACL and separate in-process API JWT tests. | Sandbox documented; execution not established here | [D](#reviewed-sources) |
| Runtime identity | Keep a policy function separate from authentication. The source explicitly requires callers to authenticate principals and says it is not an identity provider or production gateway. | Partial; integration required | [C](#reviewed-sources) |

## Governance

- Observed: hardware actuation and production credentials are excluded from the reviewed security sandbox scope.
- Observed: the authorization demonstrator uses synthetic inputs and does not itself authenticate devices or people.
- Proposed: assign hardware-safety, certificate lifecycle, firmware-release, model-change and work-order approval roles.

Role assignments described as proposed are recommendations, not appointments or evidence of an approved policy.

## Existing verification evidence

The inspected policy suite includes cross-site/asset denials, default-deny cases, self-approval and stale-version checks, and prohibited agent actions.

**Current review execution status:** not run. Historical observations mentioned above belong only to the cited original run and environment. This review does not establish a new pass, certification or production release approval.

## Open gaps and next review

- Validate real device identity, certificate rotation/revocation and broker-to-gateway-to-API behavior separately.
- Record which sandbox suites actually ran; the inspected EA-28 document labels its initial harness not yet executed.
- Resolve current integration status across later sandbox files before claiming an end-to-end system or factory readiness.

**Risk to assess:** An offline policy demonstration could be mistaken for an authenticated live device control boundary.

Before closing a gap, record its accountable owner, due date, source revision, tested environment and outcome. Named owners and deadlines have not been assigned in this initial review. See the [common review categories](../../docs/review-method.md#review-categories) for additional areas not assessed here.

## Reviewed sources

- **C — Implementation source:** [projects/industrial-edge-ai-predictive-maintenance/enterprise-architecture/security/policy/edgeops_policy.py](https://github.com/shah-hussain-bangash/AI-Edge-Semiconductor-Career-Projects./blob/82bfe662d0750299b6c7fb8384cd182484548d1b/projects/industrial-edge-ai-predictive-maintenance/enterprise-architecture/security/policy/edgeops_policy.py)  
  Reviewed blob: `5a44510b2e049282619036d42fdd4d362e516982`.
- **D — Security or operations guide:** [projects/industrial-edge-ai-predictive-maintenance/enterprise-architecture/28-LOCAL-MQTT-AND-FASTAPI-SECURITY-SANDBOX.md](https://github.com/shah-hussain-bangash/AI-Edge-Semiconductor-Career-Projects./blob/82bfe662d0750299b6c7fb8384cd182484548d1b/projects/industrial-edge-ai-predictive-maintenance/enterprise-architecture/28-LOCAL-MQTT-AND-FASTAPI-SECURITY-SANDBOX.md)  
  Reviewed blob: `b77141e0baeb2ee7501370cf5c7c4ee81ed29f20`.
- **T — Existing security tests:** [projects/industrial-edge-ai-predictive-maintenance/enterprise-architecture/security/tests/test_zero_trust_policy.py](https://github.com/shah-hussain-bangash/AI-Edge-Semiconductor-Career-Projects./blob/82bfe662d0750299b6c7fb8384cd182484548d1b/projects/industrial-edge-ai-predictive-maintenance/enterprise-architecture/security/tests/test_zero_trust_policy.py)  
  Reviewed blob: `7b501c842cede9ade81f36671f39296a29f52e65`.
- **R — Project overview:** [README.md](https://github.com/shah-hussain-bangash/AI-Edge-Semiconductor-Career-Projects./blob/82bfe662d0750299b6c7fb8384cd182484548d1b/README.md)  
  Reviewed blob: `9c483905a2946e9c57c3d711562158fd61b25321`.

Source links identify evidence; this repository contains review documents, not copies of the application. Some source references require authorized repository access.
