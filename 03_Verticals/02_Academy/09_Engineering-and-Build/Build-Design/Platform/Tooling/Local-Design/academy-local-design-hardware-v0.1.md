---
title: "Academy Local Development Design — Intel Mac capability and compatibility"
version: "0.1"
status: draft
---

# Intel Mac capability and compatibility

**Draft authoring for BD-F03; not a setup instruction.** Sources: [[academy-quality-performance-v0.1]]; [[academy-technical-options-supply-chain-v0.1]]; [[academy-completion-criteria-batch-approval-v1.0|D-585]] approves proposed completion criteria at working scope only. Earlier approved directions prevail.

**Known reported baseline:** 2019 16-inch Intel i7 Mac, 16 GB RAM, macOS Tahoe 26.5.2 and approximately 213 GB free when reported. Installed tools reported: OrbStack, PostgreSQL, pgAdmin4, 1Password, Git, VS Code and OpenCode. These are user-reported observations, not current verified versions, compatibility or performance results.

**Proposed future workflow:** Before choosing packages/images, capture the actual architecture, OS/runtime versions, free disk and available memory with Founder consent, using read-only checks agreed in the new development chat. Compare selected runtime and container/image architecture support with the Intel host and intended CI; identify resource needs for concurrent Platform applications and isolated PostgreSQL. Do not assume Apple Silicon images run natively or that sandbox results predict the Mac.

**Verification and recovery:** Confirm the selected tools’ supported versions and declared engines, then record observed synthetic startup/resource measurements after development is authorised. If memory, storage, OS support or architecture fails the agreed criteria, stop and revise design or choose a supported alternative through approved change control; do not delete the Founder’s data to free space.

**Candidate evidence:** dated read-only host inventory and compatibility review; later actual version and resource measurements. Runtime, versions and numerical targets remain unselected.

## Approval boundary

This is a candidate design, not a selected tool/version, verified machine state or authorisation to create repositories, install packages, run commands, change databases, use real data or deploy. Complete design and Tech PMO require Founder approval before development in a separate chat; release remains separate.
