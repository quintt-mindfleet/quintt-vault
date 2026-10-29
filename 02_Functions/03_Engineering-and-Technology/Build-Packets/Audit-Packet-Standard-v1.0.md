---
title: "Audit Packet Standard"
type: protocol
doc_kind: packet-standard
status: living
version: v1.1
last_updated: 2026-10-30
owner: Founder
classification: internal
agent_scope: internal-exclude
applies_to: ["AUDIT-AP-001", "AUDIT-FE-001", "AUDIT-PL-001", "AUDIT-TU-001", "AUDIT-IN-001"]
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/Audit-Packet-Standard-v1.0.md"
tags: [build-packet, engineering, audit, read-only, evidence]
related:
  - "[[academy-platform-engineering-handoff]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[Build-Discipline-Framework-v1.0]]"
---

# Audit Packet Standard

> **Purpose.** A packet is the unit of work that crosses between the vault (where the programme is governed) and the five `quintt-ai` repositories (where the code lives). This document defines what a packet is, what its output must contain, and how the vault consumes that output.

---

## §1 — Why packets exist

The vault and the code are in different GitHub accounts and cannot be synced on one machine. The transport is a human relaying a packet to a repository chat window and relaying the output back. That has two consequences that shape every packet:

1. **The packet must survive being pasted.** No reliance on conversation context, no "as discussed above", no implicit knowledge of the vault. Every command stands alone.
2. **The output must be verifiable from the vault.** Prose descriptions cannot be checked. Commit SHAs, digests, versions, counts, exit codes and verbatim stdout can be checked for internal consistency, arithmetic, and agreement with the specification the packet cites.

The standard is set by the **evidence contract**, not by the quality of the instruction. A weak packet whose output cannot be produced fails visibly. A strong-looking packet that accepts "all good ✅" as evidence produces nothing.

---

## §2 — The six rules

Repeated verbatim at the head of every packet, because the executing agent may see only the packet.

| # | Rule |
|---|---|
| 1 | **Read-only.** Create, modify, move or delete nothing. No commit, push, install, migrate, deploy, restart or configuration change. If a step appears to require a write, stop and report the step number. |
| 2 | **No secrets.** Never print the value of an environment variable, token, key, password or connection string. Names only. If output might contain a credential, redact it and say so. |
| 3 | **Verbatim output.** Paste raw stdout/stderr between the BEGIN/END markers. Do not summarise, reformat, re-order or tidy. No commentary inside the markers. |
| 4 | **No fixes.** If a command fails, paste the error and continue. Do not repair anything, even when the fix is obvious. An audit that fixes what it finds has destroyed the evidence. |
| 5 | **Respect the bounds.** Where a command ends in `| head -N`, do not remove the limit. |
| 6 | **Stay inside the repository.** Do not read `~/.ssh`, `~/.aws`, `.env` values, or sibling repositories. |

**Rule 2 exists because of a live finding.** The completion tracker records that a repository access token was exposed in a transcript and that the credential had to be revoked (B-11). Output from these packets is pasted into chat windows. Nothing that appears in an audit output may be usable as a credential.

---

## §3 — Evidence bundle

Every packet ends with the same ten-part bundle. The parts are the reason the output is checkable.

| § | Part | What it establishes | Why the vault needs it |
|---|---|---|---|
| 1 | Environment | Date (UTC), operator, machine, working directory | An undated claim cannot be placed in time |
| 2 | Base | Branch, HEAD SHA, dirty state, remote (redacted) | Ties every later observation to one commit |
| 3 | Toolchain | Language and package manager versions, lockfile presence | Reproducibility; the tracker records unpinned Node and `pnpm@latest` |
| 4 | Inventory | Routes, migrations, workflows, components — as counts and lists | The only way to size the remaining work without reading the repo |
| 5 | Claims under test | Each tracked claim, with the command that tests it and the raw result | Turns the tracker's status column into evidence rather than assertion |
| 6 | Gaps | What the packet asked for and the repository does not contain | Forces an explicit shortfall declaration instead of a rounded-up answer |
| 7 | Deviations | Anything found that the packet did not ask for | Unexpected findings are usually the important ones |
| 8 | Negative evidence | One command whose output *should* be empty or absent | Proves the search method works |
| 9 | Not examined | What the packet could not reach, and why | The boundary of the audit, stated rather than implied |
| 10 | Contradictions | Where the repository disagrees with the vault | The thing the audit exists to surface |

**A packet may add parts.** A repository audit usually needs more than ten lines — a migration census, a parameter table, a token count. Extra parts are numbered in order and all ten canonical parts still appear. What is forbidden is dropping one: a bundle without **Gaps**, without **Negative evidence**, or without **Contradictions** is not a bundle.

**§8 is not decoration.** A search that has never returned "nothing found" is a search that may be broken. Each packet includes at least one check whose correct result is an absence.

---

## §4 — What the vault does with the output

| Step | Actor | Action |
|---|---|---|
| 1 | Repository agent | Runs the packet, returns the bundle verbatim |
| 2 | Human | Relays the bundle into the build chat; confirms it is unedited |
| 3 | Vault agent | Checks arithmetic (counts match lists), internal consistency (SHAs and dates agree across parts), and agreement with the specification each claim cites |
| 4 | Vault agent | Records the result in the tracker as `VERIFIED` or `UNCONFIRMED`, citing the bundle; never `DONE` on the strength of a summary |
| 5 | Vault agent | Raises contradictions as findings with the repository and vault documents both named |

**Authenticity belongs to the human, not the vault agent.** The vault agent can detect an output that contradicts itself or the specification. It cannot distinguish a genuine command transcript from a fabricated one. The human witnesses execution on the machine that produced it; that witnessing is the control.

---

## §5 — Packet types

| Type | Prefix | Changes the repository | Purpose |
|---|---|---|---|
| **Audit** | `AUDIT-<APP>-NNN` | **No** | Establish what exists, at which commit, against which specification |
| **Build** | `BUILD-<APP>-NNN` | Yes | Implement one slice, with an acceptance test and a rollback |
| **Reconcile** | `RECON-<APP>-NNN` | No | Re-establish state after drift, without re-running a full audit |

Application codes follow the existing build guides: `AP` academy-api · `FE` academy-frontend · `PL` academy-platform · `TU` academy-tutor · `IN` academy-infra.

---

## §6 — Packet self-test

Applied by the vault agent to the packet before it is relayed, in the same spirit as the FDE chapter gate.

| # | Check |
|---|---|
| 1 | Every step is read-only, and the packet says so in its first ten lines |
| 2 | Every step has an explicit command — no step is an instruction to "investigate" |
| 3 | Every command's expected result is stated, so a wrong result is visible |
| 4 | At least one check expects an absence (§8 of the bundle) |
| 5 | No step can print a secret; any command touching environment variables names them only |
| 6 | Every claim under test names the tracker row or specification section it comes from |
| 7 | Output is bounded on every command that could produce unbounded text |
| 8 | The bundle in §3 is complete and its parts are filled from output already printed, not from memory |
| 9 | The packet names what it will not examine |
| 10 | The packet is executable as written by someone who has not read the vault |

---

## §7 — Standing constraints inherited from the programme

- **Build Discipline Framework §4** governs any packet that changes code: branch, commit, PR, human review, merge, staging, production gate, release record. A build packet never instructs an auto-merge or an unattended production deploy.
- **OpenAPI-first (ADR-P-006)** means contracts are the cross-repository interface. An audit packet reports contract state; a build packet that changes a contract states which clients are affected.
- **No packet asks for a credential, and none may contain one.**

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-30 | Initial standard. Establishes the packet as the unit of work across the account boundary; six execution rules with the secret rule traced to the exposed-token finding; the ten-part evidence bundle with the reasoning for each part and the case for a required absence check; the division of labour in which the human owns authenticity and the vault agent owns consistency; three packet types; a ten-point packet self-test; and the inherited build-discipline constraints. | masterpod (Strategy & Capital) — for Founder ratification |
| v1.1 | 2026-10-30 | §3 gains the extra-parts rule after the first five packets were written: a bundle may carry more than ten parts, numbered in order, provided all ten canonical parts appear. Also records that the frontend token census is 32 names, counted from the design document, not 30. | masterpod (Strategy & Capital) |
