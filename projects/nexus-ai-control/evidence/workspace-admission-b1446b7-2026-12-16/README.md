# Bounded PostgreSQL workspace-admission schedules — 16 December 2026

Product **b1446b761433e6b5e4e0bcd75f51127e37aa7c4b**, schema **12** / console **0.16.2**. Protocol frozen/pushed at **2117d47cad3539696fbd151dd1f1e43361e324e4** before execution. [Frozen probe/protocol](frozen-protocol/README.md) · [JUnit](results.xml) · [raw bounded observations](observations.json) · [source binding](source-binding.json) · [container cleanup](container-cleanup.json) · [offline verifier](verify.py).

## Observed result

**6 passed, 0 failures/errors/skips**, one existing installed TestClient/httpx deprecation warning. PostgreSQL **16.15** in a new task-labelled owned container using existing local configID **sha256:0cefaabd882e42bcb2a2f3dc56d3ce4770560ba62fd7f197f1a2e008fd5731ab**; repo digests retained in protocol. 512MiB/1CPU/128PID limit, tmpfs data, random loopback port, no image pull or host database mount. Restricted-shell Docker denial was resolved through the authorized execution context without ACL/config changes. Primary workspace/schema/settings/services were not selected or changed.

Three same-workspace cases observe PostgreSQL wait_event_type Lock with the held dispatch PID among blockers; revocation commits only after dispatch commit. Three different-workspace cases commit revocation while the original dispatch is still held. Each case uses authenticated requester/independent reviewer/revoker sessions, with self-approval 403. Original approval version/fingerprint persists, one exact stored MockBusiness effect and call match the verified receipt, one claim, correct workspace revocation audit and original dispatch audit sequence. Same-workspace post-cutoff revocation leaves the original reviewer inactive; other-workspace revocation leaves the purchase reviewer active.

| Relation | Round | Revocation committed while dispatch held | Observation seconds | Held-case seconds |
| --- | ---: | --- | ---: | ---: |
| same | 1 | False | 0.043943 | 0.108854 |
| same | 2 | False | 0.035135 | 0.117340 |
| same | 3 | False | 0.040086 | 0.127809 |
| different | 1 | True | 0.063451 | 0.147929 |
| different | 2 | True | 0.037255 | 0.110952 |
| different | 3 | True | 0.046532 | 0.140349 |

The observation timer covers request submission through observed lock/commit; case timer covers held-dispatch schedule/futures, not seed/login/setup. Suite includes fixture/migration/password hashing/teardown. All timings are descriptive and affected by explicit synchronization. No throughput, p95, representative lock-wait distribution, capacity, tail SLO, cross-workspace fairness or global isolation guarantee is inferred from three schedules per relation.

## Fixture and proof boundaries

The existing ctx fixture creates a separate schema per case with explicit disposable schema-create opt-in. It seeds two synthetic organizations; the probe adds one synthetic other-workspace reviewer before installing observers. The native worker implementation and authenticated revoke endpoint are unpatched. A before_commit session hook deliberately holds the worker; after_commit hooks observe ordering and the engine observer identifies attempted organization admission. Read-only pg_stat_activity/pg_blocking_pids confirms the same-workspace lock. Release bounds 12s, observation bounds 5s, result bounds 10s are fixture safety deadlines, not accepted operating objectives.

This extends bounded scheduling evidence for the existing workspace dispatch fence. It does not validate a production tenant, IdP, network/TLS receiver, distributed worker, host outage or broad performance/fairness. MockBusiness uses a separate SQLite store; exact results/call rows were read independently of the control action row. Six cases represent six distinct synthetic purchases, not real money or six production acceptances. No actual model/browser/image run occurred.

The exact held containerID/task label was verified before removal; cleanup confirms removal, zero pulls and no primary service changes. No broad container/process/port stop, prune, persistent database mount or primary migration. Temporary per-case schemas belong only to this container. Host fixture state is removed after evidence capture; no connection URI, password, auth headers/cookies or operator records are published.

## Unchanged release gates

Product eight subtrees/root build inputs remain b1446b7. Existing 11-job CI/images retain their original source/date; this is not a new full hostedCI or image assessment. Both default/experimental image adoption paths HOLD, all findings OPEN. Representative contention/capacity/fairness, off-host recovery/key custody, native security remediation, human/AT accessibility, independent semantic/bilingual review by user decision and authorized customer/real-IdP/managed-secret/cloud/production acceptance remain pending. Source admission semantics and role facts retain their separate proof scopes.

The offline verifier uses Python/Git only to check retained bytes, source/protocol bindings, six case facts/order/effects and cleanup. It does not launch Docker, connect to PostgreSQL, call an API or create new runtime evidence; unsigned hashes are not independent attestation. Next decision:maintainer preservation/scope review of draft app PR #120 with security PR #2. Testing remains archived with its NEXUS-only proposal in app docs; Cloud/MLOps and System Design stay local. No merge, primary upgrade, paid resource or deployment. Synthetic local evidence is not production acceptance.
