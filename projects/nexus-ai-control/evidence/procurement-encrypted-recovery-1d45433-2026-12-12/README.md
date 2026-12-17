# Purchase-specific encrypted SQLite recovery — 12 December 2026

Assessed application **1d4543386d4da6818c2dd55799a99fab01c95cd4**, schema 12, console 0.16.2, from documentation checkout **6ec9c7a53d8e6af180840f9e6b543ff8e914fd33**. [Final probe](verified-probe.py) · [sanitized JUnit](verified.xml) · [observed facts](observed-facts.json) · [source/dependency/report binding](validation.json). Three final local cases pass, **zero failures/errors/skips**, with one existing installed Starlette/httpx deprecation warning. No product change was needed.

## What this adds

Earlier generic encrypted-recovery checks used a workbench marker and supplier receipt. This drill combines an authenticated requester, independent exact-request purchase approval, current-authority worker dispatch and audit with encrypted backup/copy/reopening. It keeps the synthetic receiver store outside the snapshot. The recovered client cannot manufacture or roll back that receiver's committed purchase history.

| Snapshot case | Final state | Actual receiver purchase rows | Source adapter methods | Restored adapter methods |
| --- | --- | ---: | --- | --- |
| approved_queue | verified | 1 | none | POST, GET |
| revoked_reviewer | blocked | 0 | none | none |
| committed_unknown | verified | 1 | POST | GET |

The queued eligible case resumes and commits one purchase, loses the response and reconciles through authoritative GET. The restored-reviewer revocation case injects active=0 only in its disposable recovered database; worker authorization blocks before any adapter call and records execution.blocked. This is not actual IdP/offboarding acceptance. The committed-unknown snapshot restores outcome_unknown, never automatically posts, and reconciles using GET only. Repeated worker calls do not resend it. Both successful cases reject conflicting reuse of the original request key and return the original action for an identical request. Receiver SQL verifies tenant/organization/action ID, exact supplier/amount/currency/purpose, receipt/external-reference correspondence and one actual purchase row. The preexisting committed receiver rows remain exactly unchanged across the unknown-outcome recovery. This is not universal exactly-once execution.

One worker claim attempt is recorded even for the authorization-blocked case because the worker increments its claim counter before revalidation. It is not an external dispatch count: that case has zero adapter calls, zero receiver operations/purchases and no execution.started. Exact audit events and split source/restored method traces are retained.

## Encrypted copy and source preservation

All source TestClient API contexts close before backup; no OS worker or background worker thread is started. Synchronous worker calls have returned and engines are disposed. Explicit disposable Settings are used, without operator .env/configuration or primary database access. An ephemeral in-memory key creates AES-256-GCM backup; key bytes are not exported or stored in the archive. Wrong-key recovery leaves no destination; an existing recovery directory is rejected. Every source control/business table's row count/checksum equals its authenticated copy before activation, and original source rows plus encrypted archive bytes remain unchanged after recovered work. Original action audit IDs survive.

The restored component uses a new plaintext copy with the same explicit session/configuration fixture settings. It is not migrated or seeded; readiness reports schema 12, anonymous access is denied and fresh authenticated login succeeds. Copy routines themselves do not start an application or claim restore acceptance. Source and recovered components are separate in-process apps; receiver transport is httpx.MockTransport into a synthetic ASGI gateway, with real HTTP transport forbidden by the fixture. An HTTPS-shaped URL is not actual TLS/network evidence. No UI, natural OS-worker restart, abrupt crash, deployed cutover or remote service is exercised here.

Both databases, encrypted archive, recovered plaintext copies and generated fixture state were removed only inside three checked task-owned fixture directories after completion. No keys, passwords, cookies, source row contents or plaintext backups are published. Probe source contains explicitly test-only login credentials. Public JUnit replaces local host/path strings; raw and sanitized hashes are recorded. Local fact manifests are unsigned consistency evidence, not independent attestation. Windows file modes in these helpers are not proof of production ACL/key custody.

## Single-run component timings

Each final archive is 593,957 bytes. Milliseconds below are one observation per tiny fixture on an existing, non-isolated Windows test host, including the described synchronous operations. They exclude incident detection, operator decisions, backup transfer/key retrieval and deployment cutover. These are neither measured production RPO/RTO nor an SLO/capacity claim.

| Case | Encrypt/backup ms | Authenticate/copy ms | Reopened ready/login ms | Authoritative reconcile ms |
| --- | ---: | ---: | ---: | ---: |
| approved_queue | 43.261 | 23.03 | 170.256 | 23.346 |
| revoked_reviewer | 49.328 | 23.157 | 171.179 | not exercised |
| committed_unknown | 39.143 | 26.02 | 169.158 | 24.846 |

## Preparatory reports and reproduction

[Initial](initial.xml)/[probe](initial-probe.py): three pass with basic persisted counts/audit. [Row verification](row_verified.xml)/[probe](row_verified-probe.py): three pass after adding exact stored argument/receipt and old receiver-row preservation checks. [Final](verified.xml)/[probe](verified-probe.py): the same three pass with split source/restored transport traces exported. No preparation failed; these overlapping runs are not nine unique scenarios. All retain their own probe/report hashes and elapsed time.

For reproduction, use a new checkout pinned above and the documented test requirements. Put the probe outside tracked source, add backend and backend/tests to PYTHONPATH, and run pytest verified-probe.py with a new empty --basetemp. The source-bound reference fixture forbids real HTTP transport; do not substitute customer credentials/endpoints or existing database settings. Existing local Python/dependency versions are recorded; no fresh install, UI build, new hosted CI or image scan occurred.

## Remaining release gates

Existing source1d45433 CI run48935705744 remains eleven successful jobs, including 68 hosted browser cases; these three local cases do not increase hosted counts. Both image paths remain HOLD (default 58 High, experimental 188 Medium/6 Low), with three experimental vendor/scan proposals still OPEN. Earlier image/scanner/database, native verification, model/load/keyboard/contrast/OS-restart evidence retains original source/date and scope.

Real shutdown/quiescence enforcement, backup/key custody and access, off-host retention, arbitrary older snapshots versus newer external effects, deployed process supervision/cutover, PostgreSQL deployment recovery, measured RPO/RTO and customer receiver contracts remain unaccepted. This drill does not prove that an old queued snapshot can safely be activated against arbitrary newer receiver state. Independent security/native review, English–Arabic reference/answer review, full accessibility and authorized customer/real IdP/managed-secret/cloud/production acceptance remain pending.

Application PR120 and security PR2 remain drafts; main, existing workspace/credentials/settings/services and primary schema/database are unchanged. Testing stays archived with its NEXUS-only proposal in application docs. Cloud/MLOps and System Design drafts stay local. No merge, paid resource or deployment. Synthetic local recovery is not production acceptance. [Manifest](manifest.json) hashes all packet files except itself.
