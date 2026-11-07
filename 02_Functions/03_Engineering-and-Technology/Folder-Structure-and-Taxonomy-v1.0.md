---
title: "Engineering & Technology — Folder Structure and Taxonomy"
type: function-guide
status: living
version: v1.1
last_updated: 2026-11-07
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, masterpod, engineer]
related:
  - "[[Engineering-and-Technology-Blueprint-v1.0]]"
  - "[[Engineering-Capability-Framework-v1.0]]"
tags: [folder-structure, taxonomy, organization, engineering-function]
---

# Engineering & Technology — Folder Structure and Taxonomy

## Principle

The `03_Engineering-and-Technology` folder is the vault's home for the Engineering function. It must be organized so that **any engineer, any persona pod, or any future team member can find any document in one click** — without knowing when it was created or by whom.

The organization follows two dimensions:

1. **Document type** — what kind of artifact it is (ADR, design doc, audit, runbook, etc.)
2. **Sub-domain** — which of the seven Engineering sub-domains it belongs to (per [[Engineering-and-Technology-Blueprint-v1.0]] §3A)

Every file lives in exactly one folder. No files at the root level except this guide.

---

## The Structure

```
03_Engineering-and-Technology/
│
├── 00_Function-Overview/
│   └── How the Engineering function works. Blueprint, capability framework,
│       and this folder guide.
│
├── 01_Standards/
│   └── Sub-domain 6 (Technical Standards) + Sub-domain 4 (Build Discipline).
│       What engineers must follow. Code standards, build discipline,
│       technical practices.
│
├── 02_Architecture-Decisions/
│   └── Sub-domain 1 (Platform Architecture). ADRs — one decision per file,
│       immutable once accepted, superseded by new ADRs.
│
├── 03_Design-Documents/
│   └── Sub-domains 1, 3, 5 (Platform Architecture, AI/ML Infrastructure,
│       Observability). System design documents — living documents that
│       describe how a system is built and why.
│
├── 04_Infrastructure/
│   └── Sub-domain 3 (AI/ML Infrastructure). Company-wide infrastructure
│       decisions that affect all products — AWS, hosting, cloud credits,
│       database migrations.
│
├── 05_Audits-and-Assessments/
│   └── Audit results, reconciliation findings, coverage registers.
│       Evidence artifacts — what was found, when, and what it proved.
│
├── 06_Build-Packets/
│   └── Sub-domain 4 (Build Discipline). Build execution packets —
│       step-by-step instructions for building, deploying, or auditing
│       specific work items. Self-contained with its own index.
│
├── 07_Programme/
│   └── Delivery programme documents — roadmaps, programme status,
│       linkage registries. Cross-product delivery coordination.
│
├── 08_Products/
│   └── Sub-domain 2 (Product Engineering). Product-specific technical
│       documents organized by product: MindFleet Academy, AgriFly,
│       Distributor OS, Edu-OS.
│
├── 09_Website-Releases/
│   └── Quintuple official website releases — visual system, narrative,
│       release state. Historical record of the company website.
│
├── 10_Runbooks/
│   └── Operational runbooks — step-by-step procedures for operations,
│       incident response, and recovery.
│
└── 11_Website-Program/
    ├── 00_Program-Control/  Decision register, programme index, ratification
    ├── 01_Strategy/         Brand, narrative, architecture, art direction
    ├── 02_Requirements/     Page specs, claims, funnel, SEO, archetypes, copy
    └── 03_Legal/            Legal instruments (drafts until counsel executes)
```

**`11_Website-Program/` is distinct from `09_Website-Releases/`.** Releases record what shipped and when; the Website Program holds the forward-looking programme material — strategy, requirements, design system and legal instruments — for the rebuild of `www.quintt.co.in`. Declared 7 Nov 2026 on Founder approval.

---

## The Seven Sub-Domains → Folder Mapping

| Sub-Domain | Blueprint §3A | Folder(s) |
|------------|--------------|-----------|
| 1. Platform Architecture | ADRs + design docs | `02_Architecture-Decisions/`, `03_Design-Documents/` |
| 2. Product Engineering | Product-specific docs | `08_Products/` |
| 3. AI/ML Infrastructure | Infrastructure + design docs | `04_Infrastructure/`, `03_Design-Documents/` |
| 4. Build Discipline | Build packets + standards | `06_Build-Packets/`, `01_Standards/` |
| 5. Observability and Audit | Design docs + audits | `03_Design-Documents/`, `05_Audits-and-Assessments/` |
| 6. Technical Standards | Standards and practices | `01_Standards/` |
| 7. Engineering Capability Development | Function overview | `00_Function-Overview/` |

---

## Document Type Rules

| Document Type | Folder | Rules |
|--------------|--------|-------|
| **ADR** | `02_Architecture-Decisions/` | One decision per file. Immutable once accepted. Supersede, never rewrite. Named `ADR-ENG-NNNN-short-title-vX.Y.md`. |
| **Design Doc** | `03_Design-Documents/` | Living document describing a system. Updated as the system evolves. Named `<System>-Architecture-vX.Y.md`. |
| **Standard** | `01_Standards/` | Mandatory engineering practice. Versioned. Named `<Topic>-Standards-vX.Y.md`. |
| **Build Packet** | `06_Build-Packets/` | Step-by-step build instructions. Named `BUILD-<TYPE>-NNN-<short-title>-vX.Y.md`. Indexed in `Build-Packets-Index-v1.0.md`. |
| **Audit** | `05_Audits-and-Assessments/` | Audit result or finding. Dated. Named `<Topic>-Audit-YYYY-MM-DD-vX.Y.md` or `<Topic>-Audit-vX.Y.md`. |
| **Runbook** | `10_Runbooks/` | Operational procedure. Named `RUNBOOK-<Service>-<Topic>-vX.Y.md`. |
| **Programme** | `07_Programme/` | Delivery programme document. Named `<Programme>-<Document>-vX.Y.md`. |
| **Product Doc** | `08_Products/<Product>/` | Product-specific technical document. Named `<Product>-<Document>-vX.Y.md`. |
| **Infrastructure** | `04_Infrastructure/` | Company-wide infrastructure decision. Named `<Topic>-vX.Y.md`. |
| **Website Release** | `09_Website-Releases/` | Website release record. Named `<Topic>-YYYY-MM-DD.md`. |

---

## Naming Convention

- **Prefix** indicates document type: `ADR-ENG`, `BUILD-`, `AUDIT-`, `RECON-`, `RUNBOOK-`, `P-` (proposals)
- **Number** provides ordering: `001`, `002`, `021`
- **Short title** describes the subject: `aws-demo-hosting`, `service-role-runtime-posture`
- **Version** tracks changes: `v1.0`, `v1.2`, `v0.1` (draft)

Example: `ADR-ENG-002-AWS-Demo-Hosting-v1.0.md`

---

## Rules

1. **No files at root level.** Every file goes in a numbered subfolder. This guide is the only root file.
2. **One file, one folder.** A file belongs to exactly one sub-domain and one document type. If it spans multiple, pick the primary.
3. **ADRs are immutable.** Once accepted, never edit. Create a new ADR that supersedes the old one.
4. **Design docs are living.** Update them as the system changes. Version increments on each update.
5. **Build packets are self-contained.** Each packet includes its context, steps, and acceptance criteria. Indexed in the Build-Packets-Index.
6. **Product-specific files go under `08_Products/<Product>/`.** Not at root, not in Programme.
7. **Company-wide infrastructure goes in `04_Infrastructure/`.** Not under any product.
8. **Audits are evidence.** They prove what was found and when. They are not living documents — they are snapshots.
9. **New sub-domains require a Blueprint amendment.** If a seventh folder is needed, the Blueprint must be updated first.

---

## Related Files

### Function Overview
- [[Engineering-and-Technology-Blueprint-v1.0]] — Canonical reference for the Engineering function
- [[Engineering-Capability-Framework-v1.0]] — Engineering capability map across the team

### Standards
- [[Technical-Standards-and-Practices-v1.0.1]] — Mandatory coding and engineering practices
- [[Build-Discipline-Framework-v1.0]] — Build discipline protocols

### Architecture Decisions
- [[ADR-ENG-001-Service-Role-Runtime-Posture-v0.1]] — Service role runtime posture decision
- [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] — AWS demo-tier hosting decision

### Design Documents
- [[AI-ML-Infrastructure-Architecture-v1.0]] — AI/ML infrastructure design
- [[Observability-and-Audit-Infrastructure-v1.0]] — Observability and audit layer design
- [[Relay-Topology-2026-11-02-v1.0]] — Relay topology design

### Infrastructure
- [[AWS-Activate-Credit-and-Supabase-Migration-v1.0]] — AWS credit + Supabase migration

### Audits and Assessments
- [[API-Platform-Audit-v1.0]] — API platform audit
- [[Audit-Results-2026-10-30-Academy-Repos-v1.0]] — Audit results across all repos
- [[Branch-Remediation-2026-10-31-v1.0]] — Branch remediation
- [[Citation-Coverage-Register-2026-11-04-v1.0]] — Citation coverage register

### Programme
- [[AI-Governance-Experience-v1.0]] — AI governance experience
- [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] — Academy delivery roadmap
- [[Delivery-Programme-Status-2026-10-30-v1.0]] — Delivery programme status
- [[Vertical-Core-Docs-Linkage-Registry-v1.0]] — Vertical core docs linkage

### Products
- [[MindFleet-Academy-Platform-Technical-Status-v1.0]] — MindFleet Academy technical status
- [[academy-platform-completion-tracker]] — Academy completion tracker
- [[academy-platform-engineering-handoff]] — Academy engineering handoff
- [[academy-institutional-model-v1]] — Academy institutional model
- [[academy-tnsdc-demo-runbook]] — Academy TNSDC demo runbook
- [[Design-Direction-Academy-Daylight-and-Phosphor-v1.0]] — Academy design direction
- [[Design-Milestone-Cadence-v1.0]] — Academy design milestone cadence
- [[Platform-Completion-Definition-2026-11-03-v1.0]] — Platform completion definition
- [[MindFleet-for-Quintuple-Build-Sequencing-v1.0]] — MindFleet build sequencing
- [[AgriFly-Technical-Status-v1.0]] — AgriFly technical status
- [[Distributor-OS-Technical-Status-v1.0]] — Distributor OS technical status
- [[Distributor-OS-Build-State-Register-v0.1]] — Distributor OS build state
- [[Distributor-OS-Pilot-Ready-Plan-v0.1]] — Distributor OS pilot ready plan
- [[Edu-OS-Technical-Status-v1.0]] — Edu-OS technical status
- [[Edu-OS-Frontend-Packet-3-Local-Run-Hardening-2026-08-25]] — Edu-OS frontend packet

### Runbooks
- [[AWS-Console-Runbook-2026-11-02-v1.0]] — AWS console runbook

### Build Packets
- [[Build-Packets-Index-v1.0]] — Master index of all build packets
- [[Audit-Packet-Standard-v1.0]] — Audit packet standard

### Website Releases
- [[Quintt-Website-Release-State-2026-08-20]] — Quintuple website release state
- [[Visual-System-Foundation-Release-2026-08-20]] — Visual system foundation

---

## CHANGELOG

| Version | Date | Change | Author |
|---------|------|--------|--------|
| v1.0 | 2026-11-07 | Initial folder structure and taxonomy. 11 folders mapped to 7 sub-domains. Document type rules, naming convention, and organizational rules defined. Based on enterprise research (SOC 2, OWASP, 12-Factor, Microsoft/AWS/Google engineering practices) and aligned with the Engineering & Technology Blueprint §3A. | masterpod (Strategy & Capital) |

---

## Change log

| Version | Date | Change |
|---|---|---|
| v1.0 | — | Initial issue |
| v1.1 | 2026-11-07 | Declares `11_Website-Program/` under `03_Engineering-and-Technology/`, with its four sub-folders and the distinction from `09_Website-Releases/`. Founder approved 7 Nov 2026. |
