---
title: "Academy Local Development Design — Secrets, configuration and environment separation"
version: "0.1"
status: draft
---

# Secrets, configuration and environment separation

**Draft authoring for BD-F03; not a setup instruction.** Sources: [[academy-quality-security-v0.1]]; [[academy-technical-options-identity-policy-v0.1]]; [[academy-completion-criteria-batch-approval-v1.0|D-585]] approves proposed completion criteria at working scope only. Earlier approved directions prevail.

**Purpose:** The Founder reports 1Password. Treat it as an available tool, not proof of an approved secret workflow or provider selection. Local synthetic profiles, future non-production and production must be distinguishable.

**Proposed future workflow:** Classify configuration into safe committed defaults/examples, environment-specific non-secret settings and secret references. Select a secret retrieval mechanism and access policy later; do not put passwords, tokens, private keys or real learner data in source, fixture files, screenshots, logs or chat. Document how OpenCode/Codify receives only the access needed for an authorised task; assistant and Founder must not exchange secret values through chat.

**Verification and recovery:** Check that a missing secret or ambiguous environment causes a safe stop rather than a production fallback. Before any later accidental exposure, define how to revoke/rotate the affected credential, preserve incident evidence without republishing it and assess scope; an approved operator must perform real rotations. Review ignore rules and build/log output, not only filenames.

**Candidate evidence:** reviewed sample configuration with fake values, role/access matrix, secret-reference and synthetic failure results. Exact 1Password integration, secrets manager, access ownership and retention remain open.

## Approval boundary

This is a candidate design, not a selected tool/version, verified machine state or authorisation to create repositories, install packages, run commands, change databases, use real data or deploy. Complete design and Tech PMO require Founder approval before development in a separate chat; release remains separate.
