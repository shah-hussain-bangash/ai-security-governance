# Published NEXUS procurement evidence — 10 December 2026

## Completed assessed-source CI

All 11 jobs in [run 48531402656](https://github.com/shah-hussain-bangash/nexus-ai-control/actions/runs/48531402656) completed successfully for application source `a93b255b2129d9588d2557cfd59d932798e9e5b1`, actual checkout `0bd26925b437d4bdc0ff662972e78bfc49499b1b`, shared tree `270cf27e211ed0f539d6e8119b0c85cc3259c170`. [Completion receipt with raw per-test skips](ci-completion.json) binds the newly downloaded/rehashed JUnit artifacts. Counts overlap across matrices and are not summed into unique coverage. Earlier pending statements below describe the pre-completion snapshot.

| Report | Passed | Skipped | Failures/errors |
| --- | --- | --- | --- |
| backend-tests-3.12/test-results.xml | 2731 | 22 | 0/0 |
| backend-tests-3.14/test-results.xml | 2731 | 22 | 0/0 |
| postgresql-tests/postgresql-ci-results.xml | 2712 | 17 | 0/0 |
| postgresql-tests/postgresql-recovery-ci-results.xml | 24 | 0 | 0/0 |
| windows-local-tests/windows-local-results.xml | 22 | 1 | 0/0 |
| browser-tests/browser-results.xml | 23 | 0 | 0/0 |

Both Node 22/24 jobs passed 219 frontend checks and the production build. Image jobs retain the source-specific findings below; passing their Critical-only gate is not risk acceptance. The later [case study/evidence-map correction](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/715f3b93f33a846103c9082b0a37f5bff544025e/docs/RELEASE_EVIDENCE_MAP_2026_12_10.md) is Markdown-only, checked locally and explicitly uses skip-ci. It does not claim a new tested application/image or whole-tree hosted pass for that documentation head. No merge or deployment.


[Candidate PR 120](https://github.com/shah-hussain-bangash/nexus-ai-control/pull/120) · [Latest-head run 48531402656](https://github.com/shah-hussain-bangash/nexus-ai-control/actions/runs/48531402656) · [Receipt](receipt.json).

Review head `a93b255b2129d9588d2557cfd59d932798e9e5b1`; actual CI checkout `0bd26925b437d4bdc0ff662972e78bfc49499b1b`; both share tree `270cf27e211ed0f539d6e8119b0c85cc3259c170`. Local and hosted full browser checks each passed 23/23 with zero failures/errors/skips. The local log retains a pytest cache-write warning. Application UI, dependencies and workflows are unchanged by the final browser synchronization fix. Earlier frontend 219/build and backend 2,722/31 results retain their distinct source scopes.

The earlier b076a15 hosted run's 22-pass/1-failure browser report remains in the NEXUS candidate history and repository evidence. The test yielded in `route.fetch()` before appending its held route; it now captures the route immediately, then fetches/fulfills the real API response after manual navigation. Existing assertions and deadlines remain. Superseded and duplicate workflow runs were cancelled to free runner slots; cancellations are not passes. Whole backend/PostgreSQL results remain pending at this record's preparation; see PR 120 for latest observed status.

## Image and dependency scope

The downloaded archives were hashed locally and matched GitHub's digest fields. Raw extracted SBOM/scan/native/recovery files are retained with byte hashes. These are new a93b255 scans, not older b076a15 or PR118 results applied to new source. Source revision, local image ID, configuration-image ID, manifest and repository digest identities are retained separately in each build record. No registry release is deployed.

| Image scope | Local identity | Findings |
| --- | --- | --- |
| candidate | `sha256:a66a3e5fc261602ad6a3381c5572a42c35b83e1f47583dffc7a04acd0b942bac` | {'Low': 6, 'Medium': 180} |
| default | `sha256:7d2a7d95b839611e0a15b789081a1a0e80073582d1821db75a82fae394b254b1` | {'High': 57, 'Low': 12, 'Medium': 68, 'Negligible': 55} |

Default remains the root Dockerfile. The experimental Ubuntu recipe remains HOLD. Both image gates passed their fail-on-Critical policy; current High and lower findings remain and are not risk accepted. Syft 1.57.2, Grype 0.122.1; database v6.1.10 built 2026-12-10T06:26:23Z, archive 802da4e27959be6148a6a74a39e21c20661cc05d83be2547617027b7164377ac. This date/feed is separate from older scans.

Experimental 24 runtime/native assertions, 21 governed-image assertions and 39 encrypted disposable SQLite recovery steps passed. Ten application pins match; 40 measured native files match installed RECORD entries. That consistency is not publisher authenticity or exact compiler/header provenance. Active database restore, PostgreSQL restore, operator RPO/RTO, customer systems and production cutover are not accepted by this drill.

Current experimental Expat 2.7.4-1ubuntu0.5 still has the Medium/not-fixed CVE-2025-66382 match. [Ubuntu](https://ubuntu.com/security/CVE-2025-66382), checked 10 December, lists 26.04 vulnerable/fix deferred. Existing intake controls do not establish a vendor patch or universal non-applicability. Two coreutils matches report inventory 9.5-1ubuntu2+0.0.0~ubuntu25 and vendor fix 9.7-3ubuntu2.1. Ubuntu lists the 26.04 fix for [sort key handling](https://ubuntu.com/security/CVE-2025-5278) and [uniq multibyte handling](https://ubuntu.com/security/CVE-2026-56391); installed-file/package applicability and supported remediation remain to be established. No package replacement, severity suppression or waiver occurred. Default High findings require current-scope technical review; earlier dispositions are not automatically reused.

## Coreutils source-package mapping follow-up

The [source-bound package facts](coreutils-mapping-review.json) show the `coreutils` 9.5-1ubuntu2+0.0.0~ubuntu25 record comes from source `coreutils-from` (architecture all). The same SBOM records `gnu-coreutils` 9.7-3ubuntu2.1, the fixed GNU version listed by the two Ubuntu advisories, plus `coreutils-from-uutils` 0.0.0~ubuntu25 and `rust-coreutils` 0.10.0-1ubuntu2~26.04.1. This makes a source-package mapping mismatch plausible; the earlier simple version comparison is insufficient.

[Ubuntu's provider documentation](https://ubuntu.com/server/docs/reference/other-tools/sudo-rs/) explains that provider packages choose implementations and some 26.04 commands still use GNU. Exact executable ownership/versions for sort/uniq and alternate GNU paths, plus independent matcher review, remain pending. The SBOM alone does not prove those file bytes or justify whole-image non-applicability. Both scanner rows are retained unchanged, without suppression or risk acceptance. Direct package-detail page fetches were unavailable; vendor CVE/provider documentation remained accessible. No package or image recipe was changed.

## Default High-finding inventory

The [current default-image row review](default-high-review.md) binds 57 High package/advisory matches across 21 package records and 16 CVE IDs to this source, image and feed. It includes four fresh Debian vendor checks, current Trixie/upstream fix distinctions and pending native applicability. Raw severities and rows remain unchanged; no independent acceptance is implied.

## Acceptance boundary

Adoption HOLD. Independent security/native provenance, original native failure cause, qualified bilingual reference review, actual assistive-technology/device checks and authorized customer identity/secrets/sandbox/cloud/production acceptance remain open. Earlier unnamed restricted checks remain unverified. Testing stays archived; its labeled draft is carried in NEXUS PR 120. Only NEXUS security evidence changes here; Cloud/MLOps and System Design drafts remain local and unchanged. No merge, primary upgrade, deployment, paid provisioning or changes to existing credentials/databases/settings/services. Local/hosted synthetic acceptance is not production acceptance.
