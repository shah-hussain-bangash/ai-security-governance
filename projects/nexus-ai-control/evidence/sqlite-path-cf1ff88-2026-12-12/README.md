# SQLite path review — findings remain OPEN

Assessed application **cf1ff882b316232a6066233a75f8246ba6114fcc**, executed from documentation checkout 9396adf8deb5f008322eefa2080a814020d3dbc4. This is a bounded source/host observation, not a fix, native applicability verdict or adoption acceptance. [Application PR120](https://github.com/shah-hussain-bangash/nexus-ai-control/pull/120) retains its existing 11-job/80-browser CI and fresh image assessment at their original source/dates. No product/dependency/schema change, new image build/scan or deployment.

## Exact assessed-image boundary

[Image binding](image-binding.json) pins the parent a5fe5f6 packet and six immutable records, default build receipt `sha256:35a92ff83c4bff0907aae2bd2861cbf21abbc2ddb9944e3c25756ebfc63c46b9`, scan/SBOM/runtime hashes and scanner/database metadata. The retained image measured SQLite **3.46.1**, package **libsqlite3-0 3.46.1-7+deb13u2**, with **ENABLE_FTS5 and ENABLE_SESSION**. Its Python SQLite module and startup-library paths/hashes are retained; presence is not API-use or build-input proof. Three selected raw findings remain **High/OPEN**; all 58 default High findings and both image holds remain unchanged.

Fresh factual official source-package rows are retained with response hashes; full page prose/payloads are not published:

| Advisory | Trixie comparison string | Vendor table status | Retrieval UTC |
| --- | --- | --- | --- |
| [CVE-2026-119373](https://security-tracker.debian.org/tracker/CVE-2026-119373) | 3.46.1-7+deb13u2 | vulnerable | 2026-12-12T09:24:39.080747+00:00 |
| [CVE-2026-119374](https://security-tracker.debian.org/tracker/CVE-2026-119374) | 3.46.1-7+deb13u2 | vulnerable | 2026-12-12T09:24:40.100851+00:00 |
| [CVE-2026-119379](https://security-tracker.debian.org/tracker/CVE-2026-119379) | 3.46.1-7+deb13u2 | vulnerable | 2026-12-12T09:24:41.008701+00:00 |

[Vendor review](vendor-review.json) is not a configured APT candidate query or proof of a supported installed-release upgrade. A fixed version in a different distribution is not automatically a supported Trixie backport. Scanner High is retained regardless of vendor policy wording. No suppression, accepted VEX/risk, finding closure or experimental-image switch.

## Static path review and ordinary trace

[Source review](source-review.json) compares **111 tracked runtime Python files** with assessed Git blobs, parses AST, inventories **206 SQL/connection/backup call sites** and pins 13 selected function blocks plus three fixture dependencies. No selected literal/callee FTS/session/extension signature was found in this owned-runtime corpus. This is syntax inventory and manual source review, not taint analysis, an exhaustive call graph or proof native code is unreachable. Third-party/generated/restore/native paths remain unproven.

Owned document search filters authorized document/chunk rows using ORM queries and computes lexical token scores in Python. Procurement control/receiver paths use configured SQLAlchemy and scoped SQLite storage. Backup/inspection/encrypted recovery open database files and run integrity/relationship checks: these remain native file-input surfaces. Authentication/checksums are not a parser patch or a guarantee every key-authorized backup is benign. Intake's reviewed format allowlist does not declare a SQLite database format; that single route observation is not a global file-path guarantee.

Selected source blocks:

- [backend/nexus/db.py:444 / database](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/cf1ff882b316232a6066233a75f8246ba6114fcc/backend/nexus/db.py#L444)
- [backend/nexus/documents.py:95 / decode](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/cf1ff882b316232a6066233a75f8246ba6114fcc/backend/nexus/documents.py#L95)
- [backend/nexus/documents.py:119 / allowed_docs](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/cf1ff882b316232a6066233a75f8246ba6114fcc/backend/nexus/documents.py#L119)
- [backend/nexus/documents.py:125 / search_documents](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/cf1ff882b316232a6066233a75f8246ba6114fcc/backend/nexus/documents.py#L125)
- [backend/nexus/business_reference.py:114 / connect](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/cf1ff882b316232a6066233a75f8246ba6114fcc/backend/nexus/business_reference.py#L114)
- [backend/nexus/business_reference.py:126 / lookup](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/cf1ff882b316232a6066233a75f8246ba6114fcc/backend/nexus/business_reference.py#L126)
- [backend/nexus/business_reference.py:132 / admit](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/cf1ff882b316232a6066233a75f8246ba6114fcc/backend/nexus/business_reference.py#L132)
- [backend/nexus/backup.py:52 / sqlite_snapshot](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/cf1ff882b316232a6066233a75f8246ba6114fcc/backend/nexus/backup.py#L52)
- [backend/nexus/backup.py:122 / inspect_backup](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/cf1ff882b316232a6066233a75f8246ba6114fcc/backend/nexus/backup.py#L122)
- [backend/nexus/encrypted_backup.py:77 / authenticated_snapshot](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/cf1ff882b316232a6066233a75f8246ba6114fcc/backend/nexus/encrypted_backup.py#L77)
- [backend/nexus/encrypted_backup.py:119 / recover_encrypted_sqlite](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/cf1ff882b316232a6066233a75f8246ba6114fcc/backend/nexus/encrypted_backup.py#L119)
- [backend/nexus/operations.py:11 / maintenance](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/cf1ff882b316232a6066233a75f8246ba6114fcc/backend/nexus/operations.py#L11)
- [backend/nexus/ingestion.py:71 / decode](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/cf1ff882b316232a6066233a75f8246ba6114fcc/backend/nexus/ingestion.py#L71)

**Two final host diagnostic cases pass, 0 failures/errors/skips**, 2.47s pytest suite duration, not purchase latency/SLO. Host Python **3.14.8 / SQLite 3.50.4** differs from assessed image 3.46.1. Do not transfer these observations into the image as native coverage. Callbacks return SQLITE_OK for every operation and record only schema/function identifiers/counts, not SQL text, parameters, document content, paths or credentials. The [SQLite authorizer documentation](https://www.sqlite.org/c3ref/set_authorizer.html) defines compilation-time callbacks; counts are preparation authorization events, not statement executions, coverage of evaluated native internals or native changeset C APIs. Statement caching/reprepare can affect observations.

| Host case, including fixture setup/body/teardown | Connection openings | Authorizer events | Observed SQL function identifiers |
| --- | ---: | ---: | --- |
| Procurement/reopened reconciliation | 11 | 2253 | count, like, max |
| Owned backup inspection | 9 | 1144 | like, max |

Neither application bucket has the reviewed FTS virtual-table/prefix-named SQL indicators. The ordinary empty in-memory FTS5 positive control records one CREATE_VTABLE feature event; it is benign, not a malformed database or a vulnerability trigger. Function-name flags cover their stated names/prefixes, not every FTS/session/native function. Actual identifier lists are retained for qualified review.

The existing API/MockTransport procurement test executes its original authorized retrieval, independent approval, exact request, committed purchase/lost-response, reopen and authoritative GET reconciliation assertions. It records **one synthetic receiver purchase, one dispatch attempt, POST then GET** and matching started/unknown/reconciled audit. Requester setup uses direct fixture SQL and workers run synchronously in-process; no browser, OS-worker crash, real HTTPS network or external ERP is claimed. A second owned synthetic snapshot/inspection case passes checksums/integrity. It does not restore active state, test encrypted-key custody, malformed files or grant recovery/RPO/RTO acceptance. Cases overlap earlier fixtures, not unique business-operation totals.

## Failures, blocked check and preservation

[Validation](validation.json) retains initial/final as-run probes/JUnits. First preflight hit Windows error 1455 before pytest: **0 tests launched**, not a failed/skipped test. Bounded retry ran the business fixture but the observer assertion used audit instead of the model's audit_events table: **0 passes/1 failed/0 errors/skips**, one backup case unexecuted. Original business assertions had completed. The final probe derives model table names and passes both cases. Initial failure/unexecuted scope is preserved; no product fix is claimed. Existing TestClient deprecation warning remains, with no dependency upgrade.

[Blocked checks](blocked-checks.json): read-only Docker inspect failed because config and engine named-pipe access were denied. Image presence is **undetermined**, not absent. Exact-image path tracing remains **BLOCKED**; this is a client/OS permission failure, not automatic approval-review rejection. No daemon/context/config/credential/service changes or access bypass. Host launch recovered without system changes. APT candidate lookup remains NOT RUN; independent security/native applicability still pending.

Both executed fixture trees were removed after cleanup; reports/probes stay. Existing primary workspace/schema/state, credentials/settings/services and main branches are preserved; testing stays archived and other-project drafts local. Independent English–Arabic/reference/answer and full accessibility/external/production gates remain pending. Both images HOLD. No paid resource, merge, upgrade or deployment. Next release decision: qualified review and supported remediation, with authorized disposable exact-image/native investigation before any hold change. [Manifest](manifest.json) hashes each packet file except itself.
