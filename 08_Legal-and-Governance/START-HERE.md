---
title: "START-HERE — Legal and Governance"
type: orientation
status: living
version: v1.0
last_updated: 2026-12-24
review_cycle: 90d
review_owner: legalpod
last_reviewed: 2026-12-24
ratified_by: Anand Ganesan (Founder & MD)
ratified_date: 2026-12-24
review_triggers: [dpdp-rules, instrument-change, doc-set-change]
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - legalpod
  - masterpod
related:
  - "[[instruments-register-v0.1]]"
  - "[[founder-decisions-legal-v0.1]]"
  - "[[mou-outline-college-v1.0]]"
  - "[[b2c-enrolment-flow-v1.0]]"
vault_path: "Quintuple-KB/08_Legal-and-Governance/START-HERE.md"
tags: [legal, orientation, instruments, dpdp]
---

# START-HERE — Legal and Governance

**This folder did not exist until 24 December 2026**, while nine places in the vault routed legal questions to it. It exists now because the function needs a home that is not a sales folder, and because four decisions are blocking instruments.

## 1. What this function is for

It produces the paper: the instruments an institution or a learner signs, the position behind each one, and the record of what was decided and when.

**It does not give legal advice.** It drafts against positions the Founder sets, and it says plainly when a question needs counsel.

**The number:** instruments ready to sign, and days from verbal agreement to countersignature. Both are currently blocked at zero.

## 2. Start by role

| If you are… | Your job | Open | First action |
|---|---|---|---|
| **Founder** | Decide the five open positions | [[founder-decisions-legal-v0.1]] | Answer one line per decision; each unblocks an instrument |
| **legalpod** (agent) | Draft instruments against decided positions | [[instruments-register-v0.1]] | Take the highest-priority missing instrument and draft it |
| **salespod** | Supply the commercial schedule | [[mou-outline-college-v1.0]] §2 | Never send paper that this folder has not produced |
| **cfopod** | Invoice against a signed instrument | — | No invoice without an executed instrument |

## 3. The authority map

| Tier | Meaning | Who |
|---|---|---|
| **T1** | Draft, redline, summarise, flag | legalpod |
| **T2** | Approve a standard position already decided | Founder, on legalpod's draft |
| **T3** | Decide a position that has no precedent | **Founder only** — never delegated, never inferred |

**The rule that matters:** a position is decided once and recorded here. It is not re-argued per institution, and it is not invented in a meeting.

## 4. The clock

| Ritual | When | Output |
|---|---|---|
| Instrument review | On every draft, before it is sent | A redline summary and one of: send, hold, escalate |
| Position review | Quarterly, or on any DPDP development | Updated decision record |
| Register check | Monthly | Missing instruments, ageing instruments |

## 5. The document map

```
08_Legal-and-Governance/
├── START-HERE.md
├── founder-decisions-legal-v0.1.md   five open decisions, with recommendations
└── instruments-register-v0.1.md      every instrument, its status and its blocker
```

**Where things are now**

| You want | Open |
|---|---|
| What has been decided, and what has not | [[founder-decisions-legal-v0.1]] |
| Which instruments exist and which block Stage 0 | [[instruments-register-v0.1]] |
| The college MoU brief | [[mou-outline-college-v1.0]] (in `04_Sales`, as a sales artefact) |
| The B2C instruments the flow needs | [[b2c-enrolment-flow-v1.0]] §2 |

## 6. What is not yet true

- **No executable instrument exists.** Not one. The MoU is a brief, the enrolment terms and privacy notice are missing, and the FQP certification agreement is referenced but unwritten.
- **Five positions are undecided**, and every instrument depends on at least one of them.
- **The archived versions are unusable.** The College MoU template and the Student Enrolment Terms archived on 13 November 2026 are superseded; they must not be revived as a shortcut.
- **No counsel engagement.** Where a question needs an opinion rather than a position, there is currently no one to ask.

## 7. Lumi — the first run

This branch inherits the vault's trainer. For a legal function the first run is shorter: the five decisions, the instrument register, and one drill — *"a college sends you its own MoU template. What happens next?"* (Answer: it is reviewed by legalpod against the decided positions, and any clause touching data, liability, or refunds goes to the Founder; it is never signed as received.)

Record completion here: `Lumi first-run completed YYYY-MM-DD by NAME.`

## 8. Working with an agent

An agent may draft, redline, and refuse. An agent may not choose a position, sign, or send anything to a counterparty. Every draft enters as `draft`; the merge gate decides what becomes doctrine.

## 9. What this branch may change

Its own folder in full. Prices, commercial terms and any position in the decision record by Founder decision only. Merges are weekly, by masterpod, on the Founder's approval.

---

## Change log

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-12-24 | Created. The legal home the vault had been routing to since before it existed. |

---

**Ratified 24 December 2026** by Anand Ganesan, Founder and MD, on review. Amendments follow the review cycle and the merge gate.
