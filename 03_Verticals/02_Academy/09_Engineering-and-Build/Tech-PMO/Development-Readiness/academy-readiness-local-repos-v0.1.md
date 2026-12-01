---
title: "Academy Development Readiness — Repositories, local development and access"
version: "0.1"
status: draft
---

# Repositories, local development and access

> **Current decision update:** [[academy-api-platform-repository-decision-v1.0|D-606]] decides the API remains inside Platform initially. Earlier open-status language below is historical; later extraction needs a separate decision.

**Draft component of TP-04; not a green-flag submission.** Sources: [[academy-local-design-batch-v0.1]]; [[academy-completion-criteria-foundations-v0.1]]; [[academy-local-design-batch-approval-v1.0|D-586]] approves local design at working scope only. Existing controlled decisions prevail.

**Purpose:** Define a safe future local starting point for two independent Platform and Infra repositories, the separate vault and synthetic-only development data.

**Evidence to assemble:** confirmed local target/path and ownership; approved remote/repository names, permitted identities and branch protection; Intel host/runtime compatibility; reproducible isolated database and app/worker profile; secrets references; fixture/reset/backup boundaries and stop/recovery instructions. Protect old MVP repositories and existing PostgreSQL services.

**Current starting point:** the Founder reported an Intel i7 Mac with 16 GB, OrbStack, PostgreSQL, pgAdmin4, 1Password, Git, VS Code and OpenCode; the intended parent path `/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house` has not been verified. The local-design packs are working drafts, not commands or performed setup. API separate-repository status is unanswered.

**Hold and decision:** no repository creation, installation, migrations, local writes or destructive reset on the Founder’s machine before completed Tech PMO approval and an explicitly scoped future task. Never use real learner data in ordinary fixtures or put secrets in Git/chat.

## Required status discipline

This component describes information to assemble, not proof the information exists or is approved. Link actual dated evidence and responsible humans in the [[academy-tech-pmo-authoring-and-delivery-register-v0.1|Tech PMO register]] when available. No code, environment, data use, testing or release is authorised.
