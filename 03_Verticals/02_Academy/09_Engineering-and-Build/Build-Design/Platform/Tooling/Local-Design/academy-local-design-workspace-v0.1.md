---
title: "Academy Local Development Design — Workspace, repositories and local boundaries"
version: "0.1"
status: draft
---

# Workspace, repositories and local boundaries

**Draft authoring for BD-F03; not a setup instruction.** Sources: [[academy-tech-task-pack-baselines-local-infra-v0.1]]; [[academy-completion-criteria-foundations-v0.1]]; [[academy-completion-criteria-batch-approval-v1.0|D-585]] approves proposed completion criteria at working scope only. Earlier approved directions prevail.

**Purpose and approved direction:** The future local workspace uses two independent Git repositories, Platform and Infra, inside the `Quint-Academy` umbrella folder; the vault is separate. The Founder-supplied parent is `/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house`. It is an intended location with the supplied spelling, not a verified path. Old MVP repositories remain untouched unless separately authorised.

**Proposed future workflow:** In the separate development chat after the green flag, the assistant first asks the Founder to confirm the path, available storage, repository ownership/remote naming and directory contents without changing them. Record the agreed local and remote boundaries; prepare the approved Platform/Infra tree and `.gitignore` only after repository creation is separately authorised by the completed Tech PMO. A VS Code workspace may open the umbrella, but the umbrella itself is not assumed to be a Git repository.

**Verification and recovery:** Check each repository’s working directory, branch, remote, protection/access and absence of accidental nested Git repositories before work. Never run broad cleanup or initialise Git in a legacy directory to make a check pass. If paths/permissions conflict, stop and ask the Founder; retain the vault separately. Exact names/remotes, access and repository creation remain open.

**Candidate evidence:** reviewed directory inventory without secrets, independent repo status/remote and permitted users, source revision and human reviewer. No filesystem or Git operation on the Founder’s Mac has been performed.

## Approval boundary

This is a candidate design, not a selected tool/version, verified machine state or authorisation to create repositories, install packages, run commands, change databases, use real data or deploy. Complete design and Tech PMO require Founder approval before development in a separate chat; release remains separate.
