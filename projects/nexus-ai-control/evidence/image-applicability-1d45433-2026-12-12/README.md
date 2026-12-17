# Exact-image applicability facts — 12 December 2026

Assessed application **1d4543386d4da6818c2dd55799a99fab01c95cd4**, schema 12, console 0.16.2. [Source](https://github.com/shah-hussain-bangash/nexus-ai-control/tree/1d4543386d4da6818c2dd55799a99fab01c95cd4) · [draft PR120](https://github.com/shah-hussain-bangash/nexus-ai-control/pull/120) · [successful CI run 48935705744](https://github.com/shah-hussain-bangash/nexus-ai-control/actions/runs/48935705744).

All eleven jobs passed. Actual hosted checkout **5190326a37d619beea8ed6592749cc75c21dd597**, shared tree **1f02bac1a0eac443b64001c49292604125cc77cc**, equals the assessed application tree. Later documentation commits are not newly assessed whole images. [Complete CI, dependency, identity and skip receipt](ci-completion.json). Both image paths remain **HOLD**; a passing Critical-only scan gate is not risk acceptance.

## Completed change and bounded observations

The default image used to disappear after CI before native/filesystem facts could be collected locally. The pilot job now collects them before its existing image cleanup. The collector verifies the immutable image against the same SBOM, binds input and probe hashes, and only writes a receipt after owned-container cleanup. Thirteen new host-side input, image-identity, privacy, failure and cleanup controls pass. The probe uses no network and no credential/environment export, and withholds raw subprocess output. Application runtime, frontend, Dockerfile and source dependency definitions are unchanged from ce64528; mutable OS repositories can still change a rebuilt image.

[Exact default-image runtime artifact](pilot-image-evidence/runtime-applicability.json) · [review and bounds](runtime-facts-review.json). It records 21 package records covering all 58 current High matches, 274 selected hashed entries (250 unique resolved paths, including aliases) and 56 hashed libraries in a standalone startup-import profile. libc6 selection is truncated at 128; full path-list count/hash, file and byte limits remain explicit. SQLite 3.46.1 reports ENABLE_FTS5. Five selected setuid entries resolve to four targets; these utilities were not executed. UID/GID 10001, zero capability masks, NoNewPrivs 1 and Seccomp 2 describe the deliberately imposed CI probe, with network-none/read-only/tmpfs/resource restrictions. These are not image-inherent production guarantees.

Installed dpkg source-version strings corroborate all 58 earlier vendor comparison rows. [Correspondence](vendor-runtime-correspondence.json) · [immutable 12 December vendor binding](vendor-row-binding.json). That binding performs zero new vendor fetches; the independently recorded earlier retrieval date remains. Package/file/feature presence and startup maps do not prove API-input reachability, exploitability, effective native compiler/header inputs, VEX, or accepted risk. This is not a service request workload or complete filesystem inventory. No exploit payload or uncertain purchase was executed by this collector.

## Fresh image and vendor evidence

- **default**: build receipt `sha256:59216493d6fd37d3e065230cdab02ed5cccd1d0a48f026ccca892c9df31ea2c8`; config `sha256:fc766cc96929ed44785b9600bc5ea0a62255459e98a21d66017a7360c98c5bd0`; manifest `sha256:b490c04435ea241bb86b9dc6a95c7b3287a32c21b991a4c91a2b3dcfb7c9b29f`. Scan 2026-12-12T05:22:29.92064017Z; 58 High, 12 Low, 68 Medium, 55 Negligible.
- **experimental**: build receipt `sha256:152520b15f2a2a585676a8757c5ee4b772b6c0e418424936ecbb01d54ecc320c`; config `sha256:517c38169693705ef11b6c9132c001f8d0f2649c78f51ab1c344832f535b5845`; manifest `sha256:561f68e749a6be106d2170cf2544d974a8db9095a3ec7671b979c07381f7e3ea`. Scan 2026-12-12T05:22:58.991148966Z; 6 Low, 188 Medium.

Syft 1.57.2 and Grype 0.122.1; database v6.1.10 built **11 December 2026**, with checksum recorded per image. A 12 December scan does not imply a 12 December database. Raw scan and SBOM hashes are independently checked against each build receipt. Each image passed 21 governed checks; the experimental image also passed 39 encrypted-state synthetic recovery steps. Default and experimental images are distinct, and no candidate adoption or deployment occurred.

[Scan delta](scan-delta.json): default has no added, removed or changed match rows. Experimental GCC package versions changed from `16-20260322-1ubuntu1` to `16-20260322-1ubuntu1.1`: 18 old-version rows were replaced by 18 new-version rows, covering the same six advisory IDs across three packages. Totals remain 188 Medium / 6 Low; this is not 18 remediations.

[Six fresh official Ubuntu advisory reviews](experimental-gcc-vendor-review.json) · [three proposed discrepancy reviews](experimental-gcc-discrepancy-proposal.json). Ubuntu lists CVE-2026-102010 fixed at that new GCC version and [USN-9787-1](https://ubuntu.com/security/notices/USN-9787-1) lists it for Ubuntu 26.04. The current scan still reports its three package matches; five other advisory pages list Vulnerable. The three proposals remain OPEN: no suppression, accepted VEX, downgrade, waiver or finding closure. Binary/source version correspondence is not complete signed-archive or wheel build-input authentication, and no Ubuntu conclusion transfers to the Debian default image. Public records contain bounded factual extracts and source URLs/timestamps/hashes; unrelated vendor page content remains local.

[Immutable native/artifact rebinding](immutable-artifact-rebinding.json) links 66 newly measured selected files to prior wheel bytes: 50 to earlier expected-publisher verification, 16 index-only; eight catalog payloads to four earlier signed archives. Prior verification dates and trust limits remain. This binding does no new online cryptographic verification and does not recover effective compiler/header inputs. Independent review remains pending.

## Observed validation

| Hosted report | Passed | Skipped |
| --- | ---: | ---: |
| backend-tests-3.14/test-results.xml | 2765 | 22 |
| postgresql-tests/postgresql-ci-results.xml | 2746 | 17 |
| postgresql-tests/postgresql-recovery-ci-results.xml | 24 | 0 |
| backend-tests-3.12/test-results.xml | 2765 | 22 |
| windows-local-tests/windows-local-results.xml | 22 | 1 |
| browser-tests/browser-results.xml | 68 | 0 |

No reported test failures or errors. Both Node 22/24 jobs passed 219 tests; OPA, Compose and image jobs also passed. Suites overlap and must not be summed into unique scenarios. All six raw JUnit reports retain exact skip reasons. Seven downloaded artifact ZIP hashes were recomputed; all eleven job logs identify the exact hosted checkout/tree. [23 assertion groups](procurement-workflow-ci-map.json) map dispatch eligibility/fingerprint/policy/permission/expiry, revocation, rejection, changed payload, cancellation, restart, uncertain receipt reconciliation, duplicate/conflicting keys and competing/stale claims to passing named tests. These combine bounded fixtures; they are not one external customer acceptance or universal exactly-once guarantee.

[Local validation](local-validation.json): 18 controls (13 new plus five retained cleanup controls), four default five-step UI completion cases and two representative rejection cases pass on this source. Six deselected local rejection combinations are not skips; all eight are separately hosted within the 68 browser cases. Requester and independent workflow/business reviewer use the production-built UI and a separate natural OS worker. Read-only SQL asserts stored mock supplier/purchase effects and audit. Completion records one purchase attempt/result; rejected cases record no purchase attempt/result. No page errors. No production/customer receiver claim.

Fresh local production build passes; 14 assets equal ce64528 because frontend/lock inputs are unchanged. Existing large-chunk warning and one installed Starlette/httpx local-control deprecation warning are retained. No fresh local dependency install or local Node-unit rerun. Twenty completion and nine rejection captures are bound in application receipts. [Four selected visual reviews](ui-review-notes.json) were actually viewed, with viewport limits recorded. This is not manual review of all 29 or full keyboard/focus/contrast/screen-reader/device/RTL acceptance. Earlier keyboard/restart/contrast/setup/model/load/backup evidence keeps its own source and scope; it is not relabelled here.

## Outstanding gates and preservation

Both image adoption holds, qualified security/applicability and native-build provenance review, complete manual accessibility, actual customer sandbox/identity-provider/managed-secret/cloud/production acceptance remain open. The user's independent English–Arabic reference/answer review remains pending; no fresh actual-model run, bilingual labels or acceptance scores are invented. Fixture and historical model measurements remain separate. Testing repository stays archived, with proposed NEXUS-only update local to application docs. Cloud/MLOps and System Design drafts are untouched.

Primary workspace/schema/database, existing credentials/settings/services, mains and older PRs remain unchanged. Work uses existing draft PR120 and security PR2; no merge, paid resource or deployment. The next decision is qualified review of the 58 default High matches and three experimental scan/vendor discrepancies, then a supported remediation plan and rescan. This packet supplies review facts, not approval.

[Manifest](manifest.json) hashes every packet file except itself. Raw artifacts preserve bytes. Local probes/reports are sanitized as explicitly described in local-validation.json; screenshots contain disposable synthetic state. Collector source and changed files are bound to the immutable application revision, not later documentation heads.
