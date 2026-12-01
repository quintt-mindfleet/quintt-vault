---
title: "Academy Local Development Design — Isolated PostgreSQL and safe inspection"
version: "0.1"
status: draft
---

# Isolated PostgreSQL and safe inspection

**Draft authoring for BD-F03; not a setup instruction.** Sources: [[academy-tech-choice-postgres-data-access-v0.1]]; [[academy-build-postgres-ownership-enforcement-v0.1]]; [[academy-completion-criteria-batch-approval-v1.0|D-585]] approves proposed completion criteria at working scope only. Earlier approved directions prevail.

**Purpose and approved direction:** One initial PostgreSQL database with logical module ownership and restricted access is the application direction. OrbStack local database and pgAdmin visual inspection are directions; the existing installed PostgreSQL service/database must not be altered by assumption.

**Proposed future workflow:** After completed Tech PMO approval and explicit local setup authorisation, identify existing PostgreSQL services, ports and volumes using approved read-only checks. Design a clearly named, isolated synthetic-only development instance/profile with non-conflicting ports, credentials supplied through approved secret handling and separately scoped database roles. Define ownership, migrations and direct-access safeguards before a physical schema is chosen or applied. An OrbStack container is a candidate local profile, not a selected image/version.

**Verification and recovery:** Establish an explicit environment identity and intended target before any create/migrate/reset command; refuse ambiguous or existing databases. pgAdmin connections must be scoped to the intended instance and their permissions checked; visual inspection does not bypass the data policy. Define an authorised synthetic reset and backup/restore procedure before using it; never run destructive commands against the existing service or production.

**Candidate evidence:** target and port verification, synthetic isolation, restricted role and pooled/worker-context checks, actual authorised reset/restore result later. Roles, migration tool, images, ports and DB schema remain open.

## Approval boundary

This is a candidate design, not a selected tool/version, verified machine state or authorisation to create repositories, install packages, run commands, change databases, use real data or deploy. Complete design and Tech PMO require Founder approval before development in a separate chat; release remains separate.
