# Reconciliation can hold new request admission: measured local trade-off

Assessed product **389e63ae15800f92ec19ced5c36a725ebc5514cb**, schema **12** / console **0.16.2**. This supplement changes no runtime code, dependency, image or acceptance decision. The [core candidate evidence](../dispatch-envelope-389e63a-2026-12-16/README.md), image holds and CI retain their exact original scope; no rebuild, rescan or new full-suite CI is claimed here.

Protocol frozen and published at **5032e3177e365a8d1a46473a947237e1d40a37b5** before execution. [Protocol and source bindings](protocol/protocol.json) · [Raw report](results.xml) · [Measurements](run.json) · [Selected stored rows](selected-synthetic-rows.json) · [Runtime](environment.json) · [Cleanup](cleanup.json).

Two cases passed, zero failures/errors/skips, with one existing TestClient/httpx deprecation warning. Each first commits one synthetic purchase, loses its response and leaves the local action unknown. An event gate holds the next authoritative lookup; a concurrent authenticated request reaches the organization UPDATE and stays pending for the 250 ms observation. A read-only API returns the original unknown status during that hold. Releasing the gate lets admission resume. The unavailable case returns 503, leaves the original unknown, and recovers through one explicit later GET. Neither case replays the purchase.

| Controlled lookup outcome | Lookup held (ms) | Admission SQL (ms) | Submit API (ms) | Read API during hold (ms) |
| --- | ---: | ---: | ---: | ---: |
| Matching receipt | 271.874 | 318.843 | 333.618 | 9.057 |
| Injected unavailable | 270.156 | 316.765 | 332.367 | 9.410 |

These are one schedule per outcome on SQLite **3.50.4**, WAL mode, Python **3.14.8**, in-process TestClients and HTTPBusiness MockTransport. The event gate creates the wait; it is not observed remote receiver latency or real socket-timeout enforcement. SQL/API timers have different boundaries and include local scheduling/locking overhead. Values are not percentiles, a maximum supported load, fairness proof, PostgreSQL/multi-host results, an SLO or production acceptance. The existing SQLite write wait setting is not validated by this short schedule. Serial login/setup/review and the first purchase are outside these timers.

Final persisted rows in each case show exactly one receiver operation/purchase, matching original arguments and receipt, one original execution claim, approved independent reviewer, and one each execution.started/outcome_unknown/reconciled audit event. The follower is awaiting independent approval with zero claims and zero receiver effects. Intermediate observations/order and expected HTTP 503 are asserted by the frozen test; final snapshots alone cannot establish them. There is no universal exactly-once claim.

The documented trade-off is confirmed: reconciliation performs its remote lookup inside the authenticated write transaction, holding new request admission. No lock/authorization change is proposed here. Moving that lookup outside the transaction would require fresh identity/context/state revalidation and concurrent reconciliation/revocation tests; weakening dispatch authorization ordering is not an acceptable shortcut. Representative contention/capacity acceptance remains pending.

Run `python -B verify.py --application-checkout <matching-checkout>` for offline hash, frozen Git/source, XML/JSON and selected-row consistency checks. This invokes no API, worker, database, network, scan or model. The manifest is unsigned and does not establish independent provenance or trust. Only selected synthetic rows are public, never full databases, sessions or credentials; the ten disposable fixture files were removed from their exact owned task root.

All **14 release gates remain unaccepted**. Both images remain **HOLD**, all findings **OPEN**, independent English–Arabic/reference/answer review remains **PENDING BY USER DECISION**. No reviewer assigned/contacted, primary upgrade, merge, paid resource or deployment. Testing stays archived; unrelated drafts stay local. Synthetic local checks are not production acceptance.
