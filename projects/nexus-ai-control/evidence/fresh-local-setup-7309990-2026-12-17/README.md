# Fresh local setup at the current procurement revision

Product **7309990cb39bea01586ea3fa5651871504814d56**, tree **fadf8fcc7ac5d3411619328f1faee2bf5fbbb0b9**, schema **12** / console **0.16.2**. This is a new disposable Windows setup measurement at the same product revision as retained CI run 49985034481, not a relabel of earlier 389e63a setup. The application product is unchanged.

All **8 setup stages completed with exit 0**. [Setup report](setup-report.json) records each stage duration and the freshly installed distributions. The clone was from the existing local Git repository using `--no-local --no-checkout`, followed by an exact detached checkout: it was not a GitHub network clone. No ignored environment, credential, database or dependency directory was copied. A new Python environment, empty task-owned package configuration/caches and public registries were used. Existing installations/settings/services were preserved.

The documented `npm run setup` installed runtime requirements and locked frontend dependencies, built the production frontend and initialized only the new disposable schema-12 state. The in-process API smoke observed anonymous denial, built production index/SVG delivery, exact-request approval requirement, self-approval denial, independent reviewer approval, queued execution, one stored MockBusiness calls-ledger row, a verified action and the expected saved audit events. This smoke does not directly assert an independent receiver purchase table and does not start or restart an OS worker. Separate existing receiver/OS-process/recovery/UI evidence retains its own scope.

| Check | Observation |
| --- | --- |
| Setup stages | 8 passed; 0 failed; no stage skipped |
| Python dependency consistency | `pip check` passed in the new environment |
| Read-only npm audit | COMPLETED_NO_REPORTED_FINDINGS; reported counts `{"critical": 0, "high": 0, "info": 0, "low": 0, "moderate": 0, "total": 0}` |
| Fresh production assets | 14 hashed; equality with current captured build: **True** |
| Tracked source | Unchanged after setup/smoke/audit |
| Cleanup | Exact new checkout and its task-owned caches/configurations removed; no reparse points traversed |

[Dependency checks](dependency-checks.json) and [raw npm report](npm-audit.json) retain the service snapshot and full findings. The npm service does not expose an advisory database version. This covers the locked frontend tree including development/build dependencies, not shipped-bundle exploitability or final-image security. No audit fix, upgrade, suppression or accepted risk was applied. Installed distribution metadata and `pip check` are not native build provenance or a Python vulnerability scan. Matching asset bytes do not imply the complete UI suite was rerun in this new backend installation.

[Setup protocol](protocol.json) and [dependency protocol](dependency-protocol.json) bind the driver bytes before their respective executions. Stage durations describe this one local attempt with empty task-owned caches, not capacity, accepted latency, SLO, RPO or RTO. Raw setup stdout/stderr were not published or retained because initialization prints development credentials. The report's `setup_warnings` fields search setup **stdout only**; false does not establish warning absence in stderr. Original hosted/build/TestClient warnings remain in their original records. Generated credentials were handled in memory; the new environment/databases remained private until [cleanup](cleanup.json). No private database, key, session, password or authentication state is included.

## Reproduction and verification

The normal user path remains a new checkout at `7309990cb39bea01586ea3fa5651871504814d56`, a new `.venv`, then `npm run setup`. The measured runner is also supplied for audit: `setup-runner.py --workspace <workspace>` expects a source checkout at `outputs/nexus-procurement-candidate` inside that workspace, an existing `work/forced-surface-fresh-setup-7309990-20261217` protocol directory and no existing child checkout. The dependency runner retains those explicit audit-workspace paths. These are the actual measured drivers, not a universal one-command installer; review them before use. They access public registries. Raw initialization output must stay private.

Run `python -B verify.py` from this packet to check its manifest/report/protocol/cleanup consistency offline. Optionally pass `--application-checkout <matching-checkout>` to bind the eight runtime trees and 14 selected inputs. Verification rechecks retained evidence; it does not execute setup, install dependencies or rerun application tests. The manifest/receipt are unsigned, not independently trusted provenance.

Both image candidates remain **HOLD**, all findings **OPEN**, all **14 release gates remain unaccepted**, and independent English–Arabic review remains **PENDING BY USER DECISION**, with no reviewer appointed/contacted or model resampling. No image rebuild/scan or model run was performed. Human accessibility/security, native provenance, representative load/recovery/key custody/off-host and separately authorized customer/real-IdP/managed-secret/cloud/production acceptance remain pending. No merge, primary upgrade, paid resource or deployment. Synthetic local acceptance is not production acceptance. Next: maintainer preservation/scope review of draft app PR #120/security PR #2 and conditional disposition of older overlapping PRs.
