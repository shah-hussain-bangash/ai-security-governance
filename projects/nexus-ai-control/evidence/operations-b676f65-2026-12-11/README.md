# Operational evidence reconciliation — 11 December 2026

Assessed application **b676f65654c2c2e881230622f9043b797e005767**, schema 12, console 0.16.2. This is a read-only reanalysis of retained [CI 48721936306](https://github.com/shah-hussain-bangash/nexus-ai-control/actions/runs/48721936306), not a fresh recovery, application run or production acceptance. Hosted merge checkout a8da6a055f326c37ed4b08dc1afd38f82c9c6ac9 shares tree 0a660dc4e77a9dc2e84ca050074146264d369ca6 with the assessed source. Later publication heads change evidence/documents only.

[Raw reports and original completion receipt](../receipt-json-b676f65-2026-12-11/ci-completion.json) are pinned to security commit 2cedc31693a5eec79373b82572e087b105db063c. The portable auditor verifies seven exact input SHA256 values before reading six JUnits. [Every selected test name/status/skip reason](report-audit.json) and [source file hashes](source-scope.json) are retained.

| Operational scope | Observed current-source result | Meaning and limits |
| --- | --- | --- |
| Backup and inspection | 162 passed per Python suite and PostgreSQL main | Publication/destination/source/relationship/manifest/streaming/encryption/inspection cases, including negative controls. Not 162 real restores. |
| Isolated SQLite recovery copy | 20 passed per Python suite and PostgreSQL main | Fresh isolated target, source and destination preservation, invalid archive rejection. Not primary activation. |
| Synthetic recovered API and verifier | 51 passed per Python suite and PostgreSQL main | Recovered fixture API/auth/records plus evidence-verifier fixtures. Not 51 customer recovery operations. |
| Container tooling guards | 37 passed per Python suite and PostgreSQL main | Bounded client/mount/destination/error checks; distinct from actual server restore. |
| PostgreSQL safety cases | 23 passed in each Python suite and dedicated PostgreSQL recovery report | Fixed CI identity, generated targets, authenticated archive boundary and atomic restore controls. |
| Actual PostgreSQL rehearsal | 1 passed in dedicated recovery report; 1 skipped in each ordinary Python suite | Real small fixture restore and deliberate SQL-conflict rollback in the fixed disposable CI service. |
| Browser worker replacement | 3 passed | Production-built Chromium console, stopped owned worker before submission; different PID restarted after independent approval for normal, failed-before-commit and unknown/reconciled synthetic outcomes. |
| Native Windows shutdown | 2 passed in Windows report; 2 skipped in each Linux Python/PostgreSQL main report | Owned API/worker Ctrl+C shutdown after verified synthetic supplier read, with inherited-ignore false/true. Not abrupt-kill recovery or a full production frontend acceptance. |

All selected rows have zero failures/errors. Suites overlap: do not sum these rows into independent business operations or a new overall suite count. The complete Windows report separately has one POSIX-only launcher test skipped; this is not one of the two native Windows shutdown cases. Complete original suite totals/skips stay in the original CI receipt. JUnit times include fixture/assertion overhead and are not RTO, RPO, receiver latency or service capacity.

## Actual recovery boundary

The source at the pinned revision gates the real PostgreSQL rehearsal to Linux GitHub Actions and the fixed disposable service, without loading operator Settings. It creates three invocation-owned UUID databases: source, success target and deliberate-conflict target. No operator database is selected. A small source fixture stores three local users, a prompt marker and one explicit synthetic supplier receipt, not an independently approved purchase.

The encrypted archive authenticates before a dump reaches the restore callback. Wrong key, changed ciphertext, truncation and an authenticated invalid manifest must not invoke restore or change the fresh target. The valid path uses pg_restore single transaction, exit-on-error, no-owner/no-privileges and an explicit fresh target with a read-only dump mount. A deliberate existing-table conflict must match its exact expected category and preserve relation identities and canary rows; arbitrary tool failure cannot count as rollback. Recovered control/business records are compared, no migration/seed runs on the recovered fixture, and recovered API readiness/login/CSRF/auditor permissions and receipt lookup are checked. Original source records/sessions/business receipt and encrypted archive remain unchanged. Only invocation-created databases enter cleanup; cleanup failure fails the test.

This proves bounded same-release PostgreSQL 16 fixture recovery plus a synthetic SQLite business copy. It does not prove role/tablespace recovery, customer data, live external effects, key custody/off-host backup, deployment secret/IdP continuity, failover, cutover/rollback or representative database volume. The arbitrary-archive inspector still reports postgresql_restore_verified false; this CI result does not authenticate an operator archive.

## Checkout and restart boundaries

The original CI retains checkout/source-log identity and installation/build steps. This audit does not create another fresh machine or clean checkout, install dependencies, run package managers or measure setup duration. Reproducibility remains bounded to those recorded hosted jobs and unchanged source trees. Browser replacement is a controlled process stop and restart around queued work, not power-loss/abrupt-crash proof. Native Windows shutdown is graceful owned-process cleanup. Competing/stale claim and lost-response business semantics remain separately mapped in the original procurement assertion map; no universal exactly-once claim.

## Reproduce the report audit

Use standard-library Python from the security repository root:

```text
python projects/nexus-ai-control/evidence/operations-b676f65-2026-12-11/audit_reports.py --evidence-root projects/nexus-ai-control/evidence/receipt-json-b676f65-2026-12-11 --output NEW_OUTPUT.json
```

The output must be a new file. No network, application, model, archive program or database call is made. The output is deterministic for pinned bytes. Report durations are retained for transparency without an operational SLA interpretation.

## Unresolved acceptance

Both image paths remain HOLD, with raw findings unchanged and no accepted security dispositions. Qualified English–Arabic review stays pending per user instruction. Actual screen-reader/device/RTL checks and authorized customer sandbox, real identity provider, managed secrets, cloud and production acceptance remain pending. No primary schema/environment/credentials/settings/services changed; no merge, deployment or paid resource. Testing repository remains archived; its NEXUS-only update stays a labeled draft in application PR120. Cloud/MLOps and System Design drafts remain local.
