# AI Security and Governance

Security controls, governance responsibilities, supporting evidence and open gaps across 14 development projects.

Each project name below opens its security and governance review in this repository. Reviews contain concise implementation notes, source references, existing security-test coverage and remaining work.

**Initial review:** 1 December 2026. This is a focused source review. Application security tests were not run for these documents; deployed enforcement and production readiness are not established by the inventory.

**NEXUS update — 5 December 2026:** [Candidate daemon removal and recovered provenance verification](projects/nexus-ai-control/README.md) at `8036015`: all11 [CI jobs passed](https://github.com/shah-hussain-bangash/nexus-ai-control/actions/runs/47494953656), local image/recovered-HTTP checks passed, and the controlled scan removed one Go finding. Fresh PDFium checkpoint verification passes with negative controls; exact native headers remain unproven. Fresh hosted feed reports189 candidate Medium and55 default High rows, kept separate from local comparison. Adoption stays on hold; PR unmerged and existing portal unchanged.

## Development projects

1. [finagent-enterprise](projects/finagent-enterprise/README.md)
2. [nawa-document-intelligence](projects/nawa-document-intelligence/README.md)
3. [nexus-ai-control](projects/nexus-ai-control/README.md)
4. [aviation-intelligence-nexus](projects/aviation-intelligence-nexus/README.md)
5. [DataNexus-AI-Enterprise](projects/datanexus-ai-enterprise/README.md)
6. [Healthcare-Operations-AI-Platform](projects/healthcare-operations-ai-platform/README.md)
7. [ENTERPRISE-AI-PRODUCTION-SYSTEMS](projects/enterprise-ai-production-systems/README.md)
8. [AI-Edge-Semiconductor-Career-Projects.](projects/ai-edge-semiconductor-career-projects/README.md)
9. [IndustrialAI-Sentinel](projects/industrialai-sentinel/README.md)
10. [dubai-property-developers](projects/dubai-property-developers/README.md)
11. [SupplyPilot-AI](projects/supplypilot-ai/README.md)
12. [uae-banking-ai-control-platform](projects/uae-banking-ai-control-platform/README.md)
13. [Android-Mobile-Applications-Development](projects/android-mobile-applications-development/README.md)
14. [AI-Projects-Development](projects/ai-projects-development/README.md)

## How to read the reviews

- **Source inspected:** relevant implementation was read; runtime enforcement is unverified.
- **Documented:** the source project describes a control; deployment and test results require separate evidence.
- **Tests present:** relevant existing checks were inspected, not executed here.
- **Historical run documented:** the cited project records a prior run; its date, version and environment limit the claim.
- **Partial, planned or unverified:** a gap, scope limit or unresolved implementation status remains.

[Review method and governance categories](docs/review-method.md) · [Prompt for a project chat](docs/project-review-prompt.md)

## Repository scope

Publish security and governance review documents and sanitized supporting evidence. Keep application source, general feature documentation, credentials, private keys, runtime databases and personal records in their appropriate protected locations. Project source references appear inside each review.

This portfolio does not claim security certification, legal compliance or an approved production release.
