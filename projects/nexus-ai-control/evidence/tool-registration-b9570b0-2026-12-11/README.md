# Procurement tool registration at dispatch — 11 December 2026

Assessed application **b9570b05651f92b33231c5969d42b7cf3a996cdc**, schema 12, console 0.16.2. Actual hosted checkout **af22dbf72f41d182135a34038a8f70ee99ad5d1f** shares tree **168ba6a95d0bfc7d3a67c06daeef0420033ce1aa** with the application. [CI 48744642538](https://github.com/shah-hussain-bangash/nexus-ai-control/actions/runs/48744642538) passed all eleven jobs. [Exact reports, skips and images](ci-completion.json) · [Two expected pre-fix failures and 128 focused passes](local-validation.json).

Submission already checked validated tool status/version. The old worker did not repeat that check after queueing. Two fixture-driven registration changes after independent approval each still produced one receiver operation and one synthetic purchase. The worker now locks/reads the current scoped registration at the persisted dispatch cutoff and requires validated status plus the immutable reviewed tool version. Existing current reviewer, requester, environment, grant, policy, fingerprint, destination and expiry checks remain. Revocation after the cutoff cannot undo an external effect. No public tool-management exploit or severity assessment is inferred from these fixture mutations.

Each of eleven dispatch-revalidation variants asserts zero actual receiver operations/purchases/transport calls, one blocked audit, no execution.started event, one claim attempt and empty verification. The new two cases pass in both Python suites and PostgreSQL, alongside all fifteen retained strict-receipt regressions. Existing normal execution, committed-effect/lost-response recovery, duplicate/conflicting keys and stale/competing-worker checks retain their separate scopes. No universal exactly-once or abrupt-crash acceptance.

Seven artifact ZIP hashes were independently recomputed and eleven job source-log identities checked. Full report counts overlap:

| Report | Passed | Skipped | Failure/error |
| --- | ---: | ---: | --- |
| backend-tests-3.12/test-results.xml | 2752 | 22 | 0/0 |
| backend-tests-3.14/test-results.xml | 2752 | 22 | 0/0 |
| postgresql-tests/postgresql-ci-results.xml | 2733 | 17 | 0/0 |
| postgresql-tests/postgresql-recovery-ci-results.xml | 24 | 0 | 0/0 |
| windows-local-tests/windows-local-results.xml | 22 | 1 | 0/0 |
| browser-tests/browser-results.xml | 27 | 0 | 0/0 |

Node 22/24 checks/builds, OPA, Compose and both image gates also passed. The duplicate push-triggered run was cancelled; this exact PR-triggered run was retained.

## Fresh image assessment

- **default:** `sha256:c2c95918e8746e892a32f3b89827b66f3efee2b06af7c9df8aaeea168842167e`; findings `{"High": 58, "Low": 12, "Medium": 68, "Negligible": 55}`. Separate config/manifest/repository fields, scan/SBOM hashes, tool/database versions and dates are in the receipt. These recorded build identifiers are not proof of an external registry deployment.
- **experimental:** `sha256:cb021c41f945f336afe24cad37937378f51d6fc7a240eb263c4fee6925e01b20`; findings `{"Low": 6, "Medium": 188}`. Separate config/manifest/repository fields, scan/SBOM hashes, tool/database versions and dates are in the receipt. These recorded build identifiers are not proof of an external registry deployment.

Both images were rebuilt and scanned for this changed source. Syft/Grype versions and the v6.1.10 database built 11 December are retained. [Raw scan delta](scan-delta.json) compares the older b676f65 evidence without relabelling it: the default adds one High Perl-source match; experimental adds nine Medium glibc-related matches and no longer reports one prior Rust advisory. Package name/version/type sets are unchanged. No same-image dual-database experiment proves the cause of every difference. No finding is suppressed, accepted or closed by this project.

[Fresh vendor status rows](new-row-vendor-status.json) retain five official-page dates/hashes: Debian lists the selected Trixie Perl source vulnerable; the three selected Ubuntu glibc advisories need evaluation; Rust CVE-2026-35371 is listed not affected. Scanner absence is not independent applicability acceptance. Perl-source mapping does not prove the affected module is in perl-base or reachable. [Read-only local availability checks](local-image-availability.json) found neither exact CI image: fresh local filesystem/module/alternatives/native-path checks were skipped. Initial restricted Docker access failed; using a task-only empty configuration reached the daemon without reading/changing existing credentials/settings. No substitute image was built or pulled. No supported drop-in upgrade or configured APT candidate was verified. The older GNU/Rust proposals and signed archive/publisher proof retain their b676f65/image scope, not automatic acceptance for these new images.

The current experimental image reports 66 selected native files matching installed RECORD and 39 encrypted synthetic recovery checks. These are bounded fresh measurements, not independent publisher authentication, exact compiler/header provenance, OS/CPython coverage, deployed restore/cutover or measured RPO/RTO.

[Explicit immutable-artifact correlation](immutable-artifact-rebinding.json) checks fresh current-image identities, paths, sizes and SHA256: all 66 selected native files match the prior wheel-byte packet, including 50 linked to its earlier expected-publisher verification and 16 index-only. Eight current catalog payloads match four earlier signed Ubuntu archives. The four prior input commits/hashes and original verification times are retained. This is a new byte-identity binding, not a new signature/revocation check, old scan transfer, whole-image authentication or compiler/header/build provenance. Independent acceptance remains pending.

## UI, operations and AI scope

Twenty-four freshly produced sanitized screenshots and eleven selected production-built UI checks bind this application source through the application receipt. Dependencies were reused, not cleanly reinstalled. Four selected images were visually inspected. The 390px native supplier select clips the final part of its collapsed displayed value in the inspected capture; this remains a narrow-layout review item, not a claim of complete usability acceptance. Actual screen-reader/device/RTL acceptance remains pending. [Two fresh bounded workload points](bounded-workload-summary.json) use mock purchases below the review threshold, in-process API/SQLite and a deliberate queue hold/drain; setup/auth/fault probes are outside timing. UI work overlapped the first point. Zero timed/sampling errors and cleanup passed; no causal scaling or safe capacity claim follows.

The exact-source hosted PostgreSQL recovery report separately passes its real small fixture restore/expected SQL-conflict rollback plus safety cases. Native Windows graceful shutdown and browser controlled worker replacement remain distinct from abrupt-crash or customer recovery. Historical actual-model outputs, protocol/review worksheets and qualified-label gaps keep their b676f65 scope; there are no new actual-model runs or quality scores. Independent English–Arabic review remains pending per user instruction.

**Both image paths HOLD.** Independent security/applicability/native review and supported remediation, qualified bilingual/accessibility review, and authorized customer/real IdP/managed-secret/cloud/representative operations/production acceptance remain pending. No primary schema/credentials/databases/settings/services changed; no merge, deployment or paid resource. Testing remains archived with its NEXUS-only update a labeled application draft. Cloud/MLOps and System Design drafts remain local. Synthetic local/hosted evidence is not production acceptance.
