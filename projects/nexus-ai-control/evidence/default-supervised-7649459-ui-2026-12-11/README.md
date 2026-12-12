# Default supervised procurement through the production UI — 11 December 2026

Runtime source **76494590b6fcb68de83003d1f895b21a9e9e1c8a**, schema 12, console 0.16.2, observed from documentation checkout **5f4deda910c5bb4d54aee754ee90641b3b1938c1**. [Eight local outcomes](observed-facts.json) · [Source/asset/reproduction scope](validation.json) · [Verified probe](verified-probe.py) · [Raw final report](verified.xml) · [Existing source-bound CI/image reference](existing-release-binding.json).

## New observed coverage

Eight cases cover completion and pending-purchase cancellation at 390/1440px, light/dark themes. Each run is created through the actual supervised-procurement form with Procurement Atlas, SUP-DEMO-104, USD 12,500.00 and a synthetic purpose. The five default checkpoints are input validation, supplier lookup, independent workflow review, governed purchase and output. Separate requester/reviewer browser sessions use real local login/session/CSRF APIs.

The existing fixture starts a separate OS process with python -m nexus.worker. It advances naturally. The probe neither invokes worker functions nor admits fixtures through direct API calls, writes SQL, changes clocks or forces next_poll. SQL is read-only observation of the disposable control/business stores. It asserts the frozen workflow hash, distinct author/reviewer identities, correlated workflow-review actor, exact typed purchase payload and stored action/approval/step/audit records.

| Scenario, four width/theme combinations each | Stored outcome |
| --- | --- |
| Complete default workflow | Five completed checkpoints; one supplier result and one verified purchase result; two total mock calls, one purchase attempt; workflow and business approval by a reviewer distinct from requester; matched payload and started/verified audit |
| Cancel pending business approval | Supplier lookup already completed; one supplier result and one total call; no purchase result or purchase dispatch attempt; run/action/approval and remaining output cancelled; no purchase started/verified audit |

Supplier reads and purchases are counted separately. The cancellation case does not erase an already performed supplier lookup and is not described as zero total effects. These are actual MockBusiness calls/results, not an independent external receiver or customer purchase table. The normal UI path has no timeout-injection option; earlier API-admitted uncertain-cancellation cases retain their narrower scope. No new default-workflow lost-response, OS restart/crash, real IdP or external acceptance is claimed. Existing reference/TLS recovery tests keep separate scopes; no universal exactly-once guarantee.

## Observed passes and probe errors

The corrected probe passes **8/8 with zero failures/errors/skips**. Every case has no page errors and no final page horizontal overflow. Keyboard opening of the creation dialog is checked; full keyboard traversal/actual screen-reader/device/RTL acceptance remains pending.

The initial probe has eight repeated 30-second timeouts at the same exact get_by_label Workflow lookup, before run admission. A separate diagnostic exposes a native combobox whose accessible name is Workflow: the label lookup count is zero, role/name lookup count one. Semantic combobox/textbox selectors correct the probe, not the product. [Original probe](initial-probe.py), [initial raw report](initial_selector.xml) and [ARIA diagnostic](selector-diagnostic.txt) are retained. These are preparation failures, not eight product regressions or a source-code fix. The diagnostic itself passed once; it is not an additional business acceptance case.

## Production assets and screenshots

The initial probe followed a production UI build; the corrected rerun reused those same assets and existing dependencies. All 14 asset hashes match the existing 7649459 capture build. This is not a new clean installation. Thirty-six sanitized screenshots record creation, waiting/review checkpoints, purchase approval and final states. [Four selected visual reviews](ui-review-notes.json) describe exact viewport limits. Some modals/views are scrolled; lower steps/references are asserted through data, not claimed visible in each screenshot. No screenshot contains sign-in passwords or customer records.

Generated credentials and synthetic databases in three owned fixture directories were removed after checks, while probes/reports/screenshots remain. Existing credentials, databases, settings and services are preserved.

## Existing release and open gates

Runtime source is unchanged. No new hosted CI run, image build/scan, dependency/schema upgrade, model/load/backup run or capability was introduced. Existing run 48773652230 retains all 11 successful jobs and 60 hosted browser cases. The eight cases here are additional local evidence, not 68 hosted cases. The binding records the immutable current-source receipt; older source results are not relabelled.

Both images remain HOLD: default 58 High, experimental 188 Medium/6 Low in their existing source 7649459 scans. Image digests/config/manifest IDs, scanner/database versions/dates, native/vendor bindings and prior local lookup results retain their original scopes. No new local image availability/applicability check, supported fix, suppression, accepted disposition or finding closure. Independent security/native review and supported remediation remain required.

Independent English–Arabic reference/answer review stays pending per user instruction. Actual screen-reader/device/RTL, authorized customer sandbox/real IdP/managed-secret/cloud/representative operations/production acceptance remain pending. Next required release decision is independent security disposition/remediation. Both PRs remain drafts; older overlapping PRs remain open/unmerged. No main merge, primary upgrade, paid resource or deployment. Testing stays archived with its proposed NEXUS-only update in the application PR; Cloud/MLOps and System Design drafts remain local. Synthetic local acceptance is not production acceptance.
