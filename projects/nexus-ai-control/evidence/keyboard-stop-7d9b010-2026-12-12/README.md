# Procurement keyboard rejection and pending cancellation

Assessed application **7d9b010ccf1f366c03af475cf9291d08a00dfe60**, schema 12/console 0.16.2, executed documentation checkout ca75a11237a081e34ffda2d6d9bf4d4c356b202d. Product runtime/build/dependency inputs and 14 production assets are unchanged. [Application draft PR120](https://github.com/shah-hussain-bangash/nexus-ai-control/pull/120). Existing 11-job CI run 48946709803 and image evidence retain original source/date/scope; no new product/CI/image/model/native/load/backup run.

## Observed final cases

**6 passed, 0 failures/errors/skips**, 139.88s pytest suite duration, not purchase latency/SLO. Three outcomes at 320x1000 CSS px in light/dark: independent workflow rejection, exact-purchase rejection, requester cancellation while purchase awaits business approval. Local requester/reviewer sign-in/navigation and all form/review/control inputs use page keyboard only. Native selects use type-ahead with 60ms inter-key input delay followed by Tab and exact-label assertion. No locator click/focus/fill/select/scroll helpers; app-managed focus remains. Outcome framing waits for 12 stable scrollY animation frames, then uses keyboard input. The existing 1.2-second worker observation wait is retained; clocks/poll intervals are not forced.

| Boundary | Final run | Purchase action/approval | Actual stored effects/audit |
| --- | --- | --- | --- |
| Workflow rejection | rejected | no purchase admitted/no purchase approval | one supplier result/call; independent workflow rejection event |
| Purchase rejection | failed | rejected action and approval; zero attempts | one supplier result/call; independent approval.rejected/action-stopped audit; no purchase execution |
| Pending cancellation | cancelled | cancelled action and pending approval; zero attempts | one supplier result/call; requester agent_run.cancel audit; later output cancelled; no purchase execution |

Each separate fixture preserves exact immutable workflow hash, earlier completed checkpoints and synthetic purchase arguments where admitted. Read-only SQL and MockBusiness stored results/calls verify no purchase result, no execution.started/verified for that purchase and no page errors. A natural separate OS worker runs; no API fixture admission, direct SQL writes or worker-function calls. MockBusiness storage is not an independent external receiver. Cancellation was measured before dispatch/approval; it does not prove undo of sent/uncertain effects or universal future prevention. Cases overlap earlier fixtures and must not be summed into unique-operation totals.

## Retained failure and open native-keyboard issue

Initial **3 passed/1 failed/0 errors/skipped**, with **2 cancellation combinations unexecuted**, not skipped. Dark purchase-rejection failed before admission: Home/Arrow agent selection stayed Supplier Scout, despite required Procurement Atlas option presence being asserted. Both as-run probes/reports remain. This repeats the earlier completion-probe trace, showing an option-readiness wait alone did not resolve the behavior.

[UI-KEYBOARD-AGENT-HOME-001](open-keyboard-finding.json) remains **OPEN**. Passing native type-ahead routes do not close Home/Arrow selection, establish a product root cause/fix or grant full keyboard acceptance. Earlier readiness-corrected passes retain their actual observations and are not proof this issue was fixed. Follow-up needs selected-value/focus/event evidence and qualified native-control/manual review.

[Validation](validation.json) and raw [initial](initial.xml)/[verified](verified.xml) JUnits retain exact cases, effects and preparation results. Twelve selected decision/outcome images have source/14-asset receipts in application docs; [nine selected visual reviews](visual-review.json) retain scroll/viewport limits. Three light decision images were not manually inspected; other 16 captured images are not published. Existing captures/packet hashes remain unchanged.

## Remaining gates and preservation

Full human keyboard, Home/Arrow native selection, keyboard-only uncertain recovery, actual zoom/device, complete visible focus/contrast, screen-reader/dynamic-announcement and independent accessibility acceptance remain pending. Independent English–Arabic reference/answer review stays pending by user decision. Both images HOLD: default 58 High/68 Medium/12 Low/55 Negligible; experimental 187 Medium/6 Low. No suppression, waiver, VEX/risk acceptance, native-provenance or supported-remediation closure.

Both owned fixture trees were removed after API/worker cleanup; reports/probes remain. Primary installation/schema/state, existing credentials/settings/services, mains and archived testing status remain unchanged; other-project drafts stay local. No merge, upgrade, paid resource or deployment. Synthetic automated observations are not independent or production acceptance. [Manifest](manifest.json) hashes all packet files except itself.
