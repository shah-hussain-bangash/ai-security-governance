# Default-image retained inventory trace — 11 December 2026

[Reproducible collector](collect_inventory.py) · [File records and identities](inventory-trace.json) · [Validation](validation.json).

This is a bounded offline review of the retained 10 December default-image inventory for application **409cf909b45505c3028e57ade63c28e815c6a32c**. It narrows the file-presence questions raised by the [complete High advisory vendor review](../default-high-vendor-2026-12-11/README.md); all **57 High matches / 16 advisories / 21 packages remain open**. No new image build, scan, application test or exploit attempt was performed.

## What the inventory records

Seven exact paths have both a package metadata record and a catalog file record: `/usr/bin/infocmp`, `/usr/bin/mount`, `/usr/bin/umount`, `/usr/bin/nsenter`, the SQLite library `libsqlite3.so.0.8.6`, ACL library `libacl.so.1.1.2302`, and C++ library `libstdc++.so.6.0.33` under `/usr/lib/x86_64-linux-gnu/`. The report preserves their package IDs, JSON pointers, recorded digests, layer location and raw metadata. Thus a blanket claim that these utilities/libraries were absent would contradict this inventory.

The gconv directory prefix yields 256 package records and 256 catalog records, including configuration/support files; this is not a count of loaded conversion modules. The exact suffixes `/Archive/Tar.pm` and `/Pod/Text.pm` yield zero matches across both retained scopes. That is **no matching retained record**, not proof of image or runtime absence. Alternative paths, dynamic installation/loading and incomplete catalog coverage remain possible.

The entire SBOM has 2,882 catalog file records and 9,075 package metadata file records. These are distinct, overlapping scopes, not independent counts of all filesystem objects. Package MD5 records and catalog SHA-256 records retain their own meanings; no image file was rehashed today. Numeric Syft mode fields are copied unchanged, without treating their serialized representation as ordinary POSIX permissions or proving deployed setuid/capability behavior.

## Identity and reproducibility

All four input blobs come from immutable security evidence commit `2383cbd5adf86a5ea1a55dc8f1d3f3dd33fb89f5`; paths and SHA-256 hashes are retained. Scan/SBOM hashes match the original build receipt. Each of the 57 rows maps exactly to the prior vendor matrix and the 21 SBOM package identities.

The decoded embedded manifest hashes to `sha256:f6abad2c79556ec3589b4808d77ba162024cf7a14f4df7c3d01472e275db552f`; its config descriptor and decoded config hash agree on `sha256:c4ae5004489ad59e1563d7a1d0102a964f728ac0464e577db661df24371e69f5`. The config records user `nexus`. These remain distinct from the build receipt identifier/repository association `sha256:8d591d4bed0c739704ccbda72723ff4e6254180109bc6cd96809620db4a75315`. The collector verifies that association as recorded, but cannot independently reconstruct an unavailable raw repository/index manifest. No identity is silently substituted for another, and config history is not exact compiler/header provenance.

From a checkout containing the pinned evidence commit, using Python 3 and Git:

```powershell
python projects/nexus-ai-control/evidence/default-inventory-trace-2026-12-11/collect_inventory.py --repository . --output inventory-trace-reproduced.json
```

The output must be a new path. The collector reads committed blobs and does not invoke Docker, execute image contents, access a receiver, install dependencies or use the network. Validation re-collected the report, independently recounted all ten predicates, checked all 526 copied records against their JSON pointers and rejected three malformed/tampered identity controls. These are evidence-tool checks, not application regression tests.

## Current runtime limitation and remaining gates

The initial restricted Docker read was denied by local pipe/config permissions. An elevated **read-only** inspection reached Docker but returned `No such image` for the recorded build identifier. No existing containers were started/stopped, image pulled/built, credentials changed, or host settings altered. Exact-image filesystem/module/capability checks and configured APT candidate checks were therefore skipped. Rebuilding would produce a new artifact requiring its own identity and assessment; it would not recreate proof about the retained image.

Actual native function reachability, compiler/header inputs, SQLite build flags, Perl runtime search paths, locale/catalog ingress, host namespace prerequisites and deployed privileges remain unmeasured. The recorded user and file entries do not close any advisory. Independent security review, supported remediation, experimental-image provenance, qualified bilingual/accessibility and external acceptance remain pending. **Adoption HOLD; no suppression, waiver, merge, deployment or production acceptance.**
