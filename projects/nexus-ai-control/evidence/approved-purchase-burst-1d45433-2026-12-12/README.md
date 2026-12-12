# Independently approved purchase bursts — 12 December 2026

Assessed application **1d4543386d4da6818c2dd55799a99fab01c95cd4**, schema 12, console 0.16.2; documentation checkout **aab527cce3b9a69e27b5b1999d7b862c7b413092**. [Final probe](verified-probe.py) · [sanitized final JUnit](verified.xml) · [observed metrics/signals](observed-facts.json) · [source/report scope](validation.json).

Two final cases pass, **zero failures/errors/skips**, with one existing installed Starlette/httpx deprecation warning. Eight USD 12,500 purchases use two worker threads; sixteen use four. All 24 final purchases have authenticated admission, policy-required independent approval and exact stored synthetic receiver arguments/receipt/audit checks. This extends the older below-approval-threshold workload scope. It is an approved-action component burst, not full five-step UI/business workflow load acceptance.

## Observations

Each batch starts with independent approvals complete, zero pending approvals and zero receiver purchases. Worker threads start together; observed claims are 4/4 for two threads and 4/3/5/4 for four. Every action has one claim attempt and one POST; one POST per batch commits and loses its response. The worker phase ends with 7/15 verified and one outcome_unknown, while the receiver already stores 8/16 exact purchases. Three idle worker calls do not resend. Authoritative reconciliation performs one GET, produces a matching receipt and brings verified counts to 8/16 without another purchase. Per-action approval/start/verified or unknown/reconciled audit sequences and exact receipt/external-reference correspondence are checked.

Authenticated runtime-operation signals match persisted states before dispatch, during uncertainty and after lookup. **recent_execution_failures stays zero while an action is uncertain.** Zero failure counts, zero expired claims or API readiness alone therefore do not establish healthy completion, worker liveness or remote effect absence. No distributed heartbeat, alert delivery or accepted SLO is inferred. The runbook is updated with this distinction and claim-attempt versus external-call semantics.

## Measured local limits

| Actions / worker threads | Serial submit/review phase s | Approved queue worker phase s | Consumed actions / worker-phase s | Unknown reconcile API ms |
| --- | ---: | ---: | ---: | ---: |
| 8 / 2 | 0.419734 | 0.290147 | 27.572 | 39.39 |
| 16 / 4 | 1.111038 | 0.658461 | 24.299 | 42.872 |

Worker-phase consumption includes the one unknown outcome; it is not final verified throughput. Reconciliation is excluded from that phase and measured separately. Serial phase includes list retrieval and one rejected self-review; per-endpoint submit/decision timings are separately retained. Login/setup and human think time are excluded. p95 uses nearest rank on 8/16 samples and equals their maximum; this is not statistically supported tail-latency/SLO evidence. No CPU/RSS, network/TLS, OS worker/process, multi-host, concurrent user arrival, sustained rate, soak or overload behavior is measured. Four threads were slower per consumed action in this single observation; do not infer a scaling rule or safe capacity. The host is not isolated and no resource-sizing claim is made.

Receiver HTTPBusiness uses MockTransport into a separately persisted synthetic ASGI gateway; real HTTP transport is forbidden by the source-bound fixture. HTTPS-shaped URLs are not actual network/TLS evidence. The approved requests are distinct synthetic purchases, not real money or customer effects. No universal exactly-once guarantee. Existing standalone source 1d45433 CI and earlier network/restart/encrypted recovery evidence retain original source and scope.

## Initial preparation retained

[Initial report](initial.xml)/[probe](initial-probe.py): 0 passed, 1 failed, 0 errors/skips. It assumed the approvals list contained exactly one row; the endpoint intentionally includes approved history. During the second admission this assertion stopped the 8/2 case before worker dispatch; 16/4 was unexecuted, not skipped. Final probe selects the exact admitted action ID with pending status. This is a probe correction, no product fix. Preparatory and final results are separate, not a best-of performance sample or three completed benchmarks. No post-result tuning of batch size or worker count.

Both task-owned fixture trees were removed after API/worker/receiver cleanup. Reports/probes remain, with local host/path and memory-address substitutions plus exact raw/sanitized hashes. Explicit synthetic Settings are used; no primary .env/database/settings or real credentials are loaded. Test-only demo credentials in probe source are not operator credentials. Existing test environment is reused, without dependency installation, API listener or service restart.

## Release gates

No runtime/schema/dependency change, new build, hosted CI, image/native/model assessment, customer/production load acceptance, accepted capacity/SLO, suppression or risk waiver. Existing run 48935705744 remains eleven successful jobs with 68 hosted browser cases; these two local cases do not increase hosted totals. Both images HOLD: default 58 High, experimental 188 Medium/6 Low, with three experimental vendor discrepancies still proposals. Independent security/native, English–Arabic reference/answer review, full accessibility and authorized real IdP/customer/managed-secret/cloud/production acceptance remain pending.

Application PR120 and security PR2 remain drafts. Mains, primary installation/schema/database, existing credentials/settings/services are preserved; no merge, deployment or paid resource. Testing stays archived with its NEXUS-only proposal in application docs; Cloud/MLOps and System Design drafts remain local. Next operational decision: qualified review and an authorized representative workload/environment before selecting capacity, worker count or SLOs. Local synthetic observations are not production acceptance. [Manifest](manifest.json) hashes all packet files except itself.
