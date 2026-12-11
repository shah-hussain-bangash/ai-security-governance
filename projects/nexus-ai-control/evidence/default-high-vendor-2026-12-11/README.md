# Default-image High advisory vendor review — 11 December 2026

[Complete row-level matrix](vendor-review.json) · [Integrity/coverage validation](validation.json).

This extends the earlier selected SQLite/GCC vendor checks to **all 16 advisories represented by 57 High package/advisory matches across 21 binary packages** in the retained default-image scan. Fresh official Debian tracker facts are joined to the original scan/SBOM identities; nothing is rescanned or relabelled as a new image result.

Assessed application `409cf909b45505c3028e57ade63c28e815c6a32c`; actual image checkout `952e2d825e3da0154e4bebfb84565f2139e61e07`; default local image `sha256:8d591d4bed0c739704ccbda72723ff4e6254180109bc6cd96809620db4a75315`. The original scan is dated **10 December**, Grype 0.122.1 / database v6.1.10 built 2026-12-10T06:26:23Z. The matrix retains exact scan/SBOM hashes, database archive identity and the security evidence revision. Today's activity is a **vendor table review only**; runtime, dependencies, image contents and scanner database were not changed or re-assessed.

## Observed vendor state

All 16 pages returned HTTP 200 and parsed target-source Trixie rows. Every stored High match has an exact comparison-string match to a vendor row listed vulnerable; no fixed Trixie row appeared. Fifteen advisories have a `no-dsa` tracker policy and one has `postponed`. These codes are not application risk acceptance, severity downgrades or finding suppression. All 57 scanner severities/fix records remain intact and OPEN.

**No configured repository candidate query or Debian version ordering was performed.** Where explicit SBOM sourceVersion is present it is used; otherwise the recorded binary-version string is compared and that limitation is marked per row. One package uses a binary-name source fallback, explicitly identified. Source-family/package metadata correlation does not prove native build provenance, affected executable/module presence or application exploitability. The nine util-linux-related binaries produce repeated advisory matches; 57 is not a count of unique CVEs or independently demonstrated exploitable paths.

Other-distribution status rows and fixed-version markers are retained separately. A table may call an older release fixed when its fixed-version row says not affected; that is not proof of an installed patch. For example, the older Bookworm status for several util-linux issues does not establish a supported Trixie remediation. Fixes shown for other releases/upstream are not installed Trixie updates. Consult the linked vendor entry for its exact current scope.

| Source package mapping | High matches | Unique advisories | Recorded version string(s) |
| --- | ---: | ---: | --- |
| acl | 2 | 2 | 2.3.2-2 |
| gcc-14 | 6 | 2 | 14.2.0-19 |
| glibc | 4 | 2 | 2.41-12+deb13u6 |
| ncurses | 4 | 1 | 6.5+20250216-2 |
| perl | 2 | 2 | 5.40.1-6+deb13u1 |
| sqlite3 | 3 | 3 | 3.46.1-7+deb13u2 |
| util-linux | 36 | 4 | 2.41.5-0+deb13u1 |

## Per-advisory evidence

Each entry records the retrieval UTC timestamp, HTTP status, raw response SHA-256 and available response headers. Raw HTML is retained privately for parser review; public JSON includes targeted technical table facts, not copied advisory descriptions. Vulnerable/fixed release status and fixed-version markers are distinct fields.

| Official vendor entry | Source | Matching Trixie version | Vendor policy |
| --- | --- | --- | --- |
| [CVE-2025-69720](https://security-tracker.debian.org/tracker/CVE-2025-69720) | ncurses | 6.5+20250216-2 | no-dsa |
| [CVE-2026-102010](https://security-tracker.debian.org/tracker/CVE-2026-102010) | gcc-14 | 14.2.0-19 | no-dsa |
| [CVE-2026-119373](https://security-tracker.debian.org/tracker/CVE-2026-119373) | sqlite3 | 3.46.1-7+deb13u2 | no-dsa |
| [CVE-2026-119374](https://security-tracker.debian.org/tracker/CVE-2026-119374) | sqlite3 | 3.46.1-7+deb13u2 | no-dsa |
| [CVE-2026-119379](https://security-tracker.debian.org/tracker/CVE-2026-119379) | sqlite3 | 3.46.1-7+deb13u2 | no-dsa |
| [CVE-2026-146837](https://security-tracker.debian.org/tracker/CVE-2026-146837) | glibc | 2.41-12+deb13u6 | no-dsa |
| [CVE-2026-146838](https://security-tracker.debian.org/tracker/CVE-2026-146838) | glibc | 2.41-12+deb13u6 | no-dsa |
| [CVE-2026-54369](https://security-tracker.debian.org/tracker/CVE-2026-54369) | acl | 2.3.2-2 | no-dsa |
| [CVE-2026-54370](https://security-tracker.debian.org/tracker/CVE-2026-54370) | acl | 2.3.2-2 | no-dsa |
| [CVE-2026-76642](https://security-tracker.debian.org/tracker/CVE-2026-76642) | util-linux | 2.41.5-0+deb13u1 | no-dsa |
| [CVE-2026-78408](https://security-tracker.debian.org/tracker/CVE-2026-78408) | util-linux | 2.41.5-0+deb13u1 | no-dsa |
| [CVE-2026-78409](https://security-tracker.debian.org/tracker/CVE-2026-78409) | util-linux | 2.41.5-0+deb13u1 | no-dsa |
| [CVE-2026-78410](https://security-tracker.debian.org/tracker/CVE-2026-78410) | util-linux | 2.41.5-0+deb13u1 | no-dsa |
| [CVE-2026-82560](https://security-tracker.debian.org/tracker/CVE-2026-82560) | perl | 5.40.1-6+deb13u1 | no-dsa |
| [CVE-2026-9538](https://security-tracker.debian.org/tracker/CVE-2026-9538) | perl | 5.40.1-6+deb13u1 | postponed |
| [CVE-2026-95619](https://security-tracker.debian.org/tracker/CVE-2026-95619) | gcc-14 | 14.2.0-19 | no-dsa |

## Applicability work still required

- **acl:** Check which affected pathname/recursive ACL operations are present and whether a privileged caller can act on attacker-controlled paths; source ABI/backport compatibility needs review.
- **gcc-14:** Resolve actual native compiler/header inputs and libstdc++ affected-call reachability for heap erase/aligned allocation; a source-family match is not a measured vulnerable call.
- **glibc:** Verify current-image locale/charset support, catopen conversion paths and control of environment/catalog inputs; no locale or native call probe was performed here.
- **ncurses:** Verify whether the affected infocmp executable exists in this exact image and whether untrusted input reaches it; library package matches alone do not establish that path.
- **perl:** Verify Archive::Tar/Pod::Text module presence and hostile archive/POD ingress in this exact image; perl-base metadata is not proof that every source-package module is installed.
- **sqlite3:** Inspect exact FTS5/session build options and application/native ingress for untrusted SQL/database/changeset inputs. Version strings alone do not establish build flags or reachability.
- **util-linux:** Check the affected mount/nsenter helpers, capabilities/setuid state, fstab and namespace/kernel prerequisites in an authorized disposable image. Do not infer them from unrelated library matches.

These are review questions, not negative exploitability findings. No vulnerability payload, container execution, module-presence probe, capability inspection, compiler/header recovery or live purchasing endpoint was exercised today. Prior source/image probe results retain their own scope. Independent applicability/security review and supported remediation verification remain pending. Experimental Ubuntu findings, selected native publisher bindings, qualified bilingual/accessibility review and customer/production acceptance remain separate gates.

## Validation and parser correction

The first reader stopped on blank source-package continuation cells. No completed result was published from that attempt. The corrected reader carries the preceding source forward for blank cells and rejects a continuation without a source. All pages were retrieved again into a separate task folder. Full original/current High-row identity sets, original fix records, source/SBOM hashes, all 16 response hashes and every exact vendor mapping were checked. The fixed-version table was also reconciled from the same retained responses. The validation receipt records the earlier parser failure and final coverage; no application or scan pass is inferred from it.

**Adoption HOLD.** This review does not close a finding or grant risk acceptance. No dependency upgrade, native rebuild, primary schema upgrade, merge, deployment, paid resource or changes to existing credentials/databases/settings/services. Only NEXUS evidence is updated; Cloud/MLOps and System Design drafts remain local.
