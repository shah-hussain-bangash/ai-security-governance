# Default image High-finding review — 10 December 2026

Application source `a93b255b2129d9588d2557cfd59d932798e9e5b1`, actual CI checkout `0bd26925b437d4bdc0ff662972e78bfc49499b1b`, default image `sha256:7d2a7d95b839611e0a15b789081a1a0e80073582d1821db75a82fae394b254b1`. [Exact rows and source hashes](default-high-review.json) · [Raw scan](default/vulnerabilities.json) · [Build record](default/build-evidence.json).

The current scan has 57 High package/advisory matches across 21 package records and 16 CVE identifiers. Each raw row remains present with its original severity. Every High row's scanner fix metadata is `wont-fix` with no listed fixed version for this distribution namespace. That is a scanner/vendor-feed classification; it does not accept organizational risk or prove that no future supported vendor update can exist.

| Package family | Package/advisory matches | Distinct High CVEs |
| --- | --- | --- |
| gcc | 6 | 2 |
| ncurses | 4 | 1 |
| perl | 2 | 2 |
| glibc | 4 | 2 |
| sqlite | 3 | 3 |
| util-linux | 36 | 4 |
| acl | 2 | 2 |

## Current vendor and applicability scope

The default runtime probe reports SQLite 3.46.1; inventory identifies Debian `libsqlite3-0` 3.46.1-7+deb13u2. On 10 December the Debian tracker still lists that Trixie package vulnerable for [CVE-2026-119373](https://security-tracker.debian.org/tracker/CVE-2026-119373), [CVE-2026-119379](https://security-tracker.debian.org/tracker/CVE-2026-119379) and [CVE-2026-119374](https://security-tracker.debian.org/tracker/CVE-2026-119374), with no DSA planned in its current notes. Fixed versions shown for Forky/Sid or upstream are not proof of an installed supported Trixie backport.

The advisories respectively concern an FTS5 prefix-merge path, session changeset application and an FTS5 secure-delete path. Current-image compile flags, exact native inputs, exposed paths and attacker prerequisites still require assessment. The ordinary synthetic API/recovery checks do not establish absence or exploitability of those paths. Earlier image observations about compiled features or missing modules are not reused here.

For [CVE-2026-102010](https://security-tracker.debian.org/tracker/CVE-2026-102010), the tracker still lists installed GCC 14.2.0-19 in Trixie as vulnerable and documents fixes in newer distributions, with a Trixie no-DSA note. The issue concerns a particular libstdc++ priority-queue operation; a package match does not establish that NEXUS or a native dependency reaches that operation. Current loaded-file/function/build provenance and independent review remain necessary. The experimental Ubuntu's 40-file manifest is a separate runtime and is not the default image's native provenance.

Other High families retain their full row-level inventory and vendor URLs in the JSON. No current-image absence, remediation, whole-family non-applicability or independent review is claimed for Perl, ncurses, libc, ACL or util-linux. The verified default non-root probe is a bounded runtime control, not deployed host/network/capability acceptance. Do not carry older PR115/116/118 technical dispositions forward solely because a package name or advisory resembles an older row.

## Next review decision

Adoption HOLD. Assign independent owners to exact default native-path/build-input review and the remaining conditional utility/module findings; track supported Trixie fixes and fresh rebuild/scan evidence when available. Current scanner/database identity remains the 10 December Syft 1.57.2/Grype 0.122.1 v6.1.10 scope in the build record. No source package was replaced, finding suppressed, severity changed, waiver invented, primary database upgraded, merge or deployment performed.
