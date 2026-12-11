# Current default-image High vendor review — 11 December 2026

[All 58 package/advisory rows](vendor-review.json) · [Older complete-matrix comparison](matrix-coverage-delta.json) · [Validation](validation.json) · [Six local identifier probes](local-image-identifiers.json).

This fresh vendor-table review covers all 17 advisories in the retained **76255f28b16475fdd494cb01539d8ca243ada7ce** default-image scan. The hosted checkout is **6b50f3ac59e5eb6b5bcd83fbb36d052a35f1e754**. The earlier complete 409cf90 matrix covered 16 advisories/57 High matches; its dated records remain unchanged. One additional match identity is CVE-2026-148636 against perl-base 5.40.1-6+deb13u1. Intervening scans/partial vendor follow-ups already recorded it; this closes complete-matrix coverage, not a newly discovered vulnerability.

Default build identifier: `sha256:952f6feba90fb05ba52d7286f8a9f31c66e8859cde7d8d7bb01d091c122319db`. The current packet records separate configuration/manifest IDs, exact SBOM/scan hashes, Grype 0.122.1 and database v6.1.10 built 11 December 06:24:32 UTC. No new image build, scan, package update or application test was run for this evidence-only follow-up. Runtime/schema/dependencies remain those of the current assessed candidate.

All 17 official Debian pages returned HTTP 200. All 58 comparison strings match relevant source-package Trixie rows listed vulnerable; no fixed Trixie status row was shown. Fifteen advisories have a no-dsa policy, one postponed, and CVE-2026-148636 has no parsed Trixie policy marker. None of these policies is risk acceptance. Every scanner severity and fix record is preserved OPEN. Configured APT candidates, Debian version ordering and installed supported fixes remain unverified.

| Source mapping | High matches | Advisories | Comparison strings |
| --- | ---: | ---: | --- |
| acl | 2 | 2 | 2.3.2-2 |
| gcc-14 | 6 | 2 | 14.2.0-19 |
| glibc | 4 | 2 | 2.41-12+deb13u6 |
| ncurses | 4 | 1 | 6.5+20250216-2 |
| perl | 3 | 3 | 5.40.1-6+deb13u1 |
| sqlite3 | 3 | 3 | 3.46.1-7+deb13u2 |
| util-linux | 36 | 4 | 2.41.5-0+deb13u1 |

## Added advisory and applicability limits

[Debian CVE-2026-148636](https://security-tracker.debian.org/tracker/CVE-2026-148636) lists the matching Perl source version as vulnerable and the unstable Perl source as unfixed. The affected CPAN::Meta::YAML input-processing path still requires exact-image module and ingress review. A separate libcpan-meta-yaml-perl fix in sid is not an installed Perl/Trixie remedy. The perl-base source-family match does not establish module presence or exploitability.

Of 58 rows, ten use an explicit SBOM sourceVersion; the remainder compare the binary-version string and retain that limitation per row. Four util-linux advisory rows use one binary-name source fallback. No module, locale, SQL compile-option, helper capability, compiler/header, reachability or privilege prerequisite was measured here. Fixed rows for other releases and fixed-version markers remain separate; they do not establish an installed supported Trixie backport. Independent applicability and native provenance review remains pending.

## Local identity check

The earlier local check queried only the two recorded build identifiers. This follow-up queried each build identifier, SBOM configuration image ID and SBOM manifest digest separately: six read-only lookups, all returned not found. A new empty task Docker configuration was used. No pull, build, container or service change occurred. This is failed identifier lookup evidence; it does not prove vulnerable files absent. Exact-image filesystem/module/alternatives checks remain skipped. These identifiers are not interchangeable and no external registry availability/deployment is claimed.

## Integrity and review

The current scan and SBOM bytes were matched to their committed receipts before retrieval. Every High match identity and scanner fix record was reconciled, all 17 fresh response hashes checked, and every relevant source/version row verified. Six mutated evidence controls rejected missing/duplicate rows, altered scanner fix, stale source, wrong response hash and wrong source mapping. These are offline evidence-integrity controls, not application security tests. Public JSON retains technical table facts and response hashes/times; raw HTML is retained locally for parser review.

**Both default and experimental image paths remain HOLD.** Zero suppressions, waivers, accepted dispositions or finding closures. Qualified independent security/native, English–Arabic and accessibility review, customer identity/secrets/cloud acceptance and production acceptance remain pending. No merge, primary environment/schema upgrade, paid resource or deployment. Only NEXUS evidence changed; testing stays archived with its proposed update in the application repository; Cloud/MLOps and System Design drafts remain local.
