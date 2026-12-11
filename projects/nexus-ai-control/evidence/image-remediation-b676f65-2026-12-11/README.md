# Current-image remediation and publisher follow-up — 11 December 2026

Assessed application **b676f65654c2c2e881230622f9043b797e005767**, actual CI checkout **a8da6a055f326c37ed4b08dc1afd38f82c9c6ac9**. This is fresh external verification against retained exact-source CI measurements, **not a new container measurement, image build or scan**. [Validation/source identities](validation.json) · [Current wheel comparisons](wheel-comparison.json) · [Publisher results](publisher-verification.json) · [Vendor/provider review](remediation-options.json).

The default image remains `sha256:aabaf923431eac1d3f4fd7417be0d4ef4d25ab899730aafb94a204adb2abac82`, with 57 High/68 Medium/12 Low/55 Negligible findings. The existing experimental Ubuntu image remains `sha256:b19ba298aea256e395436a5a63499b505331468d5a2c4bebcb18c3b5af4ddfd4`, with 180 Medium/6 Low findings. Neither was changed or promoted. Raw scan/SBOM/native receipts remain pinned at [immutable input publication 2cedc31](https://github.com/shah-hussain-bangash/ai-security-governance/tree/2cedc31693a5eec79373b82572e087b105db063c/projects/nexus-ai-control/evidence/receipt-json-b676f65-2026-12-11). Existing Syft 1.57.2 / Grype 0.122.1 scans retain database v6.1.10 built 10 December; today's web/registry checks are not a scanner-database refresh.

## Fresh selected native publisher proof

Five exact wheel files were downloaded anew from their current PyPI registry URLs, registry digests checked, and 66 retained experimental-image CI file hashes/sizes matched to wheel ZIP members. Old wheel names were discovery hints only; no older scan or publisher pass was copied as proof. Inspected Linux wheels were treated as data, never installed/imported/executed. A separate Windows verifier environment executes its own recorded tool dependencies.

| Distribution | Matched selected files | Current provenance response | Expected repository verification |
| --- | ---: | --- | --- |
| numpy | 22 | HTTP 200 | numpy/numpy-release verified |
| pypdfium2 | 1 | HTTP 200 | pypdfium2-team/pypdfium2 verified |
| cryptography | 1 | HTTP 200 | pyca/cryptography verified |
| Pillow | 26 | HTTP 200 | python-pillow/Pillow verified |
| psycopg-binary | 16 | HTTP 404 | Missing provenance for this selected wheel; index-only |

Four fresh signatures bind wheel subjects to the preselected expected publisher repositories, covering **50 selected files**. Each successful verification was followed by a wrong-repository and appended-byte artifact control. All four wrong-repository controls rejected specifically for the repository mismatch; all four changed-artifact controls rejected specifically for subject/digest mismatch. Nonzero status alone was not accepted as a valid negative control. Full twelve logs, four attestation bundles and the psycopg 404 response are retained. No alternative wheel or relaxed policy was chosen to make a failed check pass.

[Observed attestation predicates](attestation-predicate-scope.json) are PyPI publish/v1 only; these records contain no SLSA build predicate. [PyPI defines publish/v1](https://docs.pypi.org/attestations/publish/v1/) as publication identity/intent with an empty predicate body, rather than build-input metadata. Signatures establish selected artifact subject/publisher binding. They do not establish native code safety, all effective compiler/header/build inputs, independent human applicability review or whole-image provenance. This proof is for experimental b19ba298 only and does not transfer to the default Python 3.12 image.

[Current inventory boundary](selected-inventory-boundary.json) rechecks this image's Syft Python RECORD metadata: 76 listed shared objects across nine distributions. The selected collector covers 66; cffi (1), greenlet (3), pydantic-core (1) and SQLAlchemy (5) account for ten further listed objects outside the collector/publisher proof. OS/CPython, files absent from RECORD and exact native compilation inputs remain outside this denominator. It is not a whole-image coverage percentage. Psycopg's sixteen selected files still lack publisher verification.

## Verifier access failure and isolated replacement

The previous D-drive verifier executable could not launch: `WinError 5`, access denied. No signature verification ran on that attempt. A **new task-local C-workspace environment** used the same recorded version pins: pypi-attestations 0.0.32, sigstore 4.6.0 and the full [requirements](verifier-requirements.txt)/[installed versions](verifier-packages.txt). Python 3.14.8, downloaded tool asset hashes and package versions are in the [bootstrap receipt](verifier-bootstrap.json); pip check found no broken requirements. Only this new environment was installed into; the primary application/Python environments and existing verifier were not upgraded.

Production Sigstore verification and online TUF refresh remained enabled. No staging, offline bypass, custom root or severity suppression. SIGSTORE_/TUF_ override names were cleared in the child environment (none were present); only cache/data locations were redirected and checked to remain inside the owned task workspace. [Sanitized resolved cache paths](resolved-verifier-cache.json) and raw-private versus published path-sanitization hashes are retained. Recording verifier index-download hashes is not independent publisher attestation of the verifier itself.

To reproduce publisher checks, create a separate environment from the pinned requirements, download the exact wheel URL/digest in the registry receipts, and run the production-trust CLI. For example:

```text
python -m pypi_attestations verify pypi --repository https://github.com/numpy/numpy-release --provenance-file provenance/numpy.json EXACT_DOWNLOADED_NUMPY_WHEEL.whl
```

Use each package's own preselected repository/provenance/wheel, and compare all selected member hashes/sizes to wheel-comparison.json. Do not install the inspected Linux wheels merely to inspect them. The records permit artifact replay; they do not guarantee future network/database availability or byte-identical environment resolution without the retained asset hashes.

## Supported remediation/provider findings

Six official vendor pages were retrieved with HTTP 200 and response hashes/timestamps retained. The first parser missed five Ubuntu target rows because their rowspan continuation rows contain two cells. The corrected reader used the same retained responses and carried the source package forward; no conclusion depended on missing rows. Only relevant source/release facts are published, not unrelated package descriptions.

| Target | Fresh official status | Consequence for this review |
| --- | --- | --- |
| [Trixie SQLite CVE-2026-119373](https://security-tracker.debian.org/tracker/CVE-2026-119373) | 3.46.1-7+deb13u2 vulnerable | Other-release/upstream fixes do not establish a configured Trixie upgrade |
| [Ubuntu 26.04 Expat CVE-2025-66382](https://ubuntu.com/security/CVE-2025-66382) | Vulnerable, fix deferred | Selected advisory remains open; newer-looking package numbers are not a proved fix |
| [GNU coreutils CVE-2025-5278](https://ubuntu.com/security/CVE-2025-5278), [CVE-2026-56391](https://ubuntu.com/security/CVE-2026-56391) | Fixed in 9.7-3ubuntu2.1 | Source/provider/version mapping must be reconciled before prescribing this to the compatibility package |
| [rust-coreutils CVE-2026-35371](https://ubuntu.com/security/CVE-2026-35371) | 26.04 Not affected | Conflicts with a retained scanner finding; needs independent applicability review, not automatic suppression |
| [rust-coreutils CVE-2026-35370](https://ubuntu.com/security/CVE-2026-35370) | 26.04 Vulnerable | Remains open |

The current SBOM attributes `coreutils` 9.5-1ubuntu2+0.0.0~ubuntu25 to source **coreutils-from** 0.0.0~ubuntu25; its package file records are two documentation files. `rust-coreutils` 0.10.0-1ubuntu2~26.04.1 owns the recorded `/usr/bin/coreutils` file. Exact record pointers/digests and the original six selected finding rows are in remediation-options.json. These are retained inventory observations, not a fresh filesystem/executable/provider probe or blanket GNU absence/non-exploitability proof. A GNU fixed-version string cannot be silently compared to a different compatibility/source version series and declared an applied supported remediation.

## Decision-ready options and remaining gates

| Existing path | Verified progress | Release decision still required |
| --- | --- | --- |
| Default Debian image | Source-specific prior CI/scan; selected current vendor check | Keep HOLD while supported fixes and independent High applicability/dispositions remain unresolved |
| Existing experimental Ubuntu image | Prior source-specific build/API/native/recovery/scan plus fresh 66-file comparisons, four publisher verifications/eight negative controls | Continue this candidate's provider/advisory reconciliation and native-input gaps; do not adopt it solely because it has no High scanner matches |

No configured APT candidate query, Debian version ordering, new filesystem/capability or exploit/reachability probe was performed. **No supported drop-in upgrade was verified by this bounded review.** This does not prove that every possible supported remediation is unavailable. The next concrete review decision is to reconcile the compatibility/GNU/Rust advisory mapping and outstanding native inputs for the existing Ubuntu candidate while tracking the still-open vendor fixes. No third candidate, unsupported source patch, default-image switch or organizational waiver is introduced.

All original findings/severities/fix records remain unchanged: **zero findings closed or suppressed; adoption HOLD**. Independent security/native applicability, qualified bilingual review (kept pending as requested), screen-reader/device/RTL and authorized customer/IdP/managed-secret/cloud/production acceptance remain pending. No new application CI, image build/scan, primary schema/credential/database/settings/service changes, merge, paid resource or deployment. Only NEXUS evidence changes; testing remains archived and Cloud/MLOps/System Design drafts remain local.
