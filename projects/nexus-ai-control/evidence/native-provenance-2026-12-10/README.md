# Current experimental-image native artifact provenance — 10 December 2026

**Application source `a93b255b2129d9588d2557cfd59d932798e9e5b1`; actual CI checkout `0bd26925b437d4bdc0ff662972e78bfc49499b1b`, tree `270cf27e211ed0f539d6e8119b0c85cc3259c170`; experimental image `sha256:a66a3e5fc261602ad6a3381c5572a42c35b83e1f47583dffc7a04acd0b942bac`. Adoption HOLD.** [Receipt/hashes](receipt.json) · [Current measured manifest](../procurement-publication-2026-12-10/candidate/runtime-native-recovery.json) · [Wheel comparison](wheel-comparison.json) · [Signature and negative-control outcomes](publisher-verification.json).

Forty hashes from the retained current-image CI manifest match freshly downloaded exact PyPI wheels. Current PyPI registry SHA-256 values were checked against the downloaded archives, then each selected file's size and SHA-256 were compared. Historical filenames were discovery hints; older publisher/scanner results were not substituted for these fresh checks. This is a new binding/verification of existing CI measurements, not a new read of a running container or another image build/scan.

| Package / version | Current-image file matches | Fresh expected-publisher verification | Negative controls |
| --- | --- | --- | --- |
| NumPy 2.3.5 | 22 | Passed: numpy/numpy-release | Wrong repository and changed artifact rejected |
| pypdfium2 5.13.0 | 1 | Passed: pypdfium2-team/pypdfium2 | Both rejected |
| cryptography 51.0.1 | 1 | Passed: pyca/cryptography | Both rejected |
| psycopg-binary 3.3.9 | 16 | Unavailable: exact-wheel provenance endpoint HTTP 404 | Not run without a valid attestation baseline |

Three positive signature checks passed, binding 24 selected files to the expected publishing repositories. All six negative controls failed for the expected repository/digest mismatch, rather than a network or tool failure. The other 16 files have current index-hash/wheel equality only; no psycopg publisher signature is claimed. These are artifact-origin/control checks, not nine application regression tests.

## Method and retained first failure

[PyPI's verification method](https://docs.pypi.org/attestations/consuming-attestations/) was used with an isolated `pypi-attestations` 0.0.32 / Sigstore 4.6.0 environment. Full verifier distribution versions and installer source/hash metadata are retained. The verifier's dependencies are separate from NEXUS requirements; no application dependency or primary workspace was upgraded. Downloaded Linux wheels/native files were read as data, not imported or executed.

Expected repositories were declared before parsing the provenance. [NumPy's official release guidance](https://numpy.org/doc/stable/dev/releasing.html) identifies numpy-release as its publishing repository, separately from numpy/numpy source. The other repositories match current PyPI project source links. Verification used the saved fresh provenance objects, exact wheel bytes, default production trust roots and online TUF refresh. No staging/offline mode, custom root, relaxed publisher policy or disabled transparency check was used.

The first three signature attempts failed before verification because the Windows directory resolver ignored generic cache variables and selected a protected user cache. Their logs, original helper and report are retained under `attempt1-cache-access/`; no negative controls were counted from that failed baseline. The final attempt used platformdirs' supported `WIN_PD_OVERRIDE_LOCAL_APPDATA` and `WIN_PD_OVERRIDE_APPDATA` variables to select task-owned directories. A preflight asserted the resolved paths stay in that workspace. Only cache/data paths changed; cryptographic checks remained enabled. Published copies redact local path labels only; original and published hashes are recorded separately.

## Reproduce the signature checks

Use a separate verifier environment and install the pinned tool. Download the exact wheels listed in `wheel-comparison.json`, checking their hashes against the current registry and the receipt. The saved provenance files and expected repository policies are included. For example:

```powershell
python -m pypi_attestations verify pypi --repository https://github.com/numpy/numpy-release --provenance-file numpy-provenance.json EXACT_NUMPY_WHEEL_PATH
```

The retained `verify_publishers.py` records all three package policies and both negative controls. Authoring helpers assume the original `work/native-provenance-20261210` plus sibling `outputs/nexus-security-publication` layout and a task-local `workspace.json`; adapt paths and record the new helper hash for a different layout. Temporary wheels/tool caches are not committed. The technical registry selections, raw provenance objects, installer artifact/dependency records, sanitized logs and exact comparison rows remain reviewable without executing downloaded build scripts.

Registry and installer records retain technical identity, source URLs, hashes and dependencies; long package prose and contact metadata are omitted. Raw response/report hashes and published-selection hashes are recorded separately. Provenance objects and signature outcomes are unchanged.

## What remains open

All three verified predicates are PyPI publish/v1. They authenticate artifact/publisher bindings under the verifier's policy, not exact upstream sources, compiler flags, headers, complete build inputs or the absence/reachability of vulnerable native code. Independent review remains pending.

The collector selected four distributions. Pillow and OS libraries are outside this 40-file manifest. The default Python 3.12 image has different native artifacts and is not covered by these experimental Python 3.14 bindings. Current default 57 High findings, experimental 180 Medium/6 Low findings and the separate [native/source-package review](../procurement-publication-2026-12-10/README.md) remain unchanged. No scan result is transferred between images and no finding is suppressed or risk accepted.

Next: independent review of the publisher/manifest binding, missing psycopg provenance, selected-distribution coverage and exact compiler/header/native-path evidence. Testing stays archived; only NEXUS security evidence changed here. Cloud/MLOps and System Design drafts stay local. No merge, primary schema upgrade, deployment, paid resource or customer/production acceptance.
