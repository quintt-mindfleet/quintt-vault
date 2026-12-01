---
title: "Academy — Local tooling, dependencies and build hygiene"
version: "0.1"
status: draft
---

# Local tooling, dependencies and build hygiene

**Existing PMO items advanced:** BD-F03, BD-F04. Sources: [[academy-local-design-batch-v0.1]]; [[academy-tech-dependency-candidate-register-v0.1]]. Controlled authorities and later amendments prevail. This is a working design, not final design approval or implementation authority.

**Operating direction:** future development uses the two approved independent Platform and Infra repositories within the intended local Quint-Academy umbrella, with the vault separate; no repository is created by this document. The supplied 2019 Intel Mac and installed OrbStack, PostgreSQL, pgAdmin, 1Password, Git and VS Code/OpenCode are planning inputs, not proof of compatibility or environment setup. Do not modify an existing database when introducing an isolated development instance.

**Proposed workflow:** after development authorisation, verify the actual path and hardware, clone approved repositories, keep secrets outside tracked files, create disposable synthetic-only local database resources and run reviewed migrations. Developers use documented commands and inspect only appropriately scoped data; pgAdmin is a visual tool, not a security boundary. Record exact versions, installation evidence and reset/recovery instructions in the future repository. No real payment or learner data belongs in local fixtures.

**Dependency selection:** compare candidates against locked requirements, Intel/macOS/OrbStack support, runtime compatibility, licence, maintenance, security advisories, accessibility, operational fit and portability. Registry metadata is a point-in-time input, not approval, compatibility proof or a security assessment. Lock a tested manifest only after the choices and evidence are approved. Unexecuted: Intel image compatibility, clean install, migration failure and secret leak checks. Open: runtime/framework, package versions, manifests and exact local network design.
