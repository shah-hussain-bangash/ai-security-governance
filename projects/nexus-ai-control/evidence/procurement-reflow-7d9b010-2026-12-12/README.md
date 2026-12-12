# Procurement reflow candidate — 12 December 2026

Assessed application **7d9b010ccf1f366c03af475cf9291d08a00dfe60**, schema 12, console 0.16.2. [Source](https://github.com/shah-hussain-bangash/nexus-ai-control/tree/7d9b010ccf1f366c03af475cf9291d08a00dfe60) · [draft PR120](https://github.com/shah-hussain-bangash/nexus-ai-control/pull/120) · [all eleven CI jobs passed](https://github.com/shah-hussain-bangash/nexus-ai-control/actions/runs/48946709803). Actual hosted checkout **e226bd7d9f16a07a907b707f507bb01cfdc35dc3**, shared tree **8ee27cecc34df203710a6bf3d8c19bfbb3936122**, equal to the assessed application tree. Later documentation heads are not newly assessed whole images. Both images remain **HOLD**.

## Completed fixes

At 320 CSS px, the supplier-condition checkbox inherited text-input width/min-height and native margins: its host was 244px wide plus 4px left margin in a 244px form. It now has scoped native-checkbox sizing/margins, preserving its accessible label and controlled state. Four new 320/390px light/dark browser cases check Space toggling, conditional-field visibility, form/document reflow and Escape/focus return, with zero run admissions or business calls.

The complete 320px workflow then exposed purchase-review overflow: dialog client width 280px versus scroll width 310px. Approval buttons now wrap and the narrow grid can shrink with minmax(0,1fr). Existing rejection tests extend to 320/390/1440px in both themes and assert applicable creation/workflow/business dialog widths. Four new 320px combinations bring default rejection cases to 12. No action policy, payload, permission, API, schema or backend runtime change. [Five changed source files and unchanged prior inputs](source-and-prior-scope-binding.json).

## Current observed validation

| Hosted raw report | Passed | Skipped |
| --- | ---: | ---: |
| windows-local-tests/windows-local-results.xml | 22 | 1 |
| backend-tests-3.12/test-results.xml | 2765 | 22 |
| browser-tests/browser-results.xml | 76 | 0 |
| backend-tests-3.14/test-results.xml | 2765 | 22 |
| postgresql-tests/postgresql-ci-results.xml | 2746 | 17 |
| postgresql-tests/postgresql-recovery-ci-results.xml | 24 | 0 |

No final CI test failures/errors. Node 22/24 each passed 219 tests; OPA/Compose/both image jobs also passed. [CI/source/dependency/image receipt](ci-completion.json) retains six raw JUnits and exact skip reasons; all seven downloaded artifact ZIP digests were recomputed and all eleven job source identities verified. [24 assertion groups](procurement-workflow-ci-map.json) map passing cases to current reviewed assertions. Suites overlap and are not unique operation totals.

[Local validation](local-validation.json): four checkbox controls, two complete 320px three-dialog keyboard/AX/reflow journeys, four 390/1440px default completions and four 320px rejection cases pass: **14 cases, zero final failures/errors/skips**. Workflows use separate requester/reviewer sessions, a natural separate OS worker, read-only SQL and actual stored MockBusiness effects/audit. Completed cases record one supplier and one purchase result, two calls and one purchase attempt; rejected cases preserve supplier lookup and no purchase attempt/result. Checkbox controls admit no runs. No forced clocks/poll changes, direct admission API fixture or worker-function calls in these UI journeys.

The two complete 320px cases record six dialog layout observations, 288 Tab/Shift+Tab observations, 28 selected Chromium AX role/name matches and 14 Tab-only native date/time focus samples with empty schedule values. Native focus styles were not changed. One selected year subfield highlight/cyan focus sample is visibly retained; this is not complete native focus, actual browser zoom, real device, screen-reader or full contrast/accessibility acceptance. Scoped computed-contrast cases in the current 76-case CI suite retain their exact source/method and do not grant universal contrast acceptance.

All 14 locally built production assets are newly hashed; they differ from 1d45433. Existing dependencies reused, with no fresh install. The existing >500kB build-chunk warning and test-environment deprecation observations remain scoped. Source-built CI images and local UI builds are separate artifacts; no byte-identical image-rendered screenshot claim. Fifty-eight current sanitized captures have four application receipts; [six selected final visual reviews and two historical reviews](ui-review-notes.json) record viewport limits, not manual review of all captures.

## Failure and supersession record

Ten local reports/probes are retained under local/. Five failed preparation/control reports: original 320px checkbox overflow; diagnostic reproduction of that same issue; focused before-fix checkbox regression; intermediate exact-label locator mistake after the checkbox fix; intermediate complete journey exposing approval-dialog overflow. One passing four-case checkbox precursor is separate. Failed stop-after-first-failure combinations remain unexecuted, not skipped; they are not added to final passes or unique coverage. The conditional allowlist includes help text in its accessible name; the test-only follow-up uses its label prefix. Product source fixes and this locator correction are separately committed and preserved.

Superseded c511f7a PR/push runs 48946332650/48946327572 and final-source duplicate push 48946706650 were cancelled; no full-pass conclusion is inferred from them. The retained final PR run is 48946709803. Existing PR 115/116/118 hardening ancestry and the exact separately based PR 119 guard/test port remain preserved; older PRs stay open/unmerged pending review.

## Fresh image and scanner reconciliation

- **default**: build receipt `sha256:5eeddc63f2a15b694a0a40e1728de9e2075bb07dcf92859190b766ddb7840a67`; config `sha256:f10fda5b61d4f5a8a37352861dc08c348ceb20e685b440406b3c0af04a9eb9c2`; manifest `sha256:9b1d5e0b15a208d79adc2e6b102c73f301aa1cfe5a6ea3be6a84344d78ed5959`. Scan 2026-12-12T07:25:59.010889068Z; 58 High, 12 Low, 68 Medium, 55 Negligible.
- **experimental**: build receipt `sha256:2021ffd02f05d949ba24c706b5ed35a599d61a82658b42cbd50ee1f7354aa2c9`; config `sha256:41674bb02984d9c51c031dcdd8045d5a39454c9ddbeefc0c47ba6bb31edb198b`; manifest `sha256:f002cf44317ffc5915d0887d3d5f66867fb3855296eb587809eff3a39e1da583`. Scan 2026-12-12T07:27:10.716760992Z; 6 Low, 187 Medium.

Syft 1.57.2, Grype 0.122.1, database v6.1.10 built **2026-12-12T06:22:59Z**, archive checksum **2d4bbda8d937495a62940a73ccc7a7f960424fa2067ca081289f533424c5fddf**. Each image passed 21 governed checks; experimental encrypted synthetic recovery passed 39 steps. Passing a Critical-only scan gate is not adoption/risk acceptance. Raw scan/SBOM hashes bind the new source and image; older scans are not carried forward as new proof.

[Raw scan delta](scan-delta.json) versus source 1d45433: default match rows unchanged. Experimental package identity list is unchanged; new scanner database coincides with two removed tar matches and one added perl-base match, yielding 187 Medium/6 Low rather than 188/6. This is changed scan matching, not binary remediation by the UI patch or a project finding closure. [Fresh official vendor rows](scanner-delta-vendor-review.json) confirm Ubuntu 26.04 tar fixes at 1.35+dfsg-4ubuntu0.5, matching the already-recorded source-version string, and perl Vulnerable for CVE-2026-148636. That added Perl row is Medium in Grype while the vendor CVSS3 base score is 7.5; both observations are retained. Presence of the affected Perl module/API path and actual applicability remain unmeasured. No downgrade, suppression, waiver or accepted VEX/risk.

[Three GCC proposals rebound to current raw matches](gcc-discrepancy-current-binding.json) retain earlier dated vendor observations and binary/source/compiler/header limitations; the updated scanner still reports those three CVE-2026-102010 matches. No new GCC vendor query or accepted discrepancy disposition. Official fixed-version strings do not authenticate effective native build inputs or transfer Ubuntu conclusions to the Debian default image.

[Fresh default-image facts](pilot-image-evidence/runtime-applicability.json) and [bounded review](runtime-facts-review.json) record 21 package/source records covering 58 High rows, 274 selected hashed entries/250 unique resolved paths and 56 hashed startup-import libraries. libc6 selection is capped 128; full path-list hash/count and byte bounds remain. SQLite FTS5, file modes, loaded paths and imposed UID/capability/NoNewPrivs/Seccomp probe context are facts, not API-input reachability, exploitability, deployment posture or native compile/header proof. [Installed source-version correspondence](vendor-runtime-correspondence.json) corroborates earlier 12December vendor comparison strings; [vendor row binding](vendor-row-binding.json) retains original retrieval dates and performs no new default-vendor/APT query.

[Fresh selected native/payload byte correlation](immutable-artifact-rebinding.json) binds 66 experimental files to prior wheel bytes (50 linked to earlier expected-publisher verification, 16 index-only) and 8 catalog payloads to four earlier signed archives. Original cryptographic dates/trust limits remain; no new online signature/revocation verification or complete compiler/header/source-to-binary provenance.

## Remaining gates and preservation

Both images HOLD: default 58 High and experimental 187 Medium/6 Low remain unresolved release evidence. Qualified security/native applicability and supported remediation, independent English–Arabic reference/answer review, actual manual accessibility/zoom/device/screen-reader, customer sandbox/real IdP/managed-secret/cloud/production acceptance remain pending. Earlier six actual AI outputs, three encrypted-copy purchase cases and bounded approved-action bursts were measured at 1d45433; [backend/build byte compatibility](source-and-prior-scope-binding.json) is not a new execution, performance or whole-candidate acceptance claim. No new model/load/recovery/backup run is counted here.

Primary installation/schema/database, existing credentials/settings/services and mains remain unchanged. Ten checked task-owned fixture trees were removed after fixture cleanup; probes/reports stay. Testing remains archived with the NEXUS-only proposal in application docs. Cloud/MLOps and System Design drafts stay local. No merge, paid resource or deployment. Synthetic local acceptance is not production acceptance, nor universal exactly-once execution. Next decision: qualified review of the coherent candidate and supported security remediation before adoption. [Manifest](manifest.json) hashes every packet file except itself.
