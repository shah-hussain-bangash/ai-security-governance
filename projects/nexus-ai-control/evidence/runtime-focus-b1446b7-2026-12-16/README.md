# Runtime focus visibility and governed procurement — 16 December 2026

Assessed product **b1446b761433e6b5e4e0bcd75f51127e37aa7c4b**, full tree **dd1be9dd261075da40a6afb80a95bb00fbb5b287**, schema **12** / console **0.16.2**. Actual hosted checkout **9240d9787e22f91c4eb0df3aedffbb1fd0c3df34** has that exact tree. Later protocol/documentation commits preserve eight runtime subtrees and root build inputs; they are not another full-tree CI run. [Source and lock binding](source/binding.json) · [patch](source/change.patch) · [CI](ci-completion.json) · [local facts](local/reports.json) · [offline verifier](verify.py) · [hash manifest](manifest.json).

## Reproduced defect and bounded fix

The light runtime dialog's authored focus outline was rgb(117,233,252) against white: raw ratio **1.4172333771139518** for Close and Cancel at both 320 and 1440 CSS-pixel widths. Two supported-domain light cases failed. The initial broad probe also retained two dark unsupported-gradient guard failures: these are private measurement-domain failures, not two additional product defects or a dark contrast score. The narrowed light protocol did not change its threshold or light calculations.

The light runtime-dialog override now uses **#1d4ed8**, preserving the existing 3px outline and 4px offset. Close/Cancel raw ratio is **6.701618401398807** against white at both widths. Two permanent browser cases use keyboard sign-in/navigation/dialog opening/traversal, confirm focus-visible and Escape focus return, and assert zero run admissions/business calls. Exact precommit fixed bytes canonically match the committed source. Five focused browser regressions pass; frontend 219 tests and build pass. No schema, dependency, worker or dark-theme declaration change.

[W3C non-text contrast guidance](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) describes the 3:1 adjacent-colour criterion for authored state indicators; [focus-visible guidance](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html) explains visible keyboard focus. This test measures computed opaque sRGB outline against a composited plain adjacent ancestor surface, rejecting images/ancestor opacity/filter/blend. It does not assess every control, gradient/text contrast, forced colours, clipping/occlusion, focus area, spoken screen reader or whole WCAG/human acceptance. Dark gradient contrast remains unmeasured by this method.

## Exact hosted CI

[Run 49746730370](https://github.com/shah-hussain-bangash/nexus-ai-control/actions/runs/49746730370) has **11 successful jobs**, 11 agreeing source guards and seven artifact ZIP hashes verified at collection. Duplicate push 49746720064 was source-checked/cancelled and excluded. [Frontend summaries](frontend-summary.json) retain Node 22/24 each 219 passed, zero failed/cancelled/skipped/todo. Hosted JUnit keeps its original test names, warnings and skip reasons; suites overlap.

| Report | Passed | Failed | Errors | Skipped |
| --- | ---: | ---: | ---: | ---: |
| postgresql-tests/postgresql-ci-results.xml | 2749 | 0 | 0 | 17 |
| postgresql-tests/postgresql-recovery-ci-results.xml | 24 | 0 | 0 | 0 |
| backend-tests-3.12/test-results.xml | 2768 | 0 | 0 | 22 |
| browser-tests/browser-results.xml | 88 | 0 | 0 | 0 |
| backend-tests-3.14/test-results.xml | 2768 | 0 | 0 | 22 |
| windows-local-tests/windows-local-results.xml | 22 | 0 | 0 | 1 |

The two new focus cases are included in 88 hosted browser passes. The workflow, OPA, compose, Windows and image jobs retain their own scopes. The critical-only image gate passing is not a security adoption decision. Existing build chunk-size and installed TestClient deprecation warnings remain; no global warning-free claim.

## Current-source business, UI and operational replays

| Separate local report | Passed | Failed | Errors | Skipped |
| --- | ---: | ---: | ---: | ---: |
| broad-baseline | 0 | 4 | 0 | 0 |
| light-baseline | 0 | 2 | 0 | 0 |
| fixed-working | 5 | 0 | 0 | 0 |
| keyboard | 14 | 0 | 0 | 0 |
| stale-cancel | 4 | 0 | 0 | 0 |
| tls-recovery | 8 | 0 | 0 | 0 |
| encrypted-recovery | 3 | 0 | 0 | 0 |
| approved-burst | 2 | 0 | 0 | 0 |
| service-restart | 2 | 0 | 0 | 0 |
| unknown-restart | 1 | 0 | 0 | 0 |
| inflight-crash | 1 | 0 | 0 | 0 |

Baselines belong to prior 803f7fd; fixed-working uses verified exact precommit bytes; other rows are new b1446b7 executions. Counts overlap and must not be summed into unique accepted workflows. Previous 803f7fd keyboard/private-capture failures remain in their immutable historical packets, not rewritten or assigned a retrospective cause.

Fourteen production-built keyboard cases cover requester, independent workflow/purchase reviewer and operator at 320/1440 in both themes: rejection/cancellation, queued work, owner-only original-operation reconciliation and recovered evidence. Four additional deliberately stale GET-delivery cases exercise actual 409 STALE_VERSION → keyboard close → explicit refresh/review → 200 cancellation. Two owner sessions are one user; the workflow reviewer differs. Zero purchase attempts/effects, one pause and one cancellation audit remain asserted. Read-only stale delivery is an explicit schedule fixture, not measured natural incidence. Twelve selected [raw screenshots](screenshots/receipt.json) were viewed individually: eight workflow/recovered and four focus; other generated images are only hash-inventoried. Narrow review captures show scrolled controls, not all canonical fields simultaneously; recovered timelines continue below the frame.

TLS recovery has eight passes: two real owned-loopback HTTPS protocols and six separate stale-completion cases. Stored receiver rows, exact arguments/receipt, audit, duplicates and conflicting key reuse are asserted. One abrupt exact-owned-worker loss after receiver commit leaves executing; an unmodified replacement naturally observes the original 60s lease expiring, then authorized GET verifies the original receipt. This run waited **59.167s**, suite **64.045s**, actual receiver **POST 1 / GET 1**, one effect/claim, unchanged approval/hash/version and original audit IDs. Worker termination/cleanup exit 1 is intentional, not a failed pytest case. No clock/database/lease/auth/worker patch; private CA and process-local localhost resolver fixture are explicit. Receiver runs in the test parent, worker is an OS process; this is not power loss, multi-host/customer durability or universal exactly-once execution.

Separate recorded-unknown graceful launcher restart passes; two same-state verified/pending service-restart cases pass with held owned process identities, closed ports and no held survivors. Those use built-in business storage/stub UI and are not the TLS in-flight drill. Three quiesced encrypted-copy/reopen cases pass: approved queue, explicit restored-fixture reviewer revocation, and committed unknown. Receiver stays outside the backup; wrong keys/existing destinations fail safely. They are synchronous component/MockTransport cases, not off-host key custody, arbitrary old-snapshot cutover or RPO/RTO acceptance.

Two approved synthetic batches run **8 actions / 2 worker threads** and **16 / 4**. Actual stored purchases are 8 and 16, one intentional committed-lost-response per batch, then one GET; all verify with one claim/action and zero unexpected failures. Worker phases are **0.187916s / 0.630630s**; nearest-rank submission p95 is **17.718ms / 16.710ms**, decision p95 **15.350ms / 13.569ms**, reconciliation API **20.901ms / 34.172ms**. In-process API, serial submit/review, synchronous worker threads and MockTransport exclude human/login/setup/network/OS-worker/multi-host/arrival-rate/soak effects. These small descriptive samples are not capacity or tail-SLO evidence; a worker may claim no actions without proving fairness.

Fresh local clone --no-local at exact source, new venv/public-registry locked dependency installation, production build, schema-12 initialization and in-process governance smoke pass all eight command stages. This is not a fresh GitHub network clone. Generated credentials/stdout stay private. pip check passes; dated npm audit reports zero findings in its returned dependency scope, not universal vulnerability absence. All 14 production asset hashes match the new UI build. Fifteen exact disposable fixture/checkout/cache/AI-state roots were removed after evidence capture; earlier cleanup permission/policy invocation failures and later successful normal-shell cleanup are recorded without ACL/policy changes. No primary workspace/state/service change.

## Fresh images and vendor evidence — both HOLD

| Image path | New build receipt | Findings | Disposition |
| --- | --- | --- | --- |
| Default |`sha256:9e0113b476d24d5c80ece2a0054340062ee0509cded8d0ca1664d5ebefa3b5e7` |59 High / 68 Medium / 14 Low / 55 Negligible / 6 Unknown |HOLD, all OPEN |
| Experimental |`sha256:b9753a0da3f71893cbbf4ddbe49bf7f41567ac513fff9df939ce11bdbd380597` |190 Medium / 6 Low |HOLD, all OPEN |

Each image has 21 governed-image checks passed. [Full receipts](ci-completion.json) retain separate build receipt, SBOM config imageID and manifest digest; scan/SBOM hashes; Syft 1.57.2, Grype 0.122.1 and database v6.1.10 built **2026-12-16T06:19:50Z**, checksum **b652f900ed9d0be778d34dd788c8fbb4f0f4930feb44163492fee811181e3170**. Default scan **07:48:55Z**, experimental **07:49:25Z** on 16 December. Root Dockerfile and locked dependencies are source-bound. The experimental path is not the default or an adopted remediation.

[Vendor records](vendor/vendor-review.json) refresh 24 official Debian pages, joining all 59 High + 6 Unknown: **65 exact version strings listed vulnerable**, zero selected Trixie fixed-version rows. Ten explicit sourceVersion values, 55 binary-string-only comparisons and four source-name fallbacks retain provenance limits. Other-release fixes and no-dsa/postponed policy are not supported installed Trixie remediation or risk acceptance. [Image delta](image-delta.json) separately records default +5 match records and experimental +7/-1 relative to prior scans; database/build/source identities changed, so counts are not attributed to this CSS fix or accepted remediation. Runtime uid/capabilities/native facts are retained; compiler/header/library reachability and native build provenance remain unaccepted. No suppression, waiver, VEX or invented risk acceptance. No new local exact-image/APT availability probe was performed; older local image-absence checks remain dated historical observations.

The seven newly added experimental matches span two advisories. Official Ubuntu 26.04 rows for [Python 3.14 / CVE-2026-147483](https://ubuntu.com/security/CVE-2026-147483) and [glibc / CVE-2026-148716](https://ubuntu.com/security/CVE-2026-148716) remain at vendor evaluation pending. [Retained two-page review](vendor/experimental-added/review.json) binds raw hashes and the exact scan rows. This limited check covers the new matches,not all 190 Medium findings,and establishes neither unaffectedness nor supported installed remediation. Both paths remain HOLD/all OPEN.

## Bounded AI campaign — interrupted, not accepted

The unchanged six English–Arabic developer cases were frozen/pushed at **705f301d36653661078aa8a453e4b3cd1011dad9** before execution. [Attempt status](ai/attempt-status.json) preserves the interruption and file-integrity failures. Fixture report states six canned dispatches/35 passing controls, but one response hash fails; the fixture phase is **not accepted as intact evidence**. Actual capture has four request artifacts and three response/API artifact sets by filename, but zero valid complete current-source traces because output files contain NUL bytes; no actual final report, after-inventory or run receipt exists. File presence does not establish completed calls. The earlier provisional statement of three complete traces is withdrawn after byte validation.

No retries/resampling occurred. The model service, weights and settings were not changed. Current actual usage, HTTP/API latency, grounding, citation correctness, refusal and language scores are **NOT MEASURED**; no incomplete totals are extrapolated. Earlier 803f7fd actual-model results remain historical and are not reused as b1446b7 proof. Missing/deleted-source application controls are distinct from model refusal quality. [Independent reference/answer review](ai/pending-independent-review.json) remains PENDING BY USER DECISION, with null reviewer/labels/scores. The frozen protocol and all surviving/corrupt byte hashes remain inspectable; invalid JSON uses .invalid-bytes, not silently repaired output.

## Preservation and release gates

PR #115 →116 →118 ancestry is retained; separately based PR #119's canonical regression remains exact. The PostgreSQL dispatch-cutoff fix in 803f7fd remains unchanged: authenticated workspace write admission fences current eligibility through dispatch commit; connector invocation stays outside the transaction. Revocation before cutoff blocks; post-commit revocation cannot undo an authorized invocation. Same-workspace serialization trades concurrency for an explicit authority boundary; representative contention is unmeasured. Historical 803f7fd PostgreSQL baseline/fixed measurements remain separately sourced; current hosted PostgreSQL regression results are above. PR #118's historical successful run 47774681432 belongs to624c410 and is already recorded there, not proof for this source.

Preassembly read-only GitHub metadata confirms unchanged mains, open/unmerged older PRs, draft120/2 and archived testing. Recommend conditional supersession of115/116/118/119 only after maintainer preservation/scope review of the coherent candidate; none closed/merged/retargeted. Next decision is that review, not adoption/deployment. Both image holds; supported remediation/native applicability; complete intact model traces under a newly frozen protocol; independent bilingual labels/answers; human accessibility; representative operations/key custody/off-host recovery; authorized customer sandbox/real IdP/managed secrets/cloud/production acceptance remain open. NEXUS-only testing proposal stays in app docs because testing is archived; Cloud/MLOps and System Design drafts stay local. No primary schema upgrade, merge, paid resource or deployment. Synthetic local/hosted evidence is not production acceptance.
