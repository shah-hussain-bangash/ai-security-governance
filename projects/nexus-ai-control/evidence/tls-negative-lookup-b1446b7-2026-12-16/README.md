# Negative authoritative HTTPS lookup recovery — 16 December 2026

Product **b1446b761433e6b5e4e0bcd75f51127e37aa7c4b**, schema **12** / console **0.16.2**. Exact protocol frozen/pushed at **03b7dbf5336055147e979775d6346d3116f3f340** before execution. [Frozen protocol/probe](frozen-protocol/README.md) · [JUnit](results.xml) · [observations](observations.json) · [selected actual synthetic rows](stored-effects-and-audit.json) · [source binding](source-binding.json) · [runtime](runtime.json) · [cleanup](fixture-cleanup.json) · [offline verifier](verify.py).

**4 passed, 0 failures/errors/skips**, one existing TestClient/httpx deprecation warning. Requester authenticates, exact purchase requires independent approval, self-review returns403. Real loopback TLS receiver commits its purchase then closes the socket without a response. Worker records outcome_unknown. Only the owned receiver's first GET wire response is changed; worker/authentication/connector/clock/storage stay unpatched.

| First receiver GET | First control reconciliation | Saved state / reconciliation audit |
| --- | --- | --- |
|404 missing |200, matched false |outcome_unknown; event status outcome_unknown |
|200 mismatched amount |200, matched false |outcome_unknown; event status outcome_unknown |
|503 unavailable |503 RECONCILIATION_UNAVAILABLE |outcome_unknown; no new action audit |
|200 wrong tenant |503 RECONCILIATION_UNAVAILABLE |outcome_unknown; no new action audit |

Second GET returns the original scoped receipt and verifies the action. Each case has **one purchase POST, two GETs, one stored result/call and one claim**, nine empty worker polls across the three stages, original fingerprint/approval policy/independent reviewer and original audit IDs preserved. A further reconciliation returns409 NOT_UNKNOWN with no receiver lookup. HTTP200 or execution.reconciled alone is not purchase success. Missing404 is not permission to replay a possibly committed purchase.

Read-only selected final row export retains four actual synthetic receiver effects/calls, four action/approval rows and26 audit rows. Their exact receiver stored representation hashes match the frozen test's before/after hashes. The export omits users/sessions/passwords/tokens/certificates/private keys/whole databases/absolute paths. Intermediate states and original ID preservation are test assertions in JUnit,not independently attested snapshots. Control API and worker are in process; HTTPS uses the existing generated private CA and process-local localhost:443 mapping to an owned ephemeral listener. Separate receiver/control SQLite. Fixtures close the owned listener;exact host fixture directory removed after selected read-only export. No primary state or services changed.

Not browser,OS-worker restart,real identity provider,external/customer receiver,power-loss,multi-host,load,universal exactly-once or production acceptance. Suite/wall times include artificial schedules/fixtures and are not service targets. Both images HOLD/all findings OPEN; independent English–Arabic review stays pending by user decision,alongside human accessibility,native remediation,representative operations and authorized customer/cloud/production gates. No source patch,schema/dependency upgrade,new full CI/image build/scan/model run,merge,paid resource or deployment. Earlier packets/failures remain unchanged.

From fresh local clones of both draft branches, with Python/Git and no dependencies installed:

```powershell
python -B projects/nexus-ai-control/evidence/tls-negative-lookup-b1446b7-2026-12-16/verify.py --security . --application ../nexus-ai-control
```

This unsigned offline verifier checks retained Git/source/hash/JUnit/selected-row consistency. It does not rerun TLS/SQL/API,independently attest execution or accept production operation.
