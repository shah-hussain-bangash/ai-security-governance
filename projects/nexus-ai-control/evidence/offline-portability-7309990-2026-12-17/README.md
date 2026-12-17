# Offline evidence export verification

Product: **7309990cb39bea01586ea3fa5651871504814d56**, tree **fadf8fcc7ac5d3411619328f1faee2bf5fbbb0b9**, schema 12 / console 0.16.2. This adds evidence portability checks only; the product and its previously measured CI, model, image and runtime results are unchanged.

The [receipt](receipt.json) records four completed checks on Python 3.14.8, with **zero unexpected failures and two expected rejections**. The [driver](verify_export.py) uses `git archive` at immutable security packet revision **c459de06b157a643bfe34fbfb2856dee0285f9cb**, exports only the published packet to a newly created temporary folder, and runs its frozen verifier from an empty working directory using Python isolated mode. No application, worker, database, model, build, scanner or dependency installer runs.

| Check | Observed result | Scope |
| --- | --- | --- |
| Export without Git metadata | Exit 0 | All 128 payload hashes and frozen report/image/capture consistency checks passed; application source binding explicitly false. |
| Export plus existing application checkout | Exit 0 | Source bindings passed against the existing application checkout; not a new application checkout or installation. |
| Append one whitespace byte to the exported CI report | Exit 1, expected assertion | Payload hash mismatch rejected before consuming the changed report. |
| Remove one exported screenshot | Exit 1, expected missing-file error | Missing payload rejected. |

The original packet was unchanged. The two mutations affected only the disposable export; all restored payload hashes matched before its exact temporary root was removed. This does not retest browser outcomes, reinspect screenshots, rebuild images or rerun CI. Counts such as 92 hosted browser passes in the verifier output describe retained reports, not 92 tests executed by this driver. The original packet's manifest has 128 payload entries; this sibling record does not change that count.

To reproduce, use local Git and Python, this security checkout with the pinned packet commit available, an application checkout whose product trees match the documented source (including the historical frozen-plan commits), and an existing writable scratch directory. Run from this folder, replacing the paths below. Write the output outside tracked evidence.

```text
python -B verify_export.py --security-checkout <security-checkout> --application-checkout <matching-application-checkout> --scratch-parent <existing-scratch-directory> --output <new-local-receipt.json>
```

Run without `-O`; the frozen verifier uses assertions. The driver rejects optimized invocation and invokes the verifier with `-I -B`, which ignores Python environment configuration and keeps assertion checks enabled. Isolated mode is not an operating-system security boundary. Review and trust the pinned verifier and driver before executing them. No credential is needed for this local archive/check; this is not a fresh remote download or access validation.

The receipt and manifest are unsigned consistency records. The two damage probes demonstrate those specific rejections, not comprehensive adversarial verification or independently trusted build provenance. No qualified independent review was supplied. Both image candidates remain **HOLD**, all findings **OPEN**, all 14 release gates unaccepted, and independent English–Arabic review **PENDING BY USER DECISION**. Human accessibility/security, representative operations/custody and authorized customer/IdP/managed-secret/cloud/production acceptance remain pending. Synthetic local evidence is not production acceptance.

Next required decision remains maintainer preservation/scope review of [application draft #120](https://github.com/shah-hussain-bangash/nexus-ai-control/pull/120) and [security draft #2](https://github.com/shah-hussain-bangash/ai-security-governance/pull/2), including conditional supersession of older PRs. No merge, primary upgrade, paid resource or deployment is authorized by this record.
