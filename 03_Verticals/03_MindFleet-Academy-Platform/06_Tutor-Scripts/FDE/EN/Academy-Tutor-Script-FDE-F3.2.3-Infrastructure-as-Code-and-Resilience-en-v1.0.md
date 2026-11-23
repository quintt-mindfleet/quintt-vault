---
title: FDE-F3.2.3 — Infrastructure as Code and Resilience — Tutor Script
lesson_id: FDE-F3.2.3
strand: F3
strand_title: "Enterprise Integration and Architecture"
sequence: 6
language: en
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F3, Unit 7, Lesson 3
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F3-Enterprise-Integration-and-Architecture/F3.2.3_Infrastructure-as-Code-and-Resilience.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
target_tool: Edge-TTS
recommended_voice: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)
---


# Tutor Script — F D E-F3.2.3: Infrastructure as Code and Resilience

> **What this script does:** Voice tutor teaching F D E Strand F3, Unit 7, Lesson 3 — Infrastructure as Code and Resilience. Conversational one-on-one teaching style. Makes the material feel real through explanation, connection, and code.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle. Code examples are in English in all language versions.

---

## MAIN SCRIPT

### Opening — Nine Days to Rebuild

A payment reconciliation service loses its primary region. The team has a runbook, a warm standby, and confidence. The standby comes up in four hours.

It serves nothing, because three things were never in the definition. A message broker topic, created by hand during a launch-week emergency, with a retention policy that exists only in a console screenshot — the standby's producer publishes to a topic that does not exist. A TLS certificate, issued manually and installed on a load balancer — the standby has no certificate, so every client fails the connection before the service is ever reached. A scheduled job running on the old region's scheduler, whose definition was never exported — nobody discovers it is missing until the first settlement cycle, eleven days later, when nothing reconciles.

Four hours to restore the infrastructure; nine days to restore the *system*. The gap is the chapter, and its shape is general:

> **Your infrastructure is the part you declared, plus everything anyone ever did by hand. The first part rebuilds in minutes. The second part is discovered only by needing it.**

Nobody on that team was careless. Each hand-made resource was a reasonable response to a specific pressure — a launch deadline, a certificate that had to be issued somewhere, a job that had to run tonight. The failure was structural: there was no mechanism by which a hand-made resource became visible, and no test that would have noticed its absence.

[BRANCH: "What is infrastructure as code, really? We already write code for the app — what's different?"]
→ Alternative 1: Analogy

### The Rebuild Test, Applied to Infrastructure

For every part of your environment, ask: if this were deleted right now, could it be reconstructed exactly, from a definition in version control, without a human's memory? Yes means it is declared. No means it is accidental — and accidental infrastructure is authoritative in practice while being invisible in review, which is the worst combination available.

| Part of the environment | Declared | Accidental |
|---|---|---|
| Compute, networks, buckets, roles | In the plan; reproducible | Clicked once; undocumented |
| DNS records | Managed by the same pipeline | Edited in a registrar console |
| Certificates | Issued and renewed automatically | Installed by hand; expires on a date nobody owns |
| Scheduled jobs | Defined in the plan | Created in a scheduler UI |
| Secrets | Referenced by name from a managed store | Pasted into a console |
| Data | **Never reconstructable** — see below | — |

The last row is the important asymmetry, and it is where infrastructure-as-code stops.

### IaC Reconstructs the Environment, Not the Data

Infrastructure as code gives you a definition from which compute, network, identity and configuration can be rebuilt. It gives you nothing for data — a database defined in code has no rows in it. This produces the mistake that catches teams during their first serious restore: they run the plan, everything comes up green, and the system is empty. **Green does not mean restored.** The definition restores the ability to hold data, not the data.

| Layer | Reconstructed by | Guarantee measured in |
|---|---|---|
| Infrastructure | Applying the definition | Minutes; testable continuously |
| Configuration | Applying the definition | Minutes; testable continuously |
| Derived data — indexes, caches, aggregates | Rebuild from source | Minutes to hours; must be tested |
| Source data — records, documents, ledgers | Restore from backup | **RPO** — how much you lose |

That third row is the inheritance from earlier in the strand. A derived store that cannot be reconstructed from its source is not derived. A vector index, a cache and a dashboard are only disposable if their reconstruction is real.

### Drift, and Why It Is the Real Enemy

The plan says one thing; the environment says another. The difference is drift, and it has three sources, only one of which is a mistake. Emergency fixes during an incident — restore service now — are invisible to the definition and will be lost at the next apply. Console convenience — change one setting quickly — makes the definition a lie, because the next apply silently reverts it. And provider-side change — a provider deprecates or defaults differently — changes the environment without anyone acting.

The first is the most dangerous, because it is correct behaviour under pressure. An engineer fixing an outage should not be blocked by a pipeline; the system should make the fixed state capturable afterwards. That is a process property, and it needs a named step: any change made outside the pipeline is written back into the definition before the incident is closed.

> **An emergency change becomes permanent debt unless writing it back is part of closing the incident.**

### The Plan Is the Review Artefact

Infrastructure changes have a property that application changes do not: they can destroy state. A `terraform apply` that replaces a database is not a bad deploy; it is a data loss event with a progress bar. The control is that the change is reviewed as a plan — the computed diff, not the source — before it is applied. An approval on a plan that then changes is not an approval.

Three plan-level checks belong in every review: any resource marked for destruction or replacement; any change to identity, network or egress; and any resource whose protection flag is absent — the database that can be deleted by a typo. A fourth is cultural and worth stating: the plan should be small. A plan with two hundred changes is one nobody reviews.

State is a source of truth, so treat it as one. The mechanism behind IaC — the state file that maps definition to real resources — records every resource and its attributes, frequently contains secrets in plaintext, and whose loss means the environment is orphaned. It is remote, locked, versioned, access-controlled, and never committed. A state file in a repository is a credential leak with a resource inventory attached.

### Two Numbers: RPO and RTO

Resilience conversations stall because "how resilient is it" has no answer. Two numbers turn it into a requirement. RPO — recovery point objective — how much recent data may we lose? RTO — recovery time objective — how long may we be unavailable? Both are business decisions, not engineering ones, and both are usually determined by a sentence someone says rather than a document.

"We cannot lose a settlement that has been confirmed" makes RPO effectively zero for confirmed records, which forces synchronous durability, not nightly backup. "If the dashboard is down for an hour, finance waits" makes an hour an acceptable RTO for reporting, and nothing like it for the ledger.

The engineering value is that these two numbers decompose into specific mechanisms, and mechanisms cost money in a differentiable way:

| RPO | Mechanism | Cost |
|---|---|---|
| ~24 hours | Nightly backup | Lowest; longest restore, largest loss window |
| ~1 hour | Continuous archiving / WAL shipping | Moderate |
| ~0 | Synchronous replica in a second zone | High; latency penalty on every write |

| RTO | Mechanism | Cost |
|---|---|---|
| Days | Restore from backup, rebuild infrastructure | Lowest |
| Hours | Warm standby, pre-built images, tested plans | Moderate |
| Minutes | Active-active, automatic failover | Highest, and often conflicts with residency |

That last cell is the conflict F3.2.1 raised, and it does not go away here: automatic cross-region failover for data that must stay in one jurisdiction is not a resilience option. The honest answer is a standby inside the same jurisdiction, accepting a longer RTO — and saying so in the requirement rather than discovering it in the disaster.

### Three Words That Get Conflated

Replication, backup and rebuild are three different mechanisms with three different guarantees, and conflating them is how teams discover they have none of the three.

| Mechanism | Protects against | Does **not** protect against |
|---|---|---|
| **Replication** | Loss of a node or a zone | Deletion, corruption, ransomware — the error propagates in milliseconds |
| **Backup** | Deletion, corruption, ransomware, bad migration | Node failure, in itself — restoring is slow |
| **Rebuild** | Loss of everything derived | Loss of anything authoritative |

Replication is the most misunderstood. A replicated database is not backed up: if a migration deletes a column at 10:04, the replica deletes it at 10:04 too, faithfully, in another zone. **Replication protects availability; backup protects correctness.** A backup that shares the primary's credentials is not a backup. And a backup with no rebuild procedure protects correctness and not availability, which is the nine-day gap in the hook.

### The Only Backup That Exists Is One You Have Restored

A backup is a file. It is not a recovery capability, and the distance between the two is measured in the first restore attempt — which, if it happens during an incident, is the worst possible time to learn that the backup was partial, the credentials expired, the restore procedure references a tool version nobody has installed, or the restore takes nine hours against an RTO of two. None of these is exotic. All of them are found by a drill and by nothing else.

A restore that has never been run has an unknown RTO, and an unknown RTO is not a plan — it is a hope with a document attached.

Two forms of exercise, different purposes. A restore drill answers "can we recover, and how long does it take?" — a few hours, scheduled, non-disruptive, and its whole value is that it becomes boring. A game day or failure injection answers "what does the system do when this fails, in practice?" — it kills the gateway, expires the certificate, removes a replica, and observes whether the system abstains honestly or answers confidently from nothing.

The postmortem is part of the resilience system. Its shape includes what happened in a timeline, what the team believed and when, what made it better or worse, what will change with owners, and — the one teams omit — what will not change and why. Recording a deliberate non-action converts it from an omission into a decision.

### Closing the Strand

Six lessons ago this strand started with a procurement rejection over payment-data jurisdiction. It ends here, and the arc is worth seeing whole:

| Lesson | Question it settled |
|---|---|
| F3.1.1 Integration patterns | Where may this data go, and whose consent authorises it? |
| F3.1.2 Reliability and contracts | Can this effect be duplicated, and how do we make it exactly once? |
| F3.1.3 Identity and authorization | Who may invoke this, and where is the boundary that cannot be forgotten? |
| F3.2.1 Boundaries and deployment shape | What should be separate, and in which region does each part come to rest? |
| F3.2.2 Landing zones and containers | What environment does it land in, and what can it reach? |
| F3.2.3 Infrastructure as code and resilience | Can we rebuild it, and what happens when part of it stops existing? |

Every one of those is a question you will be asked by an enterprise customer's architect or counsel, and each has an answer that must be **checkable** rather than asserted.

[BRANCH: "Can you show me a real example of a backup that couldn't be restored?"]
→ Alternative 2: Examples

### The One That Matters

> **Resilience is not a property you assert. It is a procedure you have executed, with a measured duration.**

The hook's team had a runbook, a standby, and confidence. What they did not have was a completed reconstruction, so the three hand-made resources were invisible until the system needed them — and the nine days were spent discovering a definition that had never been true.

That is the whole of Strand F3 in one sentence. Every chapter asked the same question in a different register: is this claim checkable? A claim with an artefact behind it survives an enterprise review; a claim without one is a promise, and promises are what the F D E role exists to replace.

### Closing — What to Think About Before Strand F4

Three questions:

1. Name the three sources of drift. Which one is correct behaviour under pressure?
2. What is the difference between replication, backup and rebuild? Which one protects correctness?
3. Why does "green" not mean "restored"?

Before Strand F4 — Evaluation, Safety and Observability — think about this: the systems built in this strand now meet the discipline that decides whether they are any good — evaluation from intended use, RAG and agent measurement, and security, privacy and compliance applied to engineering rather than stated in a policy.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** Student asks "What is infrastructure as code, really? We already write code for the app — what's different?"
> **Purpose:** Explain infrastructure as code using a house-blueprint analogy.
> **Duration:** ~2 min

Think of it this way. Application code is the instructions for what a house does — where the doors are, how the lights turn on, how the thermostat works. Infrastructure as code is the blueprint for the house itself — the foundation, the wiring, the plumbing, the roof.

Here is the crucial difference. Application code describes behaviour. Infrastructure code describes *existence*. If you change the application code, the house still exists; it just behaves differently. If you change the infrastructure definition, you may be changing what exists — adding a room, moving a wall, deleting the water tank.

That difference has a consequence. A change to application code is usually reversible by shipping the old version. A change to infrastructure can destroy state. A deployment that replaces a database is not a bad deploy; it is a data loss event with a progress bar. So the control is different: you review the *plan* — the computed diff of what will change — before anything is applied.

Now here is the part the analogy makes crisp. Suppose you build a house from a blueprint. The blueprint is the definition. But during the build, someone orders an extra window by phone because it was faster, and the builder installs it but does not update the blueprint. The blueprint now describes a house that does not match reality. Next time someone builds from the blueprint, the window is missing. That is *drift*: the plan says one thing, the environment says another.

The rule the blueprint needs is simple: if you change the house outside the blueprint, you update the blueprint before the job is signed off. An emergency change becomes permanent debt unless writing it back is part of closing the job.

And here is the part that closes the analogy. The blueprint can rebuild the house. It cannot rebuild the *furniture* inside it. A blueprint restores the walls, the wiring, the plumbing — the ability to hold a home. The furniture, the photos, the documents inside are the data, and they need a completely different recovery mechanism: a backup, and a restore procedure you have actually run. Green — the house came up — does not mean restored — the home is back.

---

## ALTERNATIVE 2: EXAMPLES

> **Trigger:** Student asks "Can you show me a real example of a backup that couldn't be restored?"
> **Purpose:** Concrete examples of backup and reconstruction failures in production.
> **Duration:** ~2 min

Here are three examples of backup and reconstruction failures, and what each teaches.

**Example 1: The backup that was not isolated.** A payments company stored its database backups in the same cloud account as the live database, under the same credentials. When an attacker compromised the application, they had access to both the live database and its backups — and they deleted both. The company had a backup, but it was reachable with the primary's credentials, so it was a second copy of the same risk, not a recovery mechanism. The fix was to move backups to a separate account, under separate credentials, retained per policy. The lesson: a backup accessible with the primary's credentials is not a backup.

**Example 2: The restore that took nine hours.** A SaaS company had nightly backups and an RTO of two hours. When their database failed, they began a restore — and discovered the backup was partial, because one table had been excluded by an old filter. The restore they could perform was missing a table, and the complete backup was nine hours old. They also found the restore procedure referenced a tool version nobody had installed. The full restore took nine hours, against an RTO of two. The fix was not a faster backup. It was a restore drill, scheduled and non-disruptive, that would have discovered both problems before the incident. The lesson: a restore that has never been run has an unknown RTO.

**Example 3: The hand-made topic.** A payment reconciliation service lost its primary region. The standby came up in four hours — and served nothing, because a message broker topic had been created by hand during a launch-week emergency, with a retention policy that existed only in a console screenshot. The standby's producer published to a topic that did not exist. The topic was *accidental infrastructure*: it existed, it was authoritative, and it was invisible to the definition. The fix was not to re-document the topic. It was a reconstruction drill — rebuilding the environment from its definition into an empty account, with a completeness check that would have caught the missing topic. The lesson: your infrastructure is what you declared plus everything anyone ever did by hand, and only the first part rebuilds in minutes.

The pattern in all three: the failure was not a missing backup or a missing topic. It was a recovery capability that had never been exercised — so nobody knew whether the backup was complete, whether the credentials worked, whether the procedure was current, or whether the definition was true.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "What is infrastructure as code, really? We already write code for the app — what's different?" | After Opening — before "The Rebuild Test, Applied to Infrastructure" | Alt 1: Analogy |
| 2 | "Can you show me a real example of a backup that couldn't be restored?" | After "Closing the Strand" — before "The One That Matters" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
