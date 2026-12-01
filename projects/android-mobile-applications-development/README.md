# Android-Mobile-Applications-Development: Security and Governance

[All projects](../../README.md#development-projects) · [Review method](../../docs/review-method.md)

**Reviewed:** 1 December 2026. **Source revision:** `305da0749560bab358fbb26ce8856b5221f98310`.

## Scope

The native NAWA Android client, private backend access, protected summaries and signed local APK updates.

This is a focused review of the sources listed below, not an exhaustive security audit. No application security tests were executed for this inventory. A source or test being present does not establish deployed enforcement or a passing run.

## Security controls

| Control | Purpose and implementation detail | Evidence status | Sources |
| --- | --- | --- | --- |
| Transport restriction | Prevent cleartext traffic in the main app configuration. The inspected main network security configuration sets cleartextTrafficPermitted=false; development variants must be assessed separately. | Source inspected; variant-specific | [C](#reviewed-sources) |
| Offline summary protection | Limit data available while disconnected. The 1.3 guide documents origin-bound Android Keystore AES-GCM storage, device-credential confirmation, expiry and sign-out removal. | Documented; device runtime unverified | [D](#reviewed-sources) |
| Safe reconnection | Avoid replaying uncertain business writes. The guide says retry refreshes safe reads and does not replay uploads or approvals. | Documented | [D](#reviewed-sources) |
| Update integrity | Reject an untrusted APK. The guide documents size/digest, package identity, signing-certificate and non-decreasing-version checks before Android installation confirmation. | Documented; installation not exercised | [D](#reviewed-sources) |
| Native identity handoff | Prevent ticket substitution and replay. Existing tests cover verifier binding, single-use handoff, expiry and revoked membership. | Tests present; not run | [T](#reviewed-sources) |

## Governance

- Observed: live evidence, AI and approvals require the backend; offline summaries are read-only and cannot provide a fresh server permission check.
- Observed: user device-credential knowledge can unlock a saved summary; server revocation cannot retract an offline copy immediately.
- Proposed: assign supported-device policy, release-signing custody, private distribution, lost-device handling and data-retention owners.

Role assignments described as proposed are recommendations, not appointments or evidence of an approved policy.

## Existing verification evidence

The inspected native identity suite checks verifier binding, single-use sessions, expiry, membership revocation and required OIDC/challenge context.

**Current review execution status:** not run. Historical observations mentioned above belong only to the cited original run and environment. This review does not establish a new pass, certification or production release approval.

## Open gaps and next review

- Validate every build variant and real-device lifecycle, including process death, logout, lock removal and certificate changes.
- Review signing-key recovery, update publication controls and actual hosted OIDC configuration.
- Approve offline-summary use on managed/shared devices and document remote-revocation limits.

**Risk to assess:** A lost/shared phone or unreviewed build variant could expose saved summaries or weaken the intended transport boundary.

Before closing a gap, record its accountable owner, due date, source revision, tested environment and outcome. Named owners and deadlines have not been assigned in this initial review. See the [common review categories](../../docs/review-method.md#review-categories) for additional areas not assessed here.

## Reviewed sources

- **C — Implementation source:** [apps/nawa-native-android/app/src/main/res/xml/network_security_config.xml](https://github.com/shah-hussain-bangash/Android-Mobile-Applications-Development/blob/305da0749560bab358fbb26ce8856b5221f98310/apps/nawa-native-android/app/src/main/res/xml/network_security_config.xml)  
  Reviewed blob: `897dcea00574c36fe2383e160fa9443088d42577`.
- **D — Security or operations guide:** [apps/nawa-native-android/COMPLETION-1.3.md](https://github.com/shah-hussain-bangash/Android-Mobile-Applications-Development/blob/305da0749560bab358fbb26ce8856b5221f98310/apps/nawa-native-android/COMPLETION-1.3.md)  
  Reviewed blob: `544b543dc788f610594cf0e5cb4f08e02d9eed10`.
- **T — Existing security tests:** [apps/nawa-native-android/server/tests/integration/test_mobile_identity.py](https://github.com/shah-hussain-bangash/Android-Mobile-Applications-Development/blob/305da0749560bab358fbb26ce8856b5221f98310/apps/nawa-native-android/server/tests/integration/test_mobile_identity.py)  
  Reviewed blob: `b37edf2449cba1a67d6434d8a710571c46bb6e24`.
- **R — Project overview:** [README.md](https://github.com/shah-hussain-bangash/Android-Mobile-Applications-Development/blob/305da0749560bab358fbb26ce8856b5221f98310/README.md)  
  Reviewed blob: `4f76984d730e887ae7f2eabf35e714a2a2081719`.

Source links identify evidence; this repository contains review documents, not copies of the application. Some source references require authorized repository access.
