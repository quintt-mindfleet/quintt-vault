---
title: "Academy Path A Schema-Only Capture — Founder Execution Approval"
type: founder-controlled-read-only-execution-approval
status: approved-guarded-local-schema-only-capture
approved_date: 2026-11-13
execution_surface: local-mac-terminal
connection_method: local-PGSERVICE-academy_prod_catalog_readonly-no-values-disclosed
scope: [aurora-postgresql, schema-only, role-metadata, provenance]
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-Path-A-Schema-Only-Capture-Protocol-Design-2026-11-13]]"
  - "[[Academy-Path-A-Capture-Protocol-Design-Approval-2026-11-13]]"
  - "[[Academy-Platform-Canonical-Baseline-Provenance-Evidence-2026-11-13]]"
  - "[[Academy-API-and-Platform-Contract-Lock-2026-11-18]]"
  - "[[../Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, founder-approved, path-a, schema-only, local-terminal, read-only]
---

# Academy Path A Schema-Only Capture — Founder Execution Approval

## Approved operation

Founder initially selected an existing local `DATABASE_URL` environment method, but the safe local
discovery found no exported value. Founder then explicitly approved the existing Local Mac libpq service
profile `academy_prod_catalog_readonly` instead. This profile is the only approved connection method;
`quintt-academy-prod-writer` is explicitly excluded. No profile values may be displayed, pasted,
logged or stored in source/Vault. The operation may create only private local temporary candidate files
outside any repository; it may not create a repository/cloud/shared artifact.

The approved capture is limited to schema-only DDL for `public` and `auth`, plus no-secret role/
membership metadata for the minimum named roles needed to evaluate future baseline fidelity. It may not
read application-table rows, global role/password output, data dump, clone, migration, grant, policy
change, AWS action or deployment control.

## Fail-closed conditions

The direct code packet must stop and remove local candidates if the approved `PGSERVICE`, required local
clients, read-only pre-flight, schema-only dump, role metadata query, or local data/secret-hygiene scan
fails.
It must never print raw DDL, metadata contents, log contents, connection values or file contents to the
terminal/chat. Only a sanitized success/failure summary and artifact hashes may be returned to Vault.

## Exclusions remain

This approval does not authorize baseline implementation, Platform proof, API regression, source
change, artifact commit, PR/merge, Local Mac deployment activity, production mutation, AWS/EC2/Caddy/
DNS/IAM activity, learner Analytics or Frontend work.

**FOUNDER PATH A EXECUTION APPROVAL RECORDED — ONE GUARDED READ-ONLY LOCAL SCHEMA-ONLY CAPTURE ONLY;
NO PRODUCTION MUTATION OR DEPLOYMENT ACTION IS AUTHORISED.**
