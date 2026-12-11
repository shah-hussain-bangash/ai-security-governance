# Current coreutils provider graph and proposed dispositions — 11 December 2026

Application **b676f65654c2c2e881230622f9043b797e005767**, experimental Ubuntu image **sha256:b19ba298aea256e395436a5a63499b505331468d5a2c4bebcb18c3b5af4ddfd4**. [Four-package/matcher graph](four-package-match-graph.json) · [Exact archive/payload correlation](binary-payload-correlation.json) · [Vendor tracker rows](vendor-tracker-rows.json) · [Rust source review](rust-source-review.json) · [Unaccepted proposals](proposed-review-dispositions.json) · [Validation](validation.json).

The prior selected compatibility/Rust view was incomplete as a full provider graph. The same retained SBOM also includes **gnu-coreutils 9.7-3ubuntu2.1**, alongside the Rust implementation. No GNU absence assertion is made. This follow-up narrows the mapping with four exact-version Ubuntu archive downloads and source inspection; it changes no package, program, scanner finding or acceptance state.

## Four packages, distinct version meanings

| Installed binary package | Source/version identity | Relevant role |
| --- | --- | --- |
| coreutils 9.5-1ubuntu2+0.0.0~ubuntu25 | coreutils-from 0.0.0~ubuntu25 | Essential compatibility/meta record; pre-depends on a provider |
| coreutils-from-uutils 0.0.0~ubuntu25 | coreutils-from | Selected provider package; pre-depends on rust-coreutils **and gnu-coreutils** |
| gnu-coreutils 9.7-3ubuntu2.1 | coreutils | GNU payload already at the exact vendor released/fixed version string |
| rust-coreutils 0.10.0-1ubuntu2~26.04.1 | rust-coreutils | Rust payload, including the recorded /usr/bin/coreutils multi-call binary |

The four exact `.deb` files were retrieved from Ubuntu's official main pool over HTTPS. Their control fields match retained package/version/architecture records. Eight selected regular payload files match retained image catalog SHA-256 and sizes, with package MD5 correlation recorded separately: both metadata packages' four documentation files, GNU gnusort/gnuuniq/gnuid and the Rust coreutils binary. This is stronger identity correlation than comparing the compatibility label alone; it is still **not a fresh image filesystem or alternatives-resolution probe**.

Both GNU and Rust payloads are present. Maintainer scripts were hashed as data, never executed. Script-created runtime links, active alternatives, every payload file, privilege scenarios and actual program version output were not measured. Nothing was installed, rebuilt or patched; no setpriv/useradd reproduction or UID/GID change was performed.

## What the four retained matches mean

| CVE | Retained scanner behavior | Source/vendor evidence | Proposed review action |
| --- | --- | --- | --- |
| CVE-2025-5278 | dpkg exact-direct match to compatibility record named coreutils; version constraint below 9.7-3ubuntu2.1 | Current Resolute GNU tracker says released 9.7-3ubuntu2.1; separate GNU package/control and selected sort payload match that version/inventory | Review source-mapping correction for the compatibility record |
| CVE-2026-56391 | Same compatibility binary-name/version match | Same released GNU version; selected GNU uniq payload matches retained catalog | Review source-mapping correction for the compatibility record |
| CVE-2026-35371 | rust-coreutils exact-direct match with `none (unknown)` affected version constraint | Resolute tracker says not-affected, specifically `code not vulnerable - bot`; selected source's pretty-print user lookup uses effective UID | Review the vendor/source-specific not-affected proposal; automated vendor note is not independent acceptance |
| CVE-2026-35370 | rust-coreutils exact-direct match with `none (unknown)` constraint | Resolute tracker says needed; selected default-format/group-list source retains the pre-fix pattern | Retain open |

The two GNU match records search the **binary name/version** coreutils/9.5-1ubuntu2+0.0.0~ubuntu25 even though their retained artifact upstream is coreutils-from. Their GNU fixed-version suggestion must not be treated as a measured outdated GNU payload or used to rewrite compatibility metadata to evade the scanner. The separate GNU/source-coreutils package is already the exact released version. No Debian version-ordering claim is needed for that exact-string comparison. This is evidence for a mapping review, not a diagnosis of the scanner's full internal/feed cause.

The original scan, four match records, severities, fix fields and all other findings remain unchanged. Counts stay **180 Medium/6 Low** for this experimental image; the default remains **57 High/68 Medium/12 Low/55 Negligible** in its separate retained scan. No corrected/reduced scan count, accepted VEX, scanner exception or organizational waiver is produced.

## Rust source context, with limits

The exact-version Launchpad source descriptor and original/debian source archives were read as data. Both downloaded source archives match the descriptor's SHA-256 fields. Fourteen active quilt patch headers were inspected; none directly names id.rs. The selected original id source hash, line locations and minimal token observations are retained in rust-source-review.json.

For CVE-2026-35371, the selected pretty-print path obtains effective UID and passes that UID to the account lookup. This supports the vendor's not-affected note for the described effective-GID/UID confusion. For CVE-2026-35370, default-format selection uses real GID and passes gid to the group-list helper; the [referenced upstream fix](https://github.com/uutils/coreutils/commit/ff382f527994b8a021ec0a086dec4c5cafa34f2a) changes group-list handling. [Upstream issue 10006](https://github.com/uutils/coreutils/issues/10006) discusses multiple id behaviors; its closure does not establish which changes shipped in this binary. Its reproduction commands were not run.

Source inspection and matching package/control versions do **not** establish a reproducible source-to-binary build, every effective patch/compiler/header input or runtime non-exploitability. Ubuntu archive key/InRelease/Packages and source-descriptor signatures were **not independently verified**; HTTPS retrieval, descriptor hash correlation and selected retained-payload hashes are the measured trust boundary. No existing PyPI publisher proof transfers to these OS packages. These limits are why the proposals remain unaccepted.

## Retrieval and inspection observations

Four official CVE tracker records and four exact binary archives were retrieved successfully. Three packages.ubuntu.com package-browser reads failed with URLError; official pool/Launchpad sources supplied the independent work. The GNU CVE-2026-56391 active tracker path returned 404; its retired path returned 200. Failed reads are retained in vendor-tracker-rows.json, not counted as passes.

The first whole-source-archive metadata guard stopped because the Debian archive's declared uncompressed size exceeded 200 MB. A streaming selective-member pass then used explicit member/declared-byte/per-file bounds; only selected bytes were written under controlled names in the owned workspace. No archive-path tree extraction, source build or archive program/script execution. That inspection covered 202,763,076 declared bytes in the Debian archive and 12,930,670 in the original source archive. Raw archives remain local data; public evidence retains URLs/hashes and selected facts.

## Reproduce the bounded binary comparison

[Archive URLs and SHA-256](archive-inputs.json) name four local aliases: coreutils.deb, coreutils-from-uutils.deb, gnu-coreutils.deb and rust-coreutils.deb. Download these exact artifacts into a new data directory and use the pinned current SBOM from [immutable input commit 2cedc31](https://github.com/shah-hussain-bangash/ai-security-governance/tree/2cedc31693a5eec79373b82572e087b105db063c/projects/nexus-ai-control/evidence/receipt-json-b676f65-2026-12-11/candidate-image-evidence).

```powershell
python inspect_archives.py --archives DOWNLOADED_DEB_DIRECTORY --sbom CURRENT_SBOM.syft.json --output NEW_OUTPUT.json
```

The helper uses Python 3.14's standard-library zstd decoder, reads ar/tar members without installing/executing them, pins the SBOM SHA-256 and verifies archive/payload hashes. It refuses optimized Python because its assertion checks must remain enabled. An offline replay reproduced all eight payload matches. Wrong-SBOM and optimized-Python controls rejected without creating output. The source inspection's declared limits and descriptor-signature gap remain separate from this binary helper.

## Required decision

An independent security reviewer can assess the two compatibility-record mapping corrections and the vendor/source-specific Rust 35371 proposal, while Rust 35370 remains open. `accepted_by` and `accepted_at` are null in every proposal. No upstream report was submitted. Acceptance would need a separately recorded reviewer/disposition and any required image/source/scan revalidation; this packet does not perform it.

Both existing image paths remain **HOLD**. No new image build/scan, application CI, default switch, risk acceptance, primary schema/credential/database/settings/service change, paid resource, merge or deployment. Independent native/security applicability, qualified bilingual review (kept pending as requested), accessibility and external customer/IdP/cloud/production acceptance remain pending. Only NEXUS evidence changes; testing stays archived, with Cloud/MLOps/System Design drafts local.
