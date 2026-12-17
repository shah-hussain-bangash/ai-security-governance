# Procurement image vendor refresh — 12 December 2026

Unchanged assessed runtime **ce645280d3252b027fe0e067264292825175ac88**, schema 12, console 0.16.2. This refresh reads official Debian advisory tables against the **11 December** default-image scan/SBOM. It does not rebuild or rescan either image. [Original source/image/scanner/database binding](source-image-binding.json) · [Fresh observations and all 58 row bindings](vendor-review.json) · [Comparison with dated matrix](vendor-delta.json) · [Checks and limitations](validation.json) · [Retrieval probe](fetch-probe.py).

## Observed result

All 17 official pages returned HTTP 200 and parsed successfully. All 58 frozen High package/advisory matches, covering 21 binary packages and 7 source mappings, still have matching version strings listed vulnerable. No fixed Trixie row is reported for those mappings in the retrieved tables. No relevant Trixie row or policy-code change versus the prior dated matrix; 3 raw page hashes changed, which is not by itself a target-release fix. [Raw archived responses](vendor-pages/) retain exact URLs, retrieval UTC times, ETag/Last-Modified when supplied and SHA256 in the review JSON.

| Source mapping | High match rows | Binary packages | Advisory count | Explicit sourceVersion / binary-string fallback rows |
| --- | ---: | ---: | ---: | ---: |
| acl | 2 | 1 | 2 | 2 / 0 |
| gcc-14 | 6 | 3 | 2 | 0 / 6 |
| glibc | 4 | 2 | 2 | 0 / 4 |
| ncurses | 4 | 4 | 1 | 0 / 4 |
| perl | 3 | 1 | 3 | 0 / 3 |
| sqlite3 | 3 | 1 | 3 | 0 / 3 |
| util-linux | 36 | 9 | 4 | 8 / 28 |

The 58 rows are not 58 unique vulnerabilities or affected functions. The 17 advisory IDs overlap across packages. Only 10 rows have explicit SBOM sourceVersion; 48 compare the binary-version string to vendor source-package tables. Those fallback matches do not prove native build/source provenance. No Debian version ordering or configured APT candidate query was performed. Fixed rows for other suites, and vendor no-dsa/postponed policies, do not establish a supported installed Trixie upgrade or waive a scanner finding. Status/severity/applicability are kept separate; all 58 dispositions remain OPEN.

Official examples: [SQLite](https://security-tracker.debian.org/tracker/CVE-2026-119373), [ncurses](https://security-tracker.debian.org/tracker/CVE-2025-69720), [GCC](https://security-tracker.debian.org/tracker/CVE-2026-102010). All 17 primary URLs and archived responses are in the review JSON. The archived retrieval probe records its original 5ef1909 input-checkout precondition and task layout; reproduce it in a disposable evidence checkout, without moving the primary workspace.

## Image and applicability evidence

Default build receipt **sha256:0b3f22c44412f9d241d6ab703644fb6186cf3c65fbff83442638dedc7bcb88ba**, config **sha256:2ac3a33b15df1c3a71e60d438be4cbb60d67ddbc4b7f24ac9a50c7d164dd4afe**, manifest **sha256:5a81818ed262d3c28f1844bcce7903d0c38615419196437f40dd350cb4c4026c**. Original scan 2026-12-11T13:17:06.585791165Z, SHA256 **90ac7916d6781844b3a3091c4a24568ff7dbeeadb6b39796ae111fe39fb5853c**; SBOM SHA256 **195d84409fa0af2d1264816ab43896a45f41f001843917942271cab6b26ddd82**. Syft 1.57.2, Grype 0.122.1, DB v6.1.10 built 2026-12-11T06:24:32Z; exact database archive/checksum remain in the binding. Original assessed counts: 58 High/68 Medium/12 Low/55 Negligible. The experimental image's original 188 Medium/6 Low remains separately scoped and HOLD; no new experimental vendor review here.

[Six exact build/config/manifest lookups](local-image-availability.json) again return No such image on 12 December, using an empty task-owned Docker configuration and read-only access. Exact-image filesystem/module/alternatives/loaded-native reachability checks remain skipped/unverified. Failed identifier lookups are not proof of file absence or nonapplicability. No image pull/build, container start, package install, service, credential or settings change. [Probe](image-probe.py).

This is a bounded refresh of the frozen 11 December 58-match set, not coverage of advisories newly published outside that scan. Older scans, scanner/database dates, native/publisher/archive proofs and their trust limits remain their original observations; no new online crypto/revocation or compiler/header/source-to-binary proof. Current-source CI and workflow acceptance remain the existing [successful run 48790092919](https://github.com/shah-hussain-bangash/nexus-ai-control/actions/runs/48790092919), not a new test run. The underlying runtime, schema, dependencies and primary installation are unchanged.

## Release decision

**Both image paths remain HOLD.** No suppression, downgrade, waiver, accepted disposition or finding closure. Next required decision is independent security applicability/disposition and supported remediation, backed by exact-image/native evidence or an explicitly authorized alternative assessment. The refresh identifies no target-suite fixed row that can be presented as a verified supported upgrade.

Independent English–Arabic reference/answer review stays pending per user instruction. Native provenance, full accessibility and authorized customer/real IdP/managed-secret/cloud/production acceptance remain pending. Both PRs remain drafts; older overlaps remain open/unmerged. Testing stays archived with its NEXUS-only proposal in application PR120; Cloud/MLOps and System Design drafts remain local. No main merge, primary schema/environment upgrade, paid resource or deployment. Vendor table review and synthetic local acceptance are not production acceptance.
