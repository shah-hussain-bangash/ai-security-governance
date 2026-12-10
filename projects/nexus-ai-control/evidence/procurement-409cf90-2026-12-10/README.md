# Final procurement dialog candidate image evidence — 10 December 2026

## Completed current-source CI

All 11 jobs in run 48555190492 succeeded for `409cf909b45505c3028e57ade63c28e815c6a32c`, actual checkout `952e2d825e3da0154e4bebfb84565f2139e61e07`, shared tree `fce31db6167a306ee01e591927ba5c735f70657b`. [Raw reports, exact skips and seven rehashed archives](ci-completion.json) · [Schema, runtime pins and separate image identities](release-identity.json). Earlier pending statements below retain their initial snapshot scope.

| Report | Passed | Skipped | Failures/errors |
| --- | --- | --- | --- |
| ci-results/backend-tests-3.12/test-results.xml | 2735 | 22 | 0/0 |
| ci-results/backend-tests-3.14/test-results.xml | 2735 | 22 | 0/0 |
| ci-results/postgresql-tests/postgresql-ci-results.xml | 2716 | 17 | 0/0 |
| ci-results/postgresql-tests/postgresql-recovery-ci-results.xml | 24 | 0 | 0/0 |
| ci-results/windows-local-tests/windows-local-results.xml | 22 | 1 | 0/0 |
| ci-results/browser-tests/browser-results.xml | 27 | 0 | 0/0 |

Node 22/24 each passed 219 frontend checks and the production build. OPA, Compose and separate image jobs passed. Counts overlap and are not summed as unique coverage. Current findings, missing/native provenance and independent/customer gates remain HOLD.


[Application PR 120](https://github.com/shah-hussain-bangash/nexus-ai-control/pull/120) · [Fresh run 48555190492](https://github.com/shah-hussain-bangash/nexus-ai-control/actions/runs/48555190492) · [Source/image/file receipt](receipt.json).

Application source `409cf909b45505c3028e57ade63c28e815c6a32c` fixes reviewer label and dialog disclosure contrast (1.20/1.58 to 11.38/9.02), including the enabled purchase-scenario disclosure. Both local and hosted browser suites passed 27 cases. All 27 local browser checks and 219 frontend checks/build passed; clean committed-source capture checks passed 11 and retained 24 sanitized images in application PR 120. This new source has its own rebuilt images, fresh wheel comparisons and publisher checks below; earlier 9c9477b evidence is not carried forward. Actual CI checkout `952e2d825e3da0154e4bebfb84565f2139e61e07`; equal tree `fce31db6167a306ee01e591927ba5c735f70657b`. The native collector now includes the omitted Pillow renderer, explicitly reporting five selected distributions. Four meaningful baseline regressions failed before the fix; all 15 focused collector/image-gate cases passed afterward. Raw local evidence remains in application PR 120.

## Fresh image results

New default and experimental images were rebuilt and scanned for this source. Archives were downloaded and their SHA-256 recomputed against GitHub's digests; extracted SBOM/scan hashes match their build records. Local/config/manifest/repository identities remain distinct in raw JSON. All image checks passed: 21 governed controls in each image; experimental 24 runtime/native controls and 39 encrypted synthetic recovery steps. These overlap and are not unique test totals. No active database was restored.

| Image | Local image identity | Current findings |
| --- | --- | --- |
| Default Python 3.12 | `sha256:8d591d4bed0c739704ccbda72723ff4e6254180109bc6cd96809620db4a75315` | 57 High, 68 Medium, 12 Low, 55 Negligible |
| Experimental Ubuntu / Python 3.14 | `sha256:2acaecbfa31180cf3bf62501e7b9c14af870b589efe2a94e50ee4b3f51345d19` | 180 Medium, 6 Low; adoption HOLD |

Syft 1.57.2; Grype 0.122.1; DB v6.1.10 built 2026-12-10T06:26:23Z, archive `802da4e27959be6148a6a74a39e21c20661cc05d83be2547617027b7164377ac`. New scans retain their own source, timestamps and digests. Matching older severity totals do not carry an old scan forward. The Critical-only gate is not security acceptance. All findings remain; no suppression or waiver. Historical Debian/Ubuntu vendor reviews remain context, with current native applicability/build inputs and independent security review pending.

[Fresh vendor-fix recheck](vendor-fix-recheck.json) binds selected SQLite/GCC/Expat advisories to these new scans: Debian still lists installed Trixie SQLite 3.46.1-7+deb13u2 and GCC 14.2.0-19 as vulnerable; Ubuntu still defers CVE-2025-66382 for 26.04. Upstream/newer-distribution fixes are not supported installed-release updates. Build flags, actual vulnerable paths and independent applicability remain open.

## Native bytes and publisher binding

Fresh public registry downloads match all **66** current experimental-image measured shared objects by archive/member SHA-256 and size: NumPy 22, PDFium 1, cryptography 1, psycopg-binary 16 and Pillow 26. Linux wheel files were inspected as data, never imported or executed. Pillow's expected repository was selected from its [official project](https://python-pillow.org/) and registry source link before parsing its attestation.

Strict production `pypi-attestations 0.0.32` / Sigstore 4.6.0 verification with online TUF refresh authenticated four expected publisher repositories, covering **50** file bindings. Four wrong-publisher and four altered-wheel controls rejected for the expected repository/digest reason. Psycopg's exact-wheel provenance endpoint returned HTTP 404 again: its 16 files have registry/archive/member binding only. No fallback weakened trust, identity, transparency or digest checks.

[Wheel comparisons](publisher/wheel-comparison.json), [verification and negative controls](publisher/publisher-verification.json), raw provenance, sanitized verifier logs and tool versions are retained. Earlier a93b255 40-file proof and initial cache failures remain immutable in their own evidence directory; they are not this new image's proof. The existing isolated verifier environment was reused; its versions are recorded again. Supported cache path overrides use fresh disposable D: state.

[Explicit remaining inventory boundary](selected-inventory-boundary.json): current SBOM Python RECORD metadata lists 76 shared objects across nine distributions. The selected collector covers 66; cffi (1), greenlet (3), pydantic-core (1) and SQLAlchemy (5) account for 10 additional listed objects outside the collector/publisher proof. This metadata cross-check is not a whole-image native census or independent authentication of those excluded files.

Publish/v1 authenticates artifact subject and expected repository, not exact compilers, headers or all build inputs. Other unselected wheel distributions, OS/CPython libraries and the default image are outside this selected proof. Independent review and native applicability remain pending.

[Fresh screenshots and source receipt](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/8bb5eb6c98b49df2d6abfbb61ece2abc15c10dd9/docs/evidence/procurement-409cf90-captures-2026-12-10/receipt.json) bind 24 sanitized production-built images and 11 selected capture checks to clean committed source 409cf909b45505c3028e57ade63c28e815c6a32c. Screenshots were visually reviewed; current light purchase disclosure/reviewer label fixes are visible. Actual assistive technology/device acceptance remains pending.

## Remaining gates

Full backend/PostgreSQL CI was running at this initial publication; subsequent `ci-completion.json` records observed completion when available. Browser 27/0 skipped and Windows 22/1 skipped passed on the current tree. Independent security, qualified bilingual labels, actual assistive technology/device checks and authorized customer IdP/secrets/sandbox/cloud/production acceptance remain open. Local/hosted synthetic acceptance is not production acceptance.

Only NEXUS testing/security evidence is updated. Testing stays archived, with its labeled update draft in application PR 120. Cloud/MLOps and System Design drafts stay local. No primary schema upgrade, merge, deployment, paid resource or changes to existing credentials/databases/settings/services.
