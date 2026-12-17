# One reviewer entry point — NEXUS procurement, 16 December 2026

Assessed product **803f7fdd43eeca3b5c345f15d3b7f9fc6a8750be**, full tree **7fc5472b7020d93692a9b6ffcaddd23055f27f83**, schema **12** / console **0.16.2**. [Inventory](inventory.json) · [offline verifier](verify.py) · [preassembly remote snapshot](preassembly-remote-review.json) · [CI status recheck](ci-status-recheck.json) · [bundle hashes](manifest.json).

This is **review navigation and unsigned source/hash consistency**, not another runtime/model/scan campaign or independent acceptance. It binds **213 payload-file hashes across four pinned packets**, plus their four original manifest hashes. These are files, not 213 tests or unique accepted business operations. The older 6a9e50b inventory also happened to select 213 files across ten different historical packets; that is a different source/inventory and is not carried forward.

## Read the four bounded records

| Record | What it establishes | Limits retained |
| --- | --- | --- |
| [Core source/CI/image/AI/operations packet](https://github.com/shah-hussain-bangash/ai-security-governance/tree/6d0df6e60827744903ace32fc29061a9611332ce/projects/nexus-ai-control/evidence/dispatch-cutoff-803f7fd-2026-12-16/README.md) | Reproduced/fixed PostgreSQL dispatch cutoff; 11-job source CI, fresh 803f7fd scans, 14 keyboard cases, TLS/recovery/restart/burst/setup and six actual model outputs |172 selected files. Old-source baseline 1 pass / 1 failure and initial UI/probe failures stay visible. Suites overlap; quality/production gates pending |
| [Stale-command UI](https://github.com/shah-hussain-bangash/ai-security-governance/tree/43bd93e09b37bfd1132614d3c754c7fda9f40708/projects/nexus-ai-control/evidence/stale-cancel-803f7fd-2026-12-16/README.md) | Four controlled 409→explicit fresh review→200 cancellations, zero purchase effects |21 files; deliberately stale GET delivery/two sessions of same owner; initial 2 passes / 1 private capture failure/1unexecuted retained |
| [Recorded unknown across graceful restart](https://github.com/shah-hussain-bangash/ai-security-governance/tree/43a5b4f706a538a4ce918fd02dec812144d64b59/projects/nexus-ai-control/evidence/unknown-restart-803f7fd-2026-12-16/README.md) | One actual owned-launcher stop/start case, original unknown state/receipt/audit and one purchase preserved |10 files; built-in store/stub UI, not in-flight process loss |
| [Worker loss after TLS receiver commit](https://github.com/shah-hussain-bangash/ai-security-governance/tree/864b7cebc4e1a811d21ea28c06a0161f7435247a/projects/nexus-ai-control/evidence/inflight-crash-803f7fd-2026-12-16/README.md) | One abrupt owned-worker termination, natural 60s lease recovery, actual POST 1 / GET 1, one stored purchase and original audit/approval |10 files; one controlled same-host schedule, response-hold/resolver fixture, not power-loss/multi-host/customer/universal exactly-once |

The original packet manifests/files are read at pinned security commits, not overwritten or relabelled. Runtime inputs are checked against 803f7fd: eight product/support subtrees, root Dockerfile/.dockerignore/compose/package/sample-env bytes, schema/release constants and docs-only changes after assessed source. Three 115→116→118 ancestors remain; the original PR119 regression Git blob/canonical current port is preserved. The retained original test extract is public source, not a fresh API download or a claim that PR119 is an ancestor.

## Verify offline in disposable full-history checkouts

Use a fresh candidate checkout and a fresh security-evidence checkout. No package installation, app/database/receiver/provider execution, network request, credential access or file writes are performed by the verifier. Python 3.11+ and Git are sufficient; do not use shallow clones that omit the pinned commits.

```powershell
python projects/nexus-ai-control/evidence/review-entrypoints-803f7fd-2026-12-16/verify.py --security . --application ../nexus-ai-control
```

Run from the security checkout containing this bundle; the application argument points to the candidate checkout. It verifies the bundle's own hashes, all 213 payload files/four manifests at original commits, product source/root inputs, PR119 canonical test, retained matrix counts/cutoff regressions, source/image scan/SBOM bindings, AI pending-label metadata, eight selected application screenshot hashes and the three supplemental outcome records. It reads Git objects with process-only safe-directory settings and makes no Git configuration/ref/index changes.

The 11 retained source guards and seven archive digest receipts agree with the source. Archive-byte verification belongs to original collection: this script does **not** redownload/recompute those ZIP bytes or recover runnable image layers. Source/build identity does not prove identical output from a future image rebuild; mutable repositories/provenance labels still require fresh build/scan receipts. The two original source-bound image paths remain distinct, with original scan dates/DB identities and OPEN findings. Metadata/source/citation agreement is not semantic grounding,  transport attestation or independent security review.

Preassembly API snapshots confirm unchanged main branches, open/unmerged older PRs, two draft current reviews and archived testing. They are dated observations of the **preassembly publication heads**, not live status checks by the offline script. Source-bound CI 49728489635 was rechecked successful with all 11 jobs; no workflow was run or cancelled in this consolidation.

## Decision and holds

Maintainer preservation/scope review of draft [app PR #120](https://github.com/shah-hussain-bangash/nexus-ai-control/pull/120) with [security PR #2](https://github.com/shah-hussain-bangash/ai-security-governance/pull/2) is next, then conditional supersession of PRs #115/#116/#118/#119. No approval, closure, merge, retarget or reviewer assignment is performed here.

Both images **HOLD/all findings OPEN**. Independent supported-remediation/native applicability, English–Arabic references/answers by user decision, full human accessibility, representative operations/key custody/off-host recovery and authorized customer/real-IdP/managed-secret/cloud/production acceptance remain separate and pending. Actual model judgments remain ungraded; no reviewer, labels, scores, waivers or risk acceptance are invented. Existing exact-image availability/APT limitations remain in the original packet.

Primary workspace/schema/state/settings/credentials/services are preserved. No primary upgrade, paid resource or deployment. Testing remains archived with its NEXUS-only proposal in app docs; Cloud/MLOps and System Design drafts remain local. The 216-function catalogue is design scope. Synthetic local/hosted evidence is not production acceptance.
