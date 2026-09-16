---
title: Strategic Initiative Protocol v1.0
type: child-document
status: locked
version: v1.0.1
canon_version: v1.0.1
last_updated: 2026-05-25
owner: Anand Ganesan (Founder & MD)
co_owner: masterpod
classification: Hybrid
access: full-read-all-team
parent_blueprint: "[[Strategy-Blueprint-v1.0]]"
parent_section: "§6 Child Document Gates — P0"
persona_routing:
  - masterpod
  - pmopod
related:
  - "[[Strategy-Blueprint-v1.0]]"
  - "[[masterpod-Scope-v1.0]]"
  - "[[Domain-Intelligence-Council-v1.0]]"
  - "[[Operations-and-PMO-Blueprint-v1.0]]"
  - "[[Vertical-Activation-Framework-v1.0]]"
  - "[[Fundraising-Strategy-Framework-v1.0]]"
  - "[[Canonical-Facts-v2026-05]]"
vault_path: Quintuple-KB/02_Functions/01_Strategy-and-Capital/Strategic-Initiative-Protocol-v1.0.md
tags: [strategy, initiative-protocol, masterpod, p0, child-document, v1.0]
---

# Strategic Initiative Protocol v1.0

> **P0 child document of [[Strategy-Blueprint-v1.0]] — §6 Child Document Gates**
>
> v1.0 ACTIVE · 2026-05-25 · The operational protocol governing how a strategic idea
> becomes a structured, executable initiative at Quintuple Technology Private Limited.
> Closes the externalisation gap between Founder intent and team execution. Governs
> Domain 1 (Idea-to-Execution Architecture) of the Strategy & Capital function.

---

## §1 — PURPOSE

### 1.1 Why This Protocol Exists

Every strategic initiative at Quintuple begins as intent inside the Founder's head.
The company's execution capacity — currently Mano (Engineering), Sharmila (People
and Education), the Commercial Lead (Sales and GTM) — can only act on what is made explicit.

Without a protocol, the handoff from Founder to team happens informally:
verbal instruction, WhatsApp message, or email without a standard format.
The initiative runs on tribal knowledge. Success criteria are ambiguous.
Decision authority is unclear. Kill criteria are never defined.
When the initiative stalls or fails, there is no record of what was decided,
what was learned, or why it was stopped.

This protocol closes that gap. It does not add bureaucracy. It adds structure
to what the Founder already does — create a document and share it. The protocol
standardises what that document contains, what the handoff requires, and what
the completion or kill record looks like.

### 1.2 Relationship to masterpod

masterpod operates in two modes per [[Strategy-Blueprint-v1.0]] §3B:

- **Synthesis Mode** — masterpod aggregates intelligence and produces
  Founder-facing briefings. In the context of this protocol, masterpod
  pressure-tests initiative briefs, identifies gaps in the problem framing,
  and surfaces cross-persona implications before handoff.

- **Orchestration Mode** — masterpod issues cross-persona directives under
  Founder approval. In the context of this protocol, masterpod translates
  a Founder-approved initiative brief into specific sub-tasks for each
  relevant persona pod.

This protocol governs the human-layer workflow. The AI-layer workflow
(masterpod in Synthesis and Orchestration Mode) runs in parallel
and is governed by [[masterpod-Scope-v1.0]].

---

## §2 — SCOPE

### 2.1 In Scope

This protocol applies to all work meeting the definition of a
**Strategic Initiative** (§2.3):

- Any initiative handed from Founder to any L2 Architect, L3 Builder,
  or L4 Practitioner
- Any initiative touching: vertical activation, capital deployment,
  category positioning, partnership commitment, major product build,
  or cross-function coordination
- Any initiative with an execution timeline exceeding two weeks
- Any initiative requiring resource commitment (time, capital, or both)
  beyond routine operational activity

### 2.2 Out of Scope

This protocol does not govern:

- Day-to-day operational tasks (governed by [[Operations-and-PMO-Blueprint-v1.0]])
- Routine compliance activities (POSH training, payroll, statutory filings —
  governed by [[Quintuple-HR-Foundation-Blueprint-v1.2]])
- Engineering sprint tasks within a defined and already-approved build plan
  (governed by [[Engineering-and-Technology-Blueprint-v1.0]] and ctopod)
- Customer support tickets and product feedback (governed by
  [[Customer-and-Product-Experience-Blueprint-v1.0]])
- Academy session delivery (governed by WS-T2-DT-00 and Academy operations)

### 2.3 Definition — What Qualifies as a Strategic Initiative

A piece of work is a **Strategic Initiative** if it satisfies at least two
of the following four criteria:

| Criterion | Description |
|---|---|
| **Consequential** | The outcome materially affects revenue, capital, positioning, or team structure |
| **Cross-functional** | The work requires coordination across two or more functions or personas |
| **Non-routine** | The work is not part of an established operating cadence |
| **Founder-originated** | The work originates from a Founder-level problem identification or strategic decision |

Work meeting only one criterion is a project or task — handled through
[[Operations-and-PMO-Blueprint-v1.0]] without this protocol.
Work meeting two or more criteria is a Strategic Initiative and this
protocol is mandatory.

---

## §3 — OWNERSHIP AND ACCOUNTABILITY

### 3.1 RACI Table

| Activity | Founder | masterpod | Named Owner (L2/L3) | pmopod |
|---|---|---|---|---|
| Identify initiative | **R** | C | — | — |
| Draft initiative brief | **R** | C (pressure-test) | — | — |
| Approve brief for handoff | **A** | — | — | — |
| Accept ownership | — | — | **R** | I |
| Execute initiative | — | C (Orchestration Mode) | **R** | I |
| Weekly status reporting | I | I | **R** | — |
| Escalate blocks | — | — | **R** | — |
| Kill / continue decision | **A** | C (recommendation) | I | — |
| Completion memo | — | — | **R** | — |
| Decision-Log entry | **R** (approves) | C (drafts) | — | I |

R = Responsible · A = Accountable · C = Consulted · I = Informed

### 3.2 Named Owner Principle

Every Strategic Initiative has exactly one Named Owner. The Named Owner is
the L2 Architect or L3 Builder who accepts the brief and carries execution
accountability. Joint ownership is not permitted — if two people are involved,
one is the Named Owner and the other is a supporting contributor.

The Founder assigns the Named Owner in the initiative brief. The Named Owner
confirms acceptance within 24 hours of brief receipt (see §5.2).

---

## §4 — TRIGGER AND CADENCE

### 4.1 Triggers

This protocol is triggered by any of the following:

| Trigger | Description |
|---|---|
| **Founder identification** | Founder identifies a problem or opportunity requiring structured initiative work |
| **masterpod synthesis signal** | masterpod's weekly synthesis briefing identifies a strategic gap requiring an initiative |
| **External event** | Capital event, competitive move, regulatory shift, or vertical signal requires a structured response |
| **Blueprint gate** | A child document gate trigger in any function blueprint fires (e.g., "before next investor channel activation") |

### 4.2 Cadence

This protocol is event-triggered, not calendar-driven. There is no fixed
initiative cadence. However:

- Every **active initiative** is reviewed in the weekly masterpod synthesis
  briefing (per [[Strategy-Blueprint-v1.0]] §5.5)
- Every **Named Owner** submits a weekly status update every Friday (§5.3)
- The **Decision-Log** is updated on every kill or completion event (§5.4, §5.5)

---

## §5 — OPERATING PROCEDURE

### 5.1 The Five Stages

Every Strategic Initiative moves through five stages in sequence.
Stages cannot be skipped. Stage gate transitions are explicit, not assumed.

```
STAGE 1 — CAPTURE Founder identifies initiative. masterpod (Synthesis Mode) pressure-tests the problem framing. Real problem confirmed vs. stated problem.
```
    ↓
```
STAGE 2 — BRIEF Standard Initiative Brief authored (§5.2 format). Founder reviews and approves. masterpod checks for: cross-persona implications, resource conflicts, kill criteria completeness, alignment with active strategic thesis.
```
    ↓
```
STAGE 3 — HANDOFF Brief delivered to Named Owner via email. Acknowledgment required within 24 hours. Acknowledgment = acceptance of ownership and success criteria. No acknowledgment within 24 hours = Founder escalation. Not assumed accepted.
```
    ↓
```
STAGE 4 — EXECUTION Named Owner executes. Weekly Friday status updates (§5.3). Blocks surfaced immediately — not held for the weekly update. masterpod carries initiative in its weekly synthesis briefing throughout execution.
```
    ↓
```
STAGE 5 — CLOSE OR KILL Initiative completes → Completion Memo (§5.5) + Decision-Log entry. Kill criterion met → Kill Decision (§5.4) + Decision-Log entry.
```

### 5.2 The Standard Initiative Brief

Every initiative brief delivered to a Named Owner must contain all of
the following fields. No field is optional. Fields marked
[FOUNDER TO COMPLETE] are filled by the Founder before handoff.

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ STRATEGIC INITIATIVE BRIEF ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Initiative name: [FOUNDER TO COMPLETE — short, specific]
Date issued: [DATE]
Named Owner: [FOUNDER TO COMPLETE — one person, named]
Strategic domain: [Which of masterpod's 8 domains: Idea-to-Execution / Vertical Activation / Competitive Positioning / Category Creation / Stakeholder and Partnership / GTM Strategy / Fundraising / Annual and Quarterly Planning]
Real problem statement: [FOUNDER TO COMPLETE — the root problem, not the stated symptom. One paragraph maximum.]
Why now: [FOUNDER TO COMPLETE — why this initiative at this time. What changes if deferred 30 days?]
Success criteria: [FOUNDER TO COMPLETE — what does completion look like? Must be specific and verifiable. Minimum 2 criteria, maximum 5.]
What the Owner decides: [FOUNDER TO COMPLETE — decisions the Named Owner can make without Founder escalation]
What requires escalation:[FOUNDER TO COMPLETE — decisions that must come back to Founder before action]
Supporting resources: [Who else is involved; budget if any; other personas activated by masterpod]
Deadline: [Hard / Soft / Trigger-based — specify]
Kill criteria: [FOUNDER TO COMPLETE — under what conditions does this initiative stop? Minimum 1 criterion.]
Vault destination: [Where does the completion output live in the Quintuple-KB?]
Related documents: [Wikilinks to relevant vault documents]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

The brief is created as a vault document in
`02_Functions/01_Strategy-and-Capital/` with the naming convention:
`initiative-brief-[initiative-name]-v1.0.md`

It is then shared with the Named Owner by email. The email must explicitly
state: *"Please acknowledge receipt and acceptance of this brief by replying
to this email within 24 hours. Your reply constitutes acceptance of the
Named Owner role and the success criteria above."*

### 5.3 Weekly Status Update Protocol

Every Named Owner submits a status update to the Founder by email every
Friday before 6:00 PM. The update follows this exact format:

```
INITIATIVE STATUS UPDATE — [INITIATIVE NAME] — [DATE]
STATUS: 🟢 On Track / 🟡 At Risk / 🔴 Blocked
This week: [One paragraph — what happened, what was completed, what was decided]
Next week: [One paragraph — what is planned, what decisions are needed]
If 🟡 At Risk: Risk: [describe the risk] Recommended action: [what the Named Owner recommends] Decision needed from Founder: [yes/no — if yes, state the decision]
If 🔴 Blocked: Block: [describe the block precisely] What has been tried: [what the Named Owner has already attempted] What is needed: [specific help or decision from Founder] Escalation deadline: [when does this become critical]
```

A 🟡 or 🔴 status does not require waiting until Friday. Named Owner
surfaces immediately when the condition arises. The Friday update is
the baseline cadence — escalation happens in real time.

### 5.4 Kill Decision Protocol

If any kill criterion defined in the initiative brief (§5.2) is met:

1. **Named Owner surfaces immediately** — same day, not the next Friday update
2. **Founder decision within 48 hours** — kill or continue with modified criteria
3. **If kill:** Founder commits a Decision-Log entry (see format below)
4. **All artefacts archived** — all documents, emails, and outputs from
   the initiative committed to vault in archive state under
   `09_Archive/Initiatives/[initiative-name]/`

Decision-Log entry format for a killed initiative:

```
DECISION LOG ENTRY — INITIATIVE KILLED
Initiative name: [name] Date killed: [date] Kill criterion met: [which criterion from the brief was triggered] Decision made by: Founder Rationale: [why kill rather than modify criteria] What was learned: [one paragraph — what this initiative taught us] Follow-on action: [if any — or "None at this time"]
```

### 5.5 Completion Protocol

When an initiative reaches all success criteria defined in the brief:

1. **Named Owner produces a Completion Memo** — committed to vault at the
   path specified in the brief. Format:

```
INITIATIVE COMPLETION MEMO — [INITIATIVE NAME]
Completed by: [Named Owner] Date completed: [date] Initiative duration: [from brief date to completion date]
Outcome vs. success criteria: [For each criterion in the brief — Achieved / Partially Achieved / Not Achieved + explanation]
What was built / produced: [List of vault documents, decisions, or operational changes resulting from this initiative]
What was learned: [One paragraph — what Quintuple now knows that it did not know when the initiative began]
Follow-on initiatives: [Any new initiatives triggered by this completion — or "None identified"]
```

2. **Founder reviews and approves** the Completion Memo
3. **Decision-Log entry** committed by masterpod (Synthesis Mode):

```
DECISION LOG ENTRY — INITIATIVE COMPLETE
Initiative name: [name] Date completed: [date] Outcome: [Achieved / Partially Achieved] Named Owner: [name] Key output: [primary vault document or decision produced] Follow-on: [initiative triggered or "None"]
```

---

## §6 — COMPLIANCE AND GOVERNANCE

### 6.1 masterpod HITL Classification

masterpod operates under a **RECOMMENDED** Human-in-the-Loop classification
per [[Domain-Intelligence-Council-v1.0]] (score 5: Consequence A=2,
Validation Opacity B=2, Regulatory Exposure C=1). Internal HITL authority:
Founder (inherent).

Operational meaning for this protocol:

| masterpod action | Gate required |
|---|---|
| Pressure-test initiative brief (Synthesis Mode) | No gate — masterpod executes autonomously |
| Surface cross-persona implications | No gate — masterpod executes autonomously |
| Draft Decision-Log entry | No gate — draft only; Founder approves before commit |
| Issue cross-persona directive (Orchestration Mode) | **Founder approval required before execution** |
| Activate additional persona pods for an initiative | **Founder approval required before execution** |

No Orchestration Mode action is taken without Founder approval.
masterpod never assumes approval from prior context. Every new
cross-persona directive requires explicit approval for that directive.

### 6.2 Decision-Log Discipline

Every completed or killed initiative generates a mandatory Decision-Log entry.
This is non-negotiable regardless of outcome.

Decision-Log entries are committed to:
`07_Operations/Decision-Log/`

File naming convention:
`decision-[YYYY-MM-DD]-[initiative-name-slug].md`

The Decision-Log is masterpod's primary institutional memory for
strategy execution. It is the fine-tuning corpus for strategic
reasoning. An initiative that completes without a Decision-Log entry
is a defect — not an edge case.

### 6.3 Brief Archival

All initiative briefs are committed to the vault. Briefs are not
kept only in email. After the Named Owner acknowledges, the Founder
(or masterpod in Synthesis Mode) commits the brief to:
`02_Functions/01_Strategy-and-Capital/`

Email is the delivery mechanism. The vault is the record of truth.

### 6.4 Boundary with Operations Function

This protocol governs the **strategic brief and authority layer** only.
It does not govern:

- Project tracking (RAID log, gate reviews) — [[Operations-and-PMO-Blueprint-v1.0]]
- Sprint planning and engineering task management — [[Engineering-and-Technology-Blueprint-v1.0]]
- Team capacity allocation — [[Quintuple-HR-Foundation-Blueprint-v1.2]]

The handoff point: once a Strategic Initiative brief is accepted by
the Named Owner, the Named Owner uses Operations-layer tools
(RAID log, project tracker) to manage execution. This protocol
governs the brief, the authority, and the outcome record —
not the day-to-day execution mechanics.

---

## §7 — CROSS-REFERENCES

| Document | Relationship |
|---|---|
| [[Strategy-Blueprint-v1.0]] | Parent blueprint — this document is a P0 child of §6 |
| [[masterpod-Scope-v1.0]] | Governing persona — masterpod Synthesis and Orchestration Mode |
| [[Domain-Intelligence-Council-v1.0]] | HITL classification — masterpod RECOMMENDED, score 5 |
| [[Operations-and-PMO-Blueprint-v1.0]] | Operational layer — RAID log, gate reviews, project tracking |
| [[Vertical-Activation-Framework-v1.0]] | Highest-stakes application of this protocol |
| [[Fundraising-Strategy-Framework-v1.0]] | Capital-related initiatives use this protocol as execution layer |
| [[Canonical-Facts-v2026-05]] | Company context source for all initiative brief authoring |
| `07_Operations/Decision-Log/` | Destination for all completion and kill Decision-Log entries |

---

## §8 — VERSION CONTROL

### 8.1 Amendment Authority

**Founder only.** No other layer or persona holds amendment authority
over this Protocol. Consistent with [[Strategy-Blueprint-v1.0]] §7.1.

### 8.2 Version Increment Triggers

| Increment | Trigger |
|---|---|
| **Minor (v1.x)** | Brief format field addition or removal. Status update format change. Stage gate refinement. Cross-reference update. |
| **Major (v2.0+)** | Fundamental change to the five-stage flow. Kill protocol restructure. HITL classification change for masterpod. Scope boundary change (what qualifies as a Strategic Initiative). |

### 8.3 Changelog

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0.1 | 2026-05-25 | Two patches: (1) `access: full-read-all-team` added to YAML frontmatter (omitted in v1.0 authoring); (2) `Domain-Intelligence-Council-v1.0` link was temporarily repointed to `00_Domain-Intelligence-Council` to match the then-current filename; restored to `Domain-Intelligence-Council-v1.0` on 2026-05-26 after the file was renamed for VMA §7/§8 compliance. | Founder (Anand Ganesan) — co-authored with AI Chief Architect |
| v1.0 | 2026-05-25 | Initial protocol authored. Establishes five-stage initiative flow (Capture → Brief → Handoff → Execution → Close/Kill); Standard Initiative Brief format (11 mandatory fields); Weekly status update format with 🟢/🟡/🔴 protocol; Kill decision protocol with Decision-Log entry format; Completion protocol with Completion Memo format; Compliance and governance section with masterpod RECOMMENDED HITL operational rules and Decision-Log discipline; boundary with Operations function explicitly defined. Formalises the existing Founder email-with-document handoff baseline with standard format, acknowledgment requirement, and vault archival discipline. | Founder (Anand Ganesan) — co-authored with AI Chief Architect |
