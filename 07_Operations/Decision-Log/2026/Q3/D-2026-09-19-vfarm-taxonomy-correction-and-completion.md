# D-2026-09-19 — V-Farm Taxonomy Correction and Completion

## Context

V-Farm was birthed and built under `03_Verticals/09_V-Farm/` — but its own signed engagement documents
(V-Farm-Engagement-Terms-v1.0, [[D-2026-09-16-va5-investment-vfarm-engagement]]) always said it was a
**bespoke build for VA5**, delivered under engagement/SoW terms, VA5-supplied specs and IP. It was not a
resellable, capitalised product configuration of the Quintuple platform. The `03_Verticals/` home was a
structural misclassification the vault's own taxonomy had not yet drawn the line to catch.

## Decision

1. **Adopt the client-engagement-vs-platform-vertical taxonomy** as canonical
   (`[[Client-Engagements-vs-Platform-Verticals-v1.0]]`, **locked**). The deciding test is
   **the sale test**: would the Founder sell this finished build to a second unrelated client
   as-is? Yes → platform-vertical candidate (run the Vertical-Activation-Framework). No → client engagement.
2. **Reclassify V-Farm** from `03_Verticals/09_V-Farm` → **`10_Client-Engagements/V-Farm`**,
   and its PMO from `07_Operations/Vertical-Operations/V-Farm` → **`07_Operations/Client-Operations/V-Farm`**.
   Physical move only; no content/filename change. All `vault_path` frontmatter updated; inbound wikilinks
   swept vault-wide (zero dangling).
3. **VF-07 complete** — V-Farm-Execution-Register-v1.0 seeded **living**, mirroring the
   SRS register's own signed disposition table (112 items: 62 Full + 15 Partial + 35 Deferred;
   **77 in-scope**, ~74 Done, 3 not-started hw-gated, 5 open items each carrying its already-logged
   Founder disposition). PMO-Master-Index VF-07 row → living.
4. **Completion status:** V-Farm build-phase is **substantially complete** pending the staging
   deploy — recorded as an operational blocker in VF-07, **not** as an SRS item.

## Root Cause / Rationale

- The folder never fit the platform-vertical definition it was physically filed under — the vault's
  taxonomy had a structural gap: it had *verticals* and *functions* but no *client-engagement* class,
  so a single-client build had nowhere canonical to live except a vertical folder.
- The correction is doctrine-aligned, not a rename: V-Farm's own engagement decision
  ([[D-2026-09-16-va5-investment-vfarm-engagement]]) and Engagement-Terms are unchanged; only the physical
  home and the taxonomy that governs it are corrected.

## Alternatives Considered

1. **Keep V-Farm under `03_Verticals/`.** Rejected — the vault's own `vertical` vocabulary is gated by
   the Vertical-Activation-Framework; V-Farm was never VAF-activated and has no resale case.
2. **Invent a second top-level folder on top of an existing classification.** Rejected — no precedent
   folder already served the client-engagement purpose; the instruction's Part-1 discovery confirmed
   this is genuinely new, and numbering resumed at the next unused top-level (`10`).

## Consequences

- Vault structure now distinguishes **platform verticals** (03_Verticals, VAF-gated) from
  **client engagements** (10_Client-Engagements, engagement/SoW lifecycle) — the taxonomy doc
  (`01_Canonical/Governance/`) is the single source for filing any future engagement's vault docs.
- External references corrected: Cap-Table-Registry's V-Farm vertical path → client-engagement path.
- No content, filename, or status change to any V-Farm document occurred as part of the move; the
  §7 sweep confirmed zero dangling references vault-wide.

## Amendment Protocol

Locked `[[Client-Engagements-vs-Platform-Verticals-v1.0]]` is amended only by Founder-ratified
supersession. This decision entry is `living` and mirrors the founder's already-logged dispositions;
the 5 genuinely open execution items (live-CCTV hardware gate, staging deploy, test-data reset, and
the 2 Founder-accepted variances) retain their logged dispositions and are tracked in
V-Farm-Execution-Register-v1.0 §Open Items.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|

> **SUPERSEDED — 3 January 2027.** V-Farm was discontinued and its folder deleted. The taxonomy principle stands; the engagement does not. See `D-2027-01-03-va5-cancelled-vfarm-discontinued`.

| v1.0 | 2026-09-19 | Birth. Records the adopted client-engagement-vs-platform-vertical taxonomy; the V-Farm reclassification (`03_Verticals/09_V-Farm` → `10_Client-Engagements/V-Farm`; PMO → `07_Operations/Client-Operations/V-Farm`); and VF-07 completion. Mirrors the D-2026-09-16 decision entry schema. | Anand Ganesan (Founder & MD) |
