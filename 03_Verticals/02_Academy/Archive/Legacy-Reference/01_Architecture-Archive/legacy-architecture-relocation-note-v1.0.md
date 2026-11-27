---
title: "Academy Legacy Architecture Relocation Note"
type: vertical-kb
status: draft
version: v1.0
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[Academy-Platform-System-Architecture-v1.0]]"
  - "[[Academy-Platform-Tutor-Architecture-v1.0]]"
  - "[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0-superseded-2026-11-23]]"
  - "[[Lesson-Module-Architecture-v1.0]]"
  - "[[academy-learning-experience-architecture-v1.0-superseded-2026-11-23]]"
  - "[[academy-tutor-architecture-v1.0-superseded-2026-11-23]]"
  - "[[academy-lesson-experience-and-content-blueprint-v1.0-superseded-2026-11-23]]"
  - "[[Vault-Master-Architecture-v1.2]]"
  - "[[Vault-Architecture-ADR-v1.0]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/Archive/Legacy-Reference/01_Architecture-Archive/legacy-architecture-relocation-note-v1.0.md"
tags: [academy, architecture, legacy, relocation, draft]
---

# Academy Legacy Architecture Relocation Note

## Purpose and status

At the Founder's request, four earlier Academy architecture documents have been physically moved into `Archive/Legacy-Reference/`, so the top level of `01_Architecture/` shows the redesigned documents. Their file contents are unchanged. This local folder is a **reference holding area**, not the vault's canonical `09_Archive/` lifecycle archive.

A physical move does **not** change a document's status, supersede a locked decision, or establish that a redesigned document has been approved. The corpus/ingest contract remains locked; the earlier system, tutor and lesson architectures retain their recorded living status. In particular, a replacement system architecture has not yet been authored: relocating the earlier system architecture is not an assertion that it has been replaced. Conflicts, legacy protections and authority require explicit review and the applicable amendment or supersession process under [[Vault-Master-Architecture-v1.2]] and [[Vault-Architecture-ADR-v1.0]]. Do not use this location itself as an access-control or corpus-exclusion mechanism; no such mechanism has been implemented or tested here.

## Relocation crosswalk

Paths are relative to `03_Verticals/02_Academy/04_Architecture/`; basenames are unchanged.

| Previous location | Current location | Recorded status at relocation |
|---|---|---|
| `Academy-Platform-System-Architecture-v1.0.md` | `Archive/Legacy-Reference/Academy-Platform-System-Architecture-v1.0.md` | living |
| `Academy-Platform-Tutor-Architecture-v1.0.md` | `Archive/Legacy-Reference/Academy-Platform-Tutor-Architecture-v1.0.md` | living |
| `Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0.md` | `Archive/Legacy-Reference/Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0.md` | locked |
| `Lesson-Module-Architecture-v1.0.md` | `Archive/Legacy-Reference/Lesson-Module-Architecture-v1.0.md` | living |

The draft curriculum source map and living engineering index were updated where they referenced these exact paths. Obsidian basename wikilinks remain intended to resolve by filename; historical metadata and path strings inside the moved documents are unchanged and may still name their previous locations. External/local repositories, bookmarks and live ingestion were not checked. Academy development remains paused; review any such dependencies before use.

## Follow-up

Compare legacy content with the approved and draft redesigned architecture; document conflicts and decide supersession or amendment through the applicable process. The Founder's longer-term intention to remove legacy files and references after the redesign requires a separate dependency, retention and authority review before deletion. This note does not authorise deletion or implementation.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Records physical relocation, preserved status and authority, path crosswalk and reconciliation limits. |
