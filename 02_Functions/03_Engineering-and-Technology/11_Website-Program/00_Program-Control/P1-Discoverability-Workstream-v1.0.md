# VAULT PACKET C — P1 DISCOVERABILITY WORKSTREAM

**Packet ID:** `ENG-CTOPOD-20260820-01-C`
**Addressed to:** Vault Agent
**Destination:** `02_Functions/06_Business-Sales-and-GTM/Marketing-Discipline/Company-Narrative/Website-Dev/00_Master-Tracker/`
**Write mode:** New versioned workstream; no canonical write

## Intended filename

```text
P1-Discoverability-Workstream-v1.0.md
```

## Workstream state

The public website is crawlable and eligible for conventional search and AI-search support links. The correct strategy is not speculative `llms.txt`, hidden text, keyword stuffing, or schema volume. The high-leverage system is a first-party entity, evidence, freshness, measurement, and citation layer.

### Implemented in P1.1

| Capability | Implementation state |
|---|---|
| Entity graph | Shared Organization, SoftwareApplication, and BreadcrumbList JSON-LD builders are wired for Academy, Edu OS, Distributor OS, MindFleet, and Proof. |
| Sitemap freshness | Shared canonical route manifest emits 13 canonical www URLs with meaningful `lastmod` values. |
| IndexNow | Fail-closed `npm run indexnow:submit` submits canonical URLs only when `INDEXNOW_KEY` is explicitly provided. |
| Key file | Runtime endpoint serves `/<INDEXNOW_KEY>.txt` without committing the secret. |
| Header hardening | HSTS, nosniff, SAMEORIGIN, strict-origin referrer policy, and permissions policy are applied at the server boundary. |
| Fly binding | Runtime container explicitly sets `HOST=0.0.0.0`, `HOSTNAME=0.0.0.0`, and `PORT=8080`. |

### Verification state

Local lint, tests, production build, sitemap generation, rendered Academy verification, JSON-LD extraction, header checks, canonical redirect checks, key-file checks, and analytics endpoint checks passed. P1.1 production deployment and IndexNow submission remain pending OpenCode evidence and must not be marked complete without that evidence.

### Operational SEO/AIO/GEO backlog

Search Console and Bing Webmaster Tools ownership, production GA4 verification, sitemap submission, IndexNow production submission, and citation/grounding measurement remain operational tasks outside the repository. The site should grow a small set of answer-ready first-party pages for Governance-First AI, MindFleet Academy, Edu OS, Proof, and Company/Founder authority. These pages must use stable headings, explicit evidence boundaries, descriptive internal links, and visible review dates where status changes.

The site should preserve the current crawler policy, including `OAI-SearchBot`, and should not add unverified AI-specific markup. Structured data must reflect visible claims only.

## Evidence references

- `Docs/p1-seo-geo-aio-audit-2026-08-20.md`.
- `Docs/p1-1-verification-2026-08-20.md`.
- Website commit `dcf9910`.

## Assertion gate

Expected target count before write: `0` for `P1-Discoverability-Workstream-v1.0.md`. Abort if a discoverability workstream already exists under another authoritative path; reconcile before creating a duplicate.
