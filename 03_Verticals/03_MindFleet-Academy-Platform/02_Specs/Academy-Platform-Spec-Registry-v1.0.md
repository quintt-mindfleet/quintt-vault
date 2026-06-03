---
title: "Academy Platform — Spec Registry"
doc_type: Registry
status: living
version: v1.0
date: 2026-06-03
owner: "Quintuple Technology Private Limited"
agent_scope: internal-exclude
governs: "Index of all SPEC-series specification documents for the Academy Platform"
---
# Academy Platform — Spec Registry
| ID | Title | Status | Version | Governs | Link |
|---|---|---|---|---|---|
| SPEC-CR-001 | Academy Platform — API Contract Registry | Living | v1.0.9 | All inter-repo contracts across the 5-repo Phase-1 surface (ADR-P-004) | [[Academy-Platform-Contract-Registry-v1.0]] |
| SPEC-DM-001 | Academy Platform — Data Model & RLS | Accepted | v1.2 | academy-platform data model, RLS, migrations, audit substrate, command read-lane | [[Academy-Platform-Data-Model-and-RLS-v1.0]] |
| SPEC-AE-001 | Academy Platform — Assessment Engine | Accepted | v1.0 | academy-api assessment runtime: apparatus delivery, formative scoring + mastery gate, summative capstone/viva orchestration, certificate issuance | [[Academy-Platform-Assessment-Engine-v1.0]] |
| SPEC-AP-001 | Academy Platform — API & Backend Spec | Accepted | v1.0 | academy-api: Student API (C1), Tutor invocation (C2), audit co-emit (C4), escalation queue (C7/G3), auth-tenant enforcement (C9); composes SPEC-AE-001 | [[Academy-Platform-API-Backend-Spec-v1.0]] |
| SPEC-TU-001 | Academy Platform — Tutor Spec | Specified | v1.0 | academy-tutor governed Tutor service: C2 provider, C3 reader, C4 co-emitter, C7 emitter | [[Academy-Platform-Tutor-Spec-v1.0]] |
| SPEC-PL-001 | Academy Platform — Platform Spec | Specified | v1.0 | academy-platform foundation: DB/migrations, vector+ingest, @academy/contracts+codegen, command read-lane, audit substrate | [[Academy-Platform-Platform-Spec-v1.0]] |
| SPEC-FE-001 | Academy Platform — Frontend Spec | Specified | v1.0 | academy-frontend: surfaces, C1 consumption, auth, enrollment flow, governance-UI, stack | [[Academy-Platform-Frontend-Spec-v1.0]] |
| SPEC-IN-001 | Academy Platform — Infra Spec | Specified | v1.0 | academy-infra: CI/CD, deploy, secrets, observability, RAGAS-CI, ingest CI + gated swap, E2E, Swagger serving | [[Academy-Platform-Infra-Spec-v1.0]] |
