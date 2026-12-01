# Security and Governance Review Method

[Project index](../README.md#development-projects)

## Evidence and scope

The initial reviews dated 1 December 2026 inspect each project's README, a security or operations source, a relevant implementation file and an existing security test file. The reviewed commit and individual blob hashes are recorded per project. This is a bounded source review, not a complete audit of every route, integration, dependency or deployment.

No application security tests were executed for the initial inventory. Existing test code is evidence of implemented checks, not a current passing result. Prior run reports remain historical and retain their own revision, environment and scope. Conflicts between old documentation and newer code are recorded as unresolved scope questions.

## Status definitions

| Status | Meaning |
| --- | --- |
| Source inspected | A relevant implementation was read. Configuration and deployed enforcement remain unverified. |
| Documented | A project guide describes the control. That statement alone is not independent verification. |
| Tests present; not run | Existing relevant test code was inspected. No new result is claimed. |
| Historical run documented | The original project records an observation for a particular prior environment and revision. |
| Partial | Only part of the control or integration is present, or the available scope is narrower than the intended deployment. |
| Planned | The source identifies future work. It must not be counted as implemented. |
| Unverified | The current evidence does not establish a conclusion. |

A control can have more than one status. Avoid a single project-wide 'secure' label or score that hides uneven evidence.

## Review categories

These are areas to assess, not assertions that the listed projects implement them all.

| Area | What to record |
| --- | --- |
| Identity | Sign-in, trusted identity provider, MFA, provisioning, offboarding, session lifetime and revocation. |
| Authorization | Role/tenant/site/record scope, default denial, service/device identity and negative tests. |
| Data protection | Classification, encryption configuration, secret storage, minimization, retention/deletion and approved recipients. |
| API and network | Origin/CSRF checks, input bounds, upload isolation, webhook verification, rate limits, TLS and egress. |
| AI and agents | Source permissions, untrusted-content boundaries, model/provider approval, tool limits, evaluation and human review. |
| Business integrity | Independent approval, revision binding, expiry, idempotency and reconciliation of uncertain effects. |
| Audit | Actor/time attribution, useful redaction, tamper resistance, protected copies and access to evidence. |
| Supply chain | Dependency pinning, review/scanning, build provenance, release signing and update integrity. |
| Operations | Backup/restore, incident detection, recovery drills, key rotation and deployment acceptance. |
| Governance | Named accountable roles, policy versions, risk/exception acceptance, change review and evidence approval. |

## Governance responsibilities

The following are proposed functions to assign for each deployment; no named individuals or organizational approvals are established by this repository.

| Function | Responsibility |
| --- | --- |
| Application owner | Accept the intended scope, access model and release decision. |
| Security reviewer | Review threats, control evidence, exceptions and unresolved security findings. |
| Data owner | Approve source use, classification, recipients, retention and deletion. |
| Model/tool owner | Approve providers, model versions, tool grants, evaluations and action limits. |
| Independent business reviewer | Decide actions reserved for human approval without self-approval. |
| Operations/incident owner | Manage credentials, monitoring, recovery, incident handling and evidence preservation. |

The policy should define when one person may hold multiple functions and where independence is mandatory. Review these assignments after role changes, material incidents or changes to sensitive integrations.

## Updating a project review

1. Record the exact application commit and environment being assessed.
2. Read the actual control implementation and its configuration path; cross-check the documentation.
3. Link existing tests and reports. If tests are run, record the command, date, selected/skipped cases, observed result and sanitized artifact.
4. Mark unresolved checks and missing integrations explicitly. Preserve historical results rather than presenting them as new.
5. For each gap, record an owner, severity rationale, due date, proposed mitigation and acceptance evidence. An approved exception needs a named approver, expiry and compensating controls.
6. Review public evidence for credentials, personal data and unrelated application content before publishing.

Screenshots should show the relevant security behavior and identify the environment/revision. A screenshot is not proof of all server-side checks. No new screenshots were captured for the initial source review.
