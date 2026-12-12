# Native agent selection — coherent procurement candidate

Assessed application **cf1ff882b316232a6066233a75f8246ba6114fcc**, schema 12/console 0.16.2. [Source](https://github.com/shah-hussain-bangash/nexus-ai-control/tree/cf1ff882b316232a6066233a75f8246ba6114fcc) · [draft PR120](https://github.com/shah-hussain-bangash/nexus-ai-control/pull/120) · [all eleven CI jobs passed](https://github.com/shah-hussain-bangash/nexus-ai-control/actions/runs/48953173575). Actual hosted checkout **081c8d89ff3374911e0c7f1cf5be3c84b3cde5ac**, shared tree **42bd4d1a543583d4926ba343cee977da43d184cc**, equal to assessed source. Later documentation heads are not newly tested images. Both image paths HOLD.

## Reproduced cause and bounded fix

The previous agent-default effect depended on agent and reapplied the default whenever its value was empty. Native Home produced trusted input/change events selecting Select agent; the app then selected the first active agent without another native change. An identical standalone select with the same options/order retained empty. Across two themes/four settled Home cycles per theme, all 8 application observations reset before the fix; all 8 standalone controls stayed empty. On the fixed source, all 8 application observations stay empty too. Capture-only listeners/focus/value snapshots and separate control are retained in local diagnostic reports, not a universal native-picker/accessibility proof.

The default now applies once after active agents become available within the mounted execution workspace. Existing nonempty choice is preserved. Deliberate later clearing stays empty and existing disabled-submit/required validation remains. Four new 320/1440 light/dark browser regressions check initial default, Home/ArrowDown/End/ArrowUp behavior, empty-choice required validity, disabled submit and zero admissions/business calls. [Source patch](source-change.patch) · [two changed files/prior input boundaries](source-and-prior-scope-binding.json) · [UI finding disposition](keyboard-finding-disposition.json).

Only one frontend component and one browser-test file changed from 7d9b010. Backend runtime, API/policy/approval logic, schema, dependencies, Dockerfile, setup/build/workflow/infra inputs remain unchanged. Existing 115/116/118 ancestry and exact separate 119 reviewer guard/test port are preserved; recommend superseding overlaps after review, not merging now.

## Current source observed checks

| Hosted raw report | Passed | Skipped |
| --- | ---: | ---: |
| backend-tests-3.14/test-results.xml | 2765 | 22 |
| postgresql-tests/postgresql-ci-results.xml | 2746 | 17 |
| postgresql-tests/postgresql-recovery-ci-results.xml | 24 | 0 |
| browser-tests/browser-results.xml | 80 | 0 |
| backend-tests-3.12/test-results.xml | 2765 | 22 |
| windows-local-tests/windows-local-results.xml | 22 | 1 |

Zero final hosted failures/errors. Node 22/24 each 219 passes; OPA/Compose/both image jobs pass. Seven downloaded artifact ZIP hashes recomputed, all eleven job source identities checked, six raw JUnits/exact skip reasons retained. [CI/source/dependency/image receipt](ci-completion.json) · [25 passing assertion groups](procurement-workflow-ci-map.json). Suites overlap, not unique operation totals. Receiver lost-response/idempotency/conflict/status and competing/stale-worker groups retain separate reference, loopback TLS, SQL concurrency and controlled-replacement scopes; no universal exactly-once or production acceptance.

[Local validation](local-validation.json): **16 final passes**, zero failures/errors/skips, explicitly four control regressions, two diagnostic measurements, six Home/Arrow rejection/cancellation routes and four Home/Arrow completions. All final runs share the new 14-asset receipt; no fresh local dependency install. The production build uses frontend inputs equal to final source, observed before its commit; hosted builds are separate artifacts. Existing >500kB chunk warning remains. Local Node 219-pass raw log is retained.

The ten business UI routes start at keyboard requester/reviewer sign-in/navigation and use natural separate OS workers/read-only SQL. Completed 320/1440 light/dark routes verify five completed checkpoints, independent reviewer, exact synthetic USD 12500.00 payload, one supplier result, one purchase attempt/result, two stored MockBusiness calls and matching audit. Stop routes verify one supplier call/result and zero purchase attempts/results: workflow rejection admits no purchase; exact-purchase rejection records rejected action/approval; pending cancellation records cancelled action/approval/output and requester cancel audit. No API fixture admission, direct SQL writes, forced clocks/poll intervals or worker-function calls in those routes. MockBusiness is not an independent external receiver. Pre-dispatch cancellation cannot establish undo of dispatched/uncertain effects.

Twenty selected current-source/asset-bound captures have one application receipt; [fifteen selected visual reviews](ui-review-notes.json) retain scroll/viewport and prior-notice limits. Five published views were not manually reviewed. Images are from the local production build, not rendered CI image bytes. All old captures keep original receipts. Full human keyboard, native picker, actual zoom/device, complete focus/contrast, screen-reader reading order/spoken announcements and independent accessibility acceptance stay pending; targeted automated UI finding implementation is not acceptance of those gates.

## Failure/provenance record

Eight local reports/probes are retained. Before-source diagnostic cases pass as measurements and expose the reset. Before-fix targeted regression fails 1 with 3 combinations unexecuted. First fixed-source probe passes native selection but incorrectly tries to Tab to the already-disabled submit button; it fails 1 with 3 unexecuted. Final test checks disabled/required state directly and passes 4. Unexecuted combinations are not skips and preparations are not added to final totals. Earlier native type-ahead evidence remains at 7d9b010 with its actual failure/pass scope. The diagnostic imports a frozen helper module included alongside its probes; event listeners only observe synthetic select input after sign-in.

Final source commits 299c178 (component fix/test) and cf1ff88 (test-only disabled-button correction) are preserved. Only final source was pushed for assessment; PR run 48953173575 is retained and duplicate push 48953169399 was cancelled, not a full pass. Eight task fixture trees were removed after API/worker cleanup; reports/probes remain.

PR 118 already records its later historical CI success. [All eleven historical job conclusions were rechecked](historical-pr118-review.json); its recorded checkout/tree/counts retain their original source and are not new log parsing or evidence for this candidate. No PR 118 body change was needed.

## Fresh images and unresolved adoption hold

- **default**: build receipt `sha256:35a92ff83c4bff0907aae2bd2861cbf21abbc2ddb9944e3c25756ebfc63c46b9`; config `sha256:ed4c6eeb03d7c5b6b870aea038f98b950311dc341e49577b5c0f9f1bf140b507`; manifest `sha256:534a48df15dee92248b2bff37c23836ade2feff25953d24177cf1b309e86f807`. Scan 2026-12-12T08:38:52.232796138Z; 58 High, 12 Low, 68 Medium, 55 Negligible.
- **experimental**: build receipt `sha256:ecf37a8d53d3d63ff87a328e38500d8a95c409cd5fe7dce0ac5502c7c632aef3`; config `sha256:43835abdb4b4dde7c38d7af30e20dff87756e1f318a4e75c58bcb757b6aff658`; manifest `sha256:08dac8c6849e0e8a70e2591e6b200ba6da33558ce92508f1d3a26dcaa7e02af3`. Scan 2026-12-12T08:38:44.660757177Z; 6 Low, 187 Medium.

Syft 1.57.2, Grype 0.122.1, DB v6.1.10 built **2026-12-12T06:22:59Z**, archive checksum **2d4bbda8d937495a62940a73ccc7a7f960424fa2067ca081289f533424c5fddf**. Each image passes 21 governed checks; experimental encrypted synthetic recovery passes 39 steps. Critical-only scan success is not risk/adoption acceptance. New source/scan/SBOM/config/manifest identities are retained; no older scan carried forward as proof.

[Raw scan delta](scan-delta.json) versus 7d9b010 has zero added/removed/changed match rows and unchanged package identity catalogues in both image paths. New exact-image [runtime facts](runtime-facts-review.json) cover 21 package/source records/58 High rows, 274 selected entries/250 unique paths and 56 startup-library hashes with libc6 capped 128. Installed dpkg source metadata corroborates earlier dated vendor strings, not effective native compiler/header inputs, API reachability or deployment posture. Imposed UID/capability/NoNewPrivs/Seccomp probe context is not production security acceptance.

[Vendor-context binding](vendor-context-binding.json) retains the earlier tar/Perl/GCC retrieval dates and response hashes, with 0 new vendor queries. Perl raw Medium/vendor CVSS 7.5 and actual affected-path applicability remain unresolved; three GCC raw matches/discrepancy proposals remain OPEN/unaccepted. The default 58 High rows bind the earlier dated 17-advisory vendor matrix; no fresh APT candidate query or risk waiver. [Native/payload correlation](immutable-artifact-rebinding.json) binds 66 current files to prior wheel bytes (50 earlier expected-publisher/16 index-only) and 8 payloads to four earlier signed archives. Original cryptographic dates/trust limits remain; no new online signature/revocation verification or complete compiler/header/source-to-binary provenance.

## Remaining gates and preservation

Both images HOLD. Qualified security/native applicability and supported remediation; independent English–Arabic reference/answer review; full manual accessibility; and authorized customer sandbox/real IdP/managed-secret/cloud/production acceptance remain pending. Earlier six actual AI outputs, three local encrypted-copy purchase cases and bounded approved bursts retain source 1d45433/date/environment. Backend byte identity is not a rerun, new latency/capacity or whole-candidate acceptance. Current CI's fresh PostgreSQL/image recovery has its own bounded scope; no new actual model, approved-burst, local backup/restore or primary upgrade is counted.

The 216-function catalogue remains design scope. Mains and primary installation/schema/state/credentials/settings/services are preserved. Testing remains archived; the NEXUS-only proposal stays in app docs. Other-project drafts remain local. No merge, paid resource or deployment. Synthetic observations are not production acceptance. Next release decision: qualified candidate review and supported image remediation before adoption. [Manifest](manifest.json) hashes every packet file except itself.
