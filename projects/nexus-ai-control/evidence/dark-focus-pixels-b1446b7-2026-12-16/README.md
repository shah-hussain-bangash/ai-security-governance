# Selected dark-focus pixel observations — 16 December 2026

Product **b1446b761433e6b5e4e0bcd75f51127e37aa7c4b**, schema **12** / console **0.16.2**. Revised protocol frozen/pushed at **9a835bd2c066a69550effad28a205eb4a981dec8** before execution; initial frozen protocol **a00efdb1da4738b85cacd7ddfaba5afdf12a3e96** and its two guard failures stay preserved. [Raw observations](observations.json) · [original/revised reports](revised/results.xml) · [capture hashes/labels](capture-receipt.json) · [source/assets](source-binding.json) · [offline PNG/hash verifier](verify.py).

## Result and measurement correction

Initial: **0 passed / 2 measurement-guard failures / 0 errors / 0 skips**. Close sampling completed within each case, then Cancel selected pixels differed from CSS colour:320 bottom112, 227, 252 vs CSS117, 233, 252; 1440 right112, 229, 252 vs CSS117, 233, 252. Those guards did not establish a contrast-threshold failure, dark product defect or exact rasterisation cause. They are not hidden or relabeled as passes.

Revised: **2 passed / 0 failures / 0 errors / 0 skips**, Chrome **159.0.8154.59**, Pillow **13.0.0**, viewport 320/1440 ×1000, DPR 1. Same product, controls, keyboard/state/geometry guards, reference fixture and raw 3:1 threshold. The revised protocol records rendered midpoint colour and computed CSS colour separately. This changes a measurement assumption, not product code. The browser version is this run's observed version, not transferred from earlier158.x evidence or an upgrade performed by this task.

| Width | Control | Rendered cue / original adjacent minimum | CSS cue / original adjacent minimum | CSS cue / reference-under-cue minimum |
| ---: | --- | ---: | ---: | ---: |
| 320 | close | 10.200306 | 10.200306 | 10.188809 |
| 320 | cancel | 10.119801 | 10.648249 | 11.163282 |
| 1440 | close | 10.858138 | 10.858138 | 10.858138 |
| 1440 | cancel | 10.412126 | 10.787246 | 10.981619 |

All 48 selected comparisons at 16 nominal cardinal points exceed 3 without rounding before assertion. The lowest rendered-cue/original-neighbour observation is **10.119800807838:1**. These are not 48 tests or a whole-gradient minimum. The four cardinal samples omit corners and most perimeter pixels; they do not establish all-control, text, AA, clipping/occlusion, forced-colour, focus-area, screen-reader or full human accessibility acceptance.

## Pair method and limits

Sign-in, navigation, dialog opening and Close/Cancel traversal are keyboard-only; direct mouse/focus/form helpers are blocked. Framework-managed focus is allowed. Original focused PNG is captured first. A temporary local measurement style then hides only authored outline colour/shadow, with unchanged focus, rectangle and viewport. The original computed snapshot is restored. Reference PNGs are controlled measurement fixtures, not unmodified product appearance. Cue sample must differ from reference; decoded PNG alpha 255 is not claimed to prove fully painted CSS stroke opacity. Original PNG bytes remain unedited; Pillow reads pixels only.

The [W3C informative non-text contrast explanation](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) describes 3:1 adjacent-colour contrast and cautions that screenshot anti-aliasing can differ from CSS/user-agent colours. We retain the CSS/rendered distinction and record the three comparisons separately. This illustrative sample is **not normative WCAG conformance**. Full dark-gradient/perimeter and full accessibility acceptance remain pending. Prior plain-surface dark unsupported-gradient guards stay historical, not product failures or newly accepted broad coverage.

Each revised case asserts no run admission, business calls 0, Escape returns focus, no page errors and reference style removed. Fresh local production builds match all 14 b1446b7 asset hashes; existing chunk-size warning remains. No frontend test matrix, hostedCI, image scan or model rerun occurred. Both exact owned disposable browser fixture roots were removed after recording; fixture-managed API/worker/browser lifetimes were closed, with no broad process/port shutdown or primary state/service changes.

## Review and release boundaries

The offline verifier requires Git/Python/Pillow 13.0.0; it installs nothing and opens no browser/app/network/database. It checks committed file hashes, frozen protocol bytes, unchanged runtime inputs, original/revised counts and all 48 comparisons against the retained PNG pixels. These are unsigned consistency checks, not independent attestation or another browser run. Eight revised images were viewed individually:four original focused/four explicitly controlled references. Initial eight are retained/hash-inventoried, not all claimed inspected.

Product 8subtrees/root inputs remain b1446b7, with existing CI/images at original source/date. Both images HOLD, all findings OPEN. Qualified native/security remediation, independent bilingual/semantic model review by user decision, human/AT accessibility, representative operations/key custody and authorized customer/real-IdP/managed-secret/cloud/production gates remain pending. Next decision:maintainer preservation/scope review of draft app PR #120 with security PR #2. No older PR merged/closed/retargeted or reviewer assigned. Testing stays archived with NEXUS-only app-doc proposal; Cloud/MLOps and System Design stay local. No merge, primary upgrade, paid resource or deployment. Synthetic observations are not production acceptance.
