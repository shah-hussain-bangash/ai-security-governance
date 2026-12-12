# Signed Ubuntu archive evidence — 11 December 2026

This follow-up authenticates the archive/index boundary left unverified in the [earlier four-package provider review](../coreutils-provider-b676f65-2026-12-11/README.md). It binds the same retained inputs to assessed application **b676f65654c2c2e881230622f9043b797e005767** and experimental image **sha256:b19ba298aea256e395436a5a63499b505331468d5a2c4bebcb18c3b5af4ddfd4**. No new image, package install, runtime test or scan. The default image receives no transferred proof.

## What passed

| Boundary | Measured result |
| --- | --- |
| Vendor trust anchor | Downloaded public key has exactly fingerprint F6ECB3762474EDA9D21B7022871920D1991BC93C, independently selected from Ubuntu's official HTTPS security FAQ before release verification. No operator keyring. |
| Signed release | Three gpgv validations passed with that signer: resolute, resolute-updates and resolute-security. Original InRelease bytes and full machine-readable signature statuses retained. |
| Signed indexes | Six compressed main amd64 Packages/source Sources indexes fetched by SHA256-addressed URLs; exact signed size/hash matched before bounded decompression. |
| Binary archives | Four exact local .deb hashes/sizes/filenames match authenticated Packages records: compatibility coreutils and coreutils-from-uutils in base; GNU 9.7-3ubuntu2.1 and Rust 0.10.0-1ubuntu2~26.04.1 in updates/security. Architecture all records appear in the amd64 index. |
| Rust source inputs | The same source descriptor and two source archives previously inspected match authenticated Sources records in updates/security. Three unique files, not six independent sources. |
| Negative controls | Changed signed release, keyring, compressed index, pinned expected archive record and local binary archive all rejected with their expected signature/pin/hash categories. |

[Archive correlation](archive-correlation.json) includes exact package/source versions, signed filenames, SHA256/size and matching pockets. [Portable replay](portable-verification.json) rehashes all four original binary archives and three source files. [Five integrity controls](verification-controls.json), [tool versions/executable hashes](release-verification.json), [retrieval/index receipts](index-retrieval.json) and [trust bootstrap/failed attempts/limits](trust-anchor-and-limits.json) are retained. GnuPG/gpgv 2.4.9, libgcrypt 1.12.4-unknown; no tool installation. Only the already-installed Windows verification tools execute; Ubuntu archive programs, maintainer scripts and source builds do not.

The four complete binary hashes now have signed Ubuntu repository provenance. The earlier eight selected payload comparisons connect those archives to the retained image catalog, within their original eight-file denominator. This is not an authentication of every file in the image, a reinspection of its filesystem, native build provenance or an attestation of the image build itself.

## Trust and freshness limits

The trust anchor is the fingerprint published in the official [Ubuntu security FAQ](https://wiki.ubuntu.com/SecurityTeam/FAQ) over HTTPS; the downloaded key is checked against it. Vendor trust remains explicit. This is not independent organizational approval or a preexisting local Ubuntu installation's keyring. The [Ubuntu archive verification guide](https://documentation.ubuntu.com/security/software-integrity/archive-verification/) explains the signed release/index chain. Only source URLs/hashes and the selected fingerprint are retained from those HTML pages.

The signed base snapshot is dated 23 April 2026; updates/security snapshots are dated 11 December 2026. None contains Valid-Until. Valid signatures and exact snapshots do not supply an anti-rollback/latest-state guarantee. These are bounded recorded snapshots, not a live APT resolver result. Image-configured sources, preferences, holds, candidate/version ordering, alternatives and filesystem/reachability have not been checked.

The Rust .dsc and source archive bytes are authenticated through the archive's signed Sources index. Its separate uploader signature and source-to-binary rebuild equivalence remain unverified. Compiler/header inputs, native flags, build workers and complete native provenance remain outside this proof. The scanner/raw severity rows and three proposed applicability corrections remain unchanged and unaccepted. Rust CVE-2026-35370 remains open. No VEX acceptance, finding closure, suppression, waiver, supported upgrade claim or default switch.

Initial restricted network reads failed; authorized HTTPS retrieval succeeded. Task-relative paths corrected Git-for-Windows GPG handling and same-volume scratch corrected cross-drive relative paths. A source-checksum parser initially failed on a blank continuation header, then handled it correctly. Failed attempts are not counted as successful verification. No global GPG configuration, environment, system keyring or application service changed.

## Reproduce offline

From this folder with a trusted gpgv executable already installed:

```text
python -B verify_archive_chain.py --evidence-root . --gpgv PATH_TO_GPGV --output NEW_OUTPUT.json
```

The code pins the binary keyring hash, expected archive record hash and full signing fingerprint, verifies signatures with a fresh empty task home, then validates index size/hash before bounded parsing. It makes no network call and requires a new output filename. A temporary folder beside the evidence directory is removed after verification. Input/keyring/index/expected records are not modified. Inspect and trust this evidence tool before selecting its executable; tool executable hashes describe the measured Windows installation, not every compatible verifier.

Without archive directories, replay checks the seven signed index bindings against the pinned previous archive hashes, but does not rehash archive files. To repeat all seven local archive reads, also supply:

```text
--binary-archives DIRECTORY_CONTAINING_PACKAGE_NAME_DOT_DEB_FILES --source-archives DIRECTORY_CONTAINING_ORIGINAL_RUST_SOURCE_FILENAMES
```

Exact original HTTPS URLs/hashes remain in the prior provider-review receipts. Archives are not republished here. Downloads/installations are never automatic. No image/source tree is executed by this verifier. Both image paths remain HOLD; independent security/native review, qualified bilingual review (pending per user instruction), actual screen-reader/device/RTL and authorized external/production acceptance remain pending. No merge, primary upgrade, deployment or paid resource. Testing stays archived; Cloud/MLOps and System Design drafts remain local.
