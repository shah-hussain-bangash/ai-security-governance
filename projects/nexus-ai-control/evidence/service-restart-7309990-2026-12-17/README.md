# Same-state native Windows restart at the current product revision

Assessed product **7309990cb39bea01586ea3fa5651871504814d56**, tree **fadf8fcc7ac5d3411619328f1faee2bf5fbbb0b9**, schema **12** / console **0.16.2**. **2 passed, 0 failures, 0 errors, 0 skipped, one existing Starlette/httpx TestClient warning**. This is a new execution of the unchanged historical frozen probe, not a relabel of older native restart evidence.

- **Completed purchase:** verified action, approval identity/fingerprint/version, original audit identities and stored MockBusiness result survived stop/start. Attempts and stored mock calls remained one; the purchase was not redispatched.
- **Pending approval:** original request/approval/fingerprint/audit survived, with zero attempts/effects before approval. Self-approval was denied again after restart, and the same approval completed only after independent review, producing one verified action and stored mock call.

The [frozen protocol](protocol.json) records probe/source/dependency hashes and parameters before execution. The [sanitized JUnit](verified.xml) and [validation](validation.json) retain both cases, owned process identities/creation times, audit assertions and measurements. Four sequential hidden-console lifetimes ran real `nexus.local` launcher/API/worker code over loopback HTTP, same disposable SQLite/configuration and a stub frontend. Each lifetime held four verified owned process handles; identity/ancestry/creation-time and console-membership checks bounded signalling. Every owned process exited, every port closed, and before/after ownership identities were disjoint. No primary or unrelated process was selected by process name or port ownership.

| Checkpoint / lifetime | Startup observed seconds | Stop observed seconds | Exit code | Owned survivors |
| --- | ---: | ---: | ---: | ---: |
| verified_purchase / 1 | 1.28 | 2.475 | 130 | 0 |
| verified_purchase / 2 | 1.247 | 2.394 | 130 | 0 |
| pending_approval / 1 | 1.246 | 2.462 | 130 | 0 |
| pending_approval / 2 | 1.246 | 2.417 | 130 | 0 |

Startup includes launcher readiness polling; stop includes signal-controller, exit, survivor and port checks. Suite time was **21.324s**, runner time **22.074s**. These are four local lifecycle observations on a shared host, not incident downtime, accepted latency, capacity, RPO/RTO/SLO or a performance comparison. Exit 130 is the observed controlled Ctrl-C result, not a test failure. This does not exercise abrupt/in-flight/uncertain writes, real TLS, an independent receiver purchase table, failover, backup restoration or migrations. Other current receiver/recovery/UI/CI records retain their separate scopes. No browser/UI, image, model, build or dependency-install campaign ran here.

Only the exact [task-owned fixture tree](cleanup.json) was removed after verifying no reparse points. All its generated keys, sessions, databases, stub assets and process logs stayed private until deletion. No primary installation/settings/credentials/database/service change occurred. JUnit hostname/local-path sanitization retains report hashes, all test names/counts and properties; no private database, key, password or session is published. Original private test report/log remain local, separate from fixture state.

Offline verification from this packet: `python -B verify.py . --application <matching-application-checkout> --security <security-checkout>`. It checks all **10 payload hashes**, protocol/report fields, original probe identity, source bindings and cleanup observations; it does not launch processes or rerun tests. The actual [runner](runner.py) and [probe](probe.py) retain explicit audit-workspace/runtime paths and require the appropriate Windows pytest environment and repository test helpers. Review them before use. Hashes and runner ordering are unsigned consistency evidence, not independent timestamping, process attestation, build provenance or acceptance.

Both image candidates remain **HOLD**, all findings **OPEN**, all **14 release gates unaccepted**, and independent English–Arabic review **PENDING BY USER DECISION**. No reviewer appointed/contacted, model resampling, independent human accessibility/security/native provenance or representative operations/key-custody/off-host/customer/IdP/secrets/cloud/production acceptance. The next required decision remains maintainer preservation/scope review of draft app PR #120/security PR #2 and conditional disposition of overlapping PRs. No merge, primary upgrade, paid resource or deployment. Synthetic local evidence is not production acceptance.
