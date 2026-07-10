---
title: "Edu OS — ADR-P006 — Deployment Topologies & Custody of the Governance Guarantee"
type: vertical-adr
id: ADR-P006
status: living
version: v0.2
last_updated: 2026-07-10
owner: Anand Ganesan (Founder & MD)
decision_maker: "Founder (AG)"
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod]
related:
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]"
  - "[[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]]"
  - "[[Edu-OS-ADR-P005-Institution-Provisioning-and-Student-Identity-v0.1]]"
  - "[[Edu-OS-RLS-Policy-Design-v0.1]]"
  - "[[Edu-OS-Audit-Observability-and-Risk-Governance-v0.1]]"
  - "[[Edu-OS-Governance-Architecture-v0.1]]"
  - "[[Edu-OS-SPEC-P002-Tutor-Retrieval-Corpus-v0.1]]"
  - "[[Edu-OS-Consent-and-Guardian-Authorization-v0.1]]"
  - "[[Edu-OS-Commercial-Narrative-and-Proposal-Execution-Register-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/03_ADR/Edu-OS-ADR-P006-Deployment-Topologies-and-Custody-v0.1.md
tags: [edu-os, adr, custody, deployment-topology, rls, superuser, data-processor, dpdp, sovereignty, model-agnosticism, stage-4]
---

# Edu OS — ADR-P006 — Deployment Topologies & Custody of the Governance Guarantee

## 1. Status & Scope

**Draft** (v0.1, authored 2026-07-10, S-59). Authored under amendment discipline: Stage-4
commercial work surfaced a design gap the vault does not answer, and the packet stopped to
close it rather than resolve a design question inside a pricing artifact.

**In scope:** the enumeration of deployment topologies; what the governance guarantee *means*
in each; who holds the principals capable of disabling it; the model-layer processor boundary;
the fail-closed rule; and the attestation seam that makes the guarantee provable by a third
party rather than asserted by the vendor.

**Out of scope:** pricing or packaging of any topology (R43); SLA terms (R48); the hardware
BOM of any customer-hosted deployment (explicitly *not ours* — D6); the choice of a specific
attestation standard (OQ-3); model-quality evaluation (a build-track concern).

## 2. Context

### 2.1 The guarantee, and the assumption underneath it

The load-bearing product claim is **"the database makes it impossible."** Isolation and access
control are DB-layer-enforced — RLS, grants, `SECURITY DEFINER` chokepoints — never
application-enforced. The demo proof is adversarial: a deliberately-wrong cross-tenant query
returns zero rows. Proven end-to-end on hosted at S-56.

That claim carries an unstated premise: **we operate the database, and we operate the model.**

Both premises are now false, or about to be:

1. **The model layer moved.** Bedrock was chosen for jurisdiction (in-India inference), not
   capability. Sarvam-30B (Apache-2.0, Indian-language-native, small-active-parameter MoE) is
   the ruled core model for MindFleet (founder ruling, S-59). Its managed API places a third
   party in the path of student learning interactions.
2. **The database layer will move.** The B2G motion points at state data centres and, for the
   strongest sovereignty story, at school-owned on-prem hardware. In those topologies the
   customer — not the vendor — holds the operating principals.

### 2.2 The technical fact that forces this ADR

**In PostgreSQL, a superuser bypasses row-level security.** This is not a misconfiguration; it
is documented behaviour. Further, a table's **owner** bypasses RLS on that table unless
`FORCE ROW LEVEL SECURITY` is set — and a superuser can, in any case, `ALTER POLICY` at will.

Therefore: in any topology where a principal outside our control holds superuser or table
ownership, **the sentence "the database makes it impossible" is false as stated.** Not
weakened. False.

A false governance claim, discovered by a government technical due-diligence reviewer, is
existential. It is worse than having no claim, because it converts every other true claim into
a suspect one. This ADR exists so that we never make it.

### 2.3 The second boundary: the model as data processor

Under ADR-P001 the institution is the Data Fiduciary and Edu OS is a Data Processor. When
inference is served by a managed third-party API, that vendor becomes a **sub-processor of
minors' learning data**.

A public rate card is not a Data Processing Agreement. It supplies no no-training commitment,
no residency clause, no sub-processor disclosure, no breach-notification term. The DPDP
obligations do not evaporate because the vendor is Indian, sovereign, or well-regarded.

A related hazard, observed on the ruled vendor's published terms: **credits are pooled across
APIs, and when the pool is exhausted every API stops.** There is no graceful degradation. In a
statewide deployment this makes product availability a function of a prepaid balance. That is
not merely an operational risk; it is a governance failure mode, because an unavailable
governed path invites an ungoverned fallback.

## 3. Decisions

### D1 — The topology enum is closed. Every deployment declares exactly one.

| ID | Name | Model layer | Data layer | Operator |
|---|---|---|---|---|
| **T0** | Demo / Evaluation | any | vendor-hosted | Quintuple |
| **T1** | Managed SaaS | managed API or self-hosted | Quintuple-operated, multi-tenant | Quintuple |
| **T2** | Dedicated Tenant | as T1 | Quintuple-operated, single-tenant | Quintuple |
| **T3** | Customer-Hosted | self-hosted or customer-supplied | customer data centre or school on-prem | **Customer** |

No fifth topology exists without amending this ADR. Every proposal, contract, SLA, and pricing
line names its topology. An artifact that does not name its topology has not specified its
governance guarantee.

### D2 — The Custody Invariant

> A governance control is a **guarantee** only where no principal in the operating topology can
> unilaterally disable it without leaving an immutable, externally-verifiable trace.

Two separable properties:

- **Non-bypass (prevention).** No principal can read or write outside their scope.
- **Tamper-evidence (detection).** Any attempt, successful or not, leaves a trace that the
  attempting principal cannot alter or erase.

Where prevention is unattainable, **the guarantee degrades to detection and MUST be declared as
such, in the same sentence, in every artifact that states it.** Silence on the degradation is a
misrepresentation.

### D3 — Superuser is a first-class governance principal, and is named per topology

1. **`FORCE ROW LEVEL SECURITY` is mandatory on every tenant-scoped table.** Table ownership
   must not be a bypass. This is machine-asserted, not assumed (C1).
2. **The application role is never the table owner and never a superuser.** Machine-asserted (C2).
3. **T0–T2:** Quintuple holds superuser. The guarantee is **prevention**. The claim "the
   database makes it impossible" stands, unqualified.
4. **T3:** the customer holds superuser, or holds physical access to the machine, which is
   equivalent. The guarantee is **detection**. The claim is restated, always, as:

   > **"The database makes it impossible without leaving a proof."**

   This is not a weaker sales position. It is a stronger one: it asks neither party to trust
   the other. In T0–T2 the customer trusts us not to look. In T3 nobody has to trust anybody —
   the trace is anchored outside both parties' control.
5. **T3 detection is only real if the audit trail leaves the box.** The hash-chained audit log
   with RFC-3161 / WORM anchoring specified in the Audit & Observability design is promoted
   from *designed* to **required** for any T3 deployment (C5). An audit log a superuser can
   truncate is not evidence.

### D4 — The model-layer processor boundary

1. **Any managed inference API carrying real student turns requires, in writing, before first
   production use:** a Data Processing Agreement; an explicit no-training-on-our-data
   commitment; an in-India residency clause; sub-processor disclosure; and breach notification
   aligned to the 72-hour obligation. **Absent all five, only synthetic or demo corpora may
   transit that provider.** T0 is therefore always available; T1+ is not, until the paper exists.
2. **Data minimisation at the boundary is a hard invariant.** The payload crossing to any
   inference provider carries the retrieved chunks and the conversational turn — and **no
   student identifier, no roll number, no name, no email, no tenant name.** A pseudonymous,
   rotating session identifier only. Machine-asserted (C4).

   *This is load-bearing, not hygienic.* It is what allows a third-party model to serve a
   governed education system at all: the provider sees pedagogy, never a child.
3. **The provider is a config slot, never a dependency.** LiteLLM is the mandatory chokepoint.
   **At least two providers are configured and reachable at all times.** The default is the
   ruled core model (Sarvam-30B). The standing fallback is the **same model, self-hosted from
   its Apache-2.0 weights** — which means our exit costs a config change and the vendor knows it.

   Sovereignty is a property of controlling the weights, not of the vendor relationship.

### D5 — Fail-closed. Always.

If the inference provider is unavailable — outage, rate limit, exhausted credit pool, revoked
key — the tutor **abstains**. A governed refusal is a correct product state; SPEC-P002 already
defines it. The system MUST NOT degrade to an ungoverned path, an un-grounded model, or a
provider lacking the D4 paper.

Operationally: balance-floor alerting well above zero; automatic top-up; per-API cost
attribution so that speech or analytics spend can never starve teaching; circuit-breaker to the
second provider slot.

**A governance control is not an obstacle to route around.** The standing rule holds at the
model boundary exactly as it holds at the ledger.

### D6 — Customer-hosted hardware is outside our BOM

In T3 the hardware is procured, owned, and capitalised by the customer — a state education
department's school-infrastructure capital line, or the institution itself. Quintuple supplies
the governed operating system, never the silicon.

**Rationale (design, not commercial):** capital intensity in the vendor destroys the
"expansion is architecturally free" property of the platform. Every state would become a
procurement rather than a configuration. The custody consequence is accepted deliberately —
the customer holding the machine is *why* T3's sovereignty story works, and D3.4 states
honestly what that costs.

The commercial expression of this decision (packaging, price, who signs) belongs to R43 and is
not decided here.

### D7 — The attestation seam: the guarantee must be third-party provable

The credential-handover demo — *"here are the credentials, try to break it"* — is the
governance guarantee converted from claim to experience. This ADR promotes it from a sales
move to an **artifact**:

> A **Governance Conformance Suite**: a runnable, adversarial test battery, executable **by the
> customer or an auditor against their own deployment**, that asserts cross-tenant isolation,
> scope refusal, ledger immutability, boundary data-minimisation, and audit-chain continuity.
> Its output is signed and anchored.

The suite runs identically in T0–T3. In T3 it is the *only* way the customer can verify us and
we can verify them. It is also the artifact that makes certification and spec-authorship
possible: a requirement that can be tested is a requirement that can be written into a tender.

## 4. Alternatives Considered

**A — Single topology (Managed SaaS only).** Simplest; guarantee is uniformly prevention.
*Rejected:* forecloses the state-data-centre and on-prem paths, which are the strongest
sovereignty positions available and the ones that map onto government capital budgets. It would
trade the best commercial structure for a documentation convenience.

**B — Claim prevention in all topologies.** *Rejected, emphatically.* It is false. Postgres
superuser bypasses RLS. A vendor that overstates a security guarantee to a government buyer has
committed the one unrecoverable error. This alternative is recorded only so that it is on the
record as considered and refused.

**C — Application-layer enforcement in T3, since the DB is not ours.** *Rejected:* contradicts
the standing product rule. App-layer WHERE-filtering is insufficient as a governance guarantee
in any topology. Weakening it where the stakes are highest inverts the principle.

**D — Refuse T3 entirely on custody grounds.** *Rejected:* T3's detection-grade guarantee, with
off-box anchoring, is stronger than the *prevention*-grade guarantee of a vendor the customer
must simply trust. Refusing T3 would forfeit the sovereignty argument to competitors who will
make it with less rigour.

**E — Self-host the model from day one, no managed API.** *Rejected for now:* idle GPU cost at
current volume exceeds managed-API cost by a wide margin. Self-hosting is retained as the D4.3
standing fallback and becomes the default when the crossover conditions in R42 are met. The
decision is a cost decision, not a governance one — because we hold the weights either way.

## 5. Consequences

**Positive.**
- The governance claim becomes topology-precise and therefore survives adversarial DD.
- T3 becomes sellable *because* the guarantee is honestly stated, not despite it.
- Off-box audit anchoring (previously designed, unbuilt) acquires a hard requirement and a date.
- Boundary data-minimisation (D4.2) materially shrinks the DPDP processor exposure and is a
  clean, demonstrable answer to "what does Sarvam see?" — pedagogy, never a child.
- Two-provider configuration converts model-agnosticism from a claim in a deck into a running
  property of production.

**Negative, and accepted.**
- **T3 exposes our corpus and prompt IP to the customer's machine.** Unresolved (OQ-1). This is
  a real cost of the sovereignty story and it is not waved away.
- T3's guarantee is detection, not prevention. Every T3 proposal must say so, in the sentence
  where the claim is made. Sales will feel this as friction. It is the friction of being correct.
- Maintaining a live second provider slot costs configuration, testing, and some spend.
- The Governance Conformance Suite (D7) is net-new build.

**Blocks / unblocks.**
- **Blocks R43** (Pricing Model & Packaging): price and packaging are per-topology; the CapEx/OpEx
  split of T3 cannot be authored before D6 exists. R43 does not open until this ADR is `living`.
- **Blocks R48** (Support, Implementation & SLA): SLA terms differ per topology, and D5's
  fail-closed rule is an SLA input.
- **Feeds R49** (Commercial Risk Register): vendor concentration, credit-pool availability,
  T3 IP exposure.
- **Elevates the carried Stage-3 END-bar.** A DD-true from-zero rebuild (`db push` clean
  0001→head + re-runnable seeds) is not a due-diligence nicety; it is a **prerequisite of T3**.
  A hand-assembled database cannot be stood up inside a state data centre. This ADR moves that
  item from "should" to "must," with T3 as its forcing function.

## 6. Conforming Cascade

| ID | Action | Status |
|---|---|---|
| C1 | `FORCE ROW LEVEL SECURITY` asserted on every tenant-scoped table — **verified against hosted, not assumed** (false-green discipline: local-green ≠ hosted-green) | open |
| C2 | Machine assertion: application role ∉ {table owner, superuser}; superuser inventory per environment | open |
| C3 | LiteLLM: ≥2 configured providers; circuit-breaker; fail-closed abstain on provider unavailability (D5) | open |
| C4 | Boundary data-minimisation test: assert no student identifier, name, roll number, or tenant name in any provider payload (D4.2) | open |
| C5 | Off-box, append-only, hash-chained audit anchoring — promoted to **required for T3** | open |
| C6 | Governance Conformance Suite — customer-runnable, signed output (D7) | open |
| C7 | DPA + no-training + residency + sub-processor + breach terms obtained from the inference vendor before any real student turn transits (D4.1) | open — founder action |

Until C7 closes, **only T0 (synthetic / demo corpora) may use the managed API.** This is a hard
gate and it is not waived by pilot urgency.

## 7. Open Questions

- **OQ-1 (T3 IP exposure).** Mechanism to protect the governed-lesson corpus and system prompts
  on customer-owned hardware. Encryption at rest with vendor-held keys is defeated by physical
  access; attestation-gated key release (TPM/Secure Enclave class) is the candidate direction.
  Blocks nothing today; blocks the first T3 signature.
- **OQ-2 (joint custody).** Whether a dual-control superuser model — customer + vendor, neither
  acting alone — is operationally realistic in a state data centre, and whether it would upgrade
  T3 from detection to prevention.
- **OQ-3 (attestation standard).** ISO/IEC 42001 vs SOC-2 vs a bespoke, tender-writable
  conformance spec. The third option is the one that authors the category (moat pillar 2); the
  first two are the ones procurement already recognises. Likely both, sequenced.
- **OQ-4 (vendor paper).** Does the ruled inference vendor offer a DPA with the D4.1 terms at
  any tier, including its Business tier? Unknown. Founder/vendor action. Gates C7.

## 8. Amendment Protocol

Amended, not rewritten. `draft → living` (on review) → `locked` (on founder ratification).

**Load-bearing and requiring founder ratification to change:** D2 (the Custody Invariant),
D3.4 (the T3 restatement of the claim), D4.2 (boundary data-minimisation), D5 (fail-closed),
D6 (hardware outside our BOM). These carry governance and vision implications.

D1's topology enum extends by amendment only. D4.3's provider defaults are a Brain-owned
technical choice and change without founder ratification, provided the two-slot rule and the
Apache-2.0 self-host fallback survive intact.

## 9. CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v0.2 | 2026-07-11 | status draft→living. Ruled to `living` by the Chief Product Architect under the Part-A authority boundary (decide-and-inform): the five load-bearing rulings (D2 custody invariant, D3.4 FORCE-RLS + honest T3 detection restatement, D4.2 processor boundary + two-provider rule, D5 fail-closed, D6 hardware-outside-BOM) are architectural, pressure-tested, and change no vision/mission/goal; DPDP is now a stated national-platform property (DIKSHA), which validates provable custody as the differentiator. Unblocks R43 + R48. Founder escalation reserved to a single clause — the T3 "detection not prevention" restatement (what we tell a customer). Open questions OQ-1/OQ-3 remain open, as a live ADR requires. | Founder (AG) — with Chief Product Architect |
| v0.1 | 2026-07-10 | Initial draft (S-59). Authored under amendment discipline when Stage-4 commercial authoring surfaced a design gap: the claim "the database makes it impossible" silently assumed Quintuple operates both the database and the model, and both premises are now false. Establishes the closed topology enum T0–T3 (D1); the Custody Invariant separating prevention from detection (D2); superuser as a first-class governance principal, `FORCE ROW LEVEL SECURITY` mandatory, and the honest T3 restatement — "the database makes it impossible without leaving a proof" (D3); the model-layer processor boundary with the five-term DPA precondition, the hard boundary data-minimisation invariant, and the two-slot provider rule with an Apache-2.0 self-host fallback (D4); fail-closed abstention on provider unavailability, motivated by the vendor's pooled-credit kill switch (D5); customer-hosted hardware outside the Quintuple BOM, preserving the ≈₹0-marginal-per-state platform property (D6); and the Governance Conformance Suite as the third-party-provable attestation seam (D7). Five alternatives recorded, including the explicitly refused "claim prevention in all topologies." Conforming cascade C1–C7; C7 gates all real-student use of any managed inference API. Blocks R43 and R48; feeds R49; elevates the carried Stage-3 from-zero rebuild from due-diligence nicety to T3 prerequisite. | Founder (AG) — with Chief Product Architect |
