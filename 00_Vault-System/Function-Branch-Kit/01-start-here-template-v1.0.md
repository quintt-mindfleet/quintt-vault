---
title: "START-HERE Template"
type: template
status: living
version: v1.0
last_updated: 2026-12-24
review_cycle: 180d
review_owner: Founder
last_reviewed: 2026-12-24
ratified_by: Anand Ganesan (Founder & MD)
ratified_date: 2026-12-24
review_triggers: [vault-architecture-change]
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - masterpod
related:
  - "[[00-function-branch-standard-v1.0]]"
  - "[[02-lumi-charter-v1.0]]"
  - "[[03-lumi-onboarding-business-sales-and-gtm-v1.0]]"
vault_path: "Quintuple-KB/00_Vault-System/Function-Branch-Kit/01-start-here-template-v1.0.md"
tags: [vault-system, template, start-here]
---

# START-HERE Template

**Copy this into a new function branch, replace every ALL-CAPS token, delete the guidance in italics, and nothing else.** The nine sections are the minimum a stranger needs in order to act: what the function is for, who does what, who may decide, when things happen, where the documents are, what state they are in, how to be trained, how to work with an agent, and what this branch may change.

The working example is `02_Functions/06_Business-Sales-and-GTM/START-HERE.md`. Where this template and that document disagree, the template wins and the example is corrected.

---

```markdown
---
title: "START-HERE — FUNCTION_NAME"
type: orientation
status: draft
version: v1.0
last_updated: YYYY-MM-DD
review_cycle: 90d
review_owner: FUNCTION_INCHARGE_POD
last_reviewed: YYYY-MM-DD
review_triggers: [doc-set-change]
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
vault_path: "Quintuple-KB/02_Functions/XX_FUNCTION-NAME/START-HERE.md"
tags: [orientation, FUNCTION_SLUG]
---

# START-HERE — FUNCTION_NAME

**Read this first, then take the Lumi first-run in §7 before opening anything else.** Fifteen minutes here plus forty-five with Lumi is faster than a week of reading in the wrong order.

## 1. What this function is for

ONE PARAGRAPH: the mandate, in plain language, and the one number the function owns.
*Guidance: if the function owns no number, name the artefact it is accountable for producing. A function that owns neither is not a function.*

**The number:** MEASURE, reviewed CADENCE, by WHO.

## 2. Start by role

| If you are… | Your job this cycle | Open | First action |
|---|---|---|---|
| FUNCTION_INCHARGE | ACCOUNTABILITY_SENTENCE | DOC | FIRST_ACTION |
| REPORTEE_ROLE (2–3) | EXECUTION_SENTENCE | DOC | FIRST_ACTION |
| POD_1 (agent) | SCOPE_SENTENCE | DOC | FIRST_ACTION |
| POD_2 (agent) | SCOPE_SENTENCE | DOC | FIRST_ACTION |

*Guidance: name the personas this function actually invokes. Two primary, the rest on call. Eight resident personas produce an incharge with eight half-trained roles.*

## 3. The authority map

| Tier | Meaning | Who holds it |
|---|---|---|
| T1 | Act autonomously | PODS |
| T2 | Act after named review | INCHARGE |
| T3 | Founder only | Founder, via masterpod at merge |

## 4. The clock

| Ritual | When | Who | What it produces |
|---|---|---|---|
| CADENCE_ITEM | WHEN | WHO | OUTPUT |

## 5. The document map

TREE_OF_THE_FUNCTION_FOLDER, one line per folder saying what it holds.

**Where things are now**

| You want | Open |
|---|---|
| … | … |

**Superseded and void**

| Document | Standing |
|---|---|
| … | … |

## 6. What is not yet true

*Guidance: the section most likely to be deleted and the one that prevents the most wasted work. List the documents that do not exist, the decisions that are not ratified, and the dependencies owned by another function.*

## 7. Lumi — the first run

**Lumi is the function's trainer, not its author.** She teaches how to read what is here; she writes nothing.

- **First run:** 45 minutes, once, with the function's incharge. Script: [[03-lumi-onboarding-FUNCTION_SLUG-v1.0]].
- **Record it here when done:** `Lumi first-run completed YYYY-MM-DD by NAME.` One line. Lumi does not write it; the incharge does.
- **Refresher:** on every merge that adds or replaces a primary document, and at 90 days regardless.

## 8. Working with an agent

*Guidance: what an agent may draft, what it may never publish, and how to escalate. Copy the three sentences below and adapt them; do not leave this section empty.*

An agent may draft, structure, check, and refuse. An agent may not publish, sign, price, or claim a customer. Every agent output enters as `draft`, and the merge gate in [[00-function-branch-standard-v1.0]] decides what becomes doctrine.

## 9. What this branch may change

Own folder in full. Vault-level documents and other functions by proposal only. Prices and instruments never. Merges are weekly, by masterpod, on the Founder's approval — see [[00-function-branch-standard-v1.0]].
```

---

## What each section prevents

| Section | The failure it prevents |
|---|---|
| 1 | A function that cannot say what it owns, which is a function that produces activity instead of results |
| 2 | Someone opening the wrong document first and concluding the function is about marketing |
| 3 | An agent acting at a tier nobody granted it |
| 4 | Rituals that exist in someone's calendar but nowhere in writing |
| 5 | The vault becoming a place people search rather than a place people are routed |
| **6** | Building on a document that does not exist, or assuming a ratification that never happened |
| 7 | Lumi being treated as the answer instead of the guide |
| 8 | Output that reads like doctrine because nobody said what tier it entered at |
| 9 | A branch quietly becoming a second canon |

---

## Change log

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-12-24 | Created. Nine sections, the ALL-CAPS substitution convention, and the failure each section prevents. |

---

**Ratified 24 December 2026** by Anand Ganesan, Founder and MD, on review. Amendments follow the review cycle and the merge gate.
