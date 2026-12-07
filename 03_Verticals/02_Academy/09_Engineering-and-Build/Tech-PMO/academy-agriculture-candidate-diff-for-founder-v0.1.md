# Agriculture candidate: full source-to-candidate diff for Founder decision (v0.1)

**Status:** for Founder decision. Not approved. Not loaded. Not published.
**Pack:** `FDE-SC-AGR-01` (learner-text repairs; review §106–§107).
**Source (unmodified):** `google_drive/fde-agriculture-and-food-project-scenario-v0.1.md`, SHA-256 `ab423dbf443422aa3c404eae3aee18be0d9a653ab9397b3e44512547049c0a56`.
**Candidate:** `reports/t16-agriculture-candidate.md` (outside the vault), SHA-256 `67f0af4a25c29a88e4f4bdb0f16e8ff65c8e81ea05d9878e643892598539668e`.
**Note:** the original repair proposal the Founder saw on 2026-12-05 cannot be located. The diff below is the only available record of the changes.

## Full diff (`diff -u`, verbatim from Arena 2)

```diff
--- google_drive/fde-agriculture-and-food-project-scenario-v0.1.md	2026-12-06 10:40:42.460914312 +0000
+++ reports/t16-agriculture-candidate.md	2026-12-06 10:45:47.369137839 +0000
@@ -1,23 +1,6 @@
----
-title: "FDE Agriculture and Food Scenario — Request Review Companion"
-type: vertical-kb
-status: draft
-version: v0.1
-last_updated: 2026-11-23
-owner: Anand Ganesan (Founder & MD)
-classification: Hybrid IP
-agent_scope: internal-exclude
-related:
-  - "[[fde-industry-scenario-and-project-blueprint-v0.1]]"
-  - "[[fde-technology-support-project-scenario-v0.1]]"
-  - "[[fde-graduate-capability-map-v0.1]]"
-vault_path: "Quintuple-KB/03_Verticals/02_Academy/12_Programmes/02_Forward-Deployed-Engineer-Programme/02_Practice-and-Application/02_Industry-Scenarios/fde-agriculture-and-food-project-scenario-v0.1.md"
-tags: [academy, fde, practice, industry-scenario, draft]
----
-
 # FDE Agriculture and Food Scenario — Request Review Companion
 
-**Pack `FDE-SC-AGR-01`, v0.1 — draft for Founder review.** This organisation, data, guidance and events are fictional. The pack proposes a learning scenario; it is not an approved formal assessment case, an actual customer, a legal position, a deployed system or permission to use external services. It follows [[fde-industry-scenario-and-project-blueprint-v0.1]] and the reviewed Technology scenario's F1–F5 structure. The same learner project continues across stages.
+**Pack `FDE-SC-AGR-01`, v0.1.** This organisation, data, guidance and events are fictional. This is a formative learning scenario, not a formal assessment case, an actual customer, a legal position or a deployed system. It does not grant permission to use external services. The same learner project continues across stages.
 
 ## 1. Organisation, purpose and boundaries
 
@@ -68,11 +51,11 @@
 
 ## 4. F1–F5 progressive project
 
-The actions and working outputs below are **proposed formative practice content**, not a formal rubric, scoring criteria, a prerequisite gate, a specific software schema or proof that a practice environment exists. Learners study the corresponding written lessons and tutor explanations first. The same repository and project carry forward; permitted alternatives and actual access rules are future decisions.
+The actions and working outputs below are formative practice, not a formal rubric, scoring criteria, a prerequisite gate, a specific software schema or proof that a practice environment exists. Learners can study the corresponding written lessons first. The same project carries forward.
 
 ### F1 — Understand and build the foundation
 
-**Input:** rows A–E and the exercise contract above. **Learner action:** explain the problem and human role, create a GitHub repository when an approved access approach exists, and direct a coding agent to help build a small application to view or process the fictional records. Apply the F1 concepts of Python, TypeScript, Git, HTTP, async and models as relevant; explain technology choices rather than assume every taught tool must appear in the application.
+**Input:** rows A–E and the exercise contract above. **Learner action:** explain the problem and human role, then build a small application to view or process the fictional records using external or local work. External or local coding tools may assist; Academy does not run code automatically. Apply the F1 concepts of Python, TypeScript, Git, HTTP, async and models as relevant; explain technology choices rather than assume every taught tool must appear in the application.
 
 **Working handoff:** repository, fictional fixtures, setup/run explanation, basic application or equivalent demonstrable local work and a decision note. **Check:** A, B, C and E satisfy the stated record contract; D is rejected or visibly reported. Predict and test missing fields and a category outside the exercise list. Record actual execution separately from a proposed command or an agent's claim. No real credentials or personal data go into the project.
 
@@ -100,31 +83,18 @@
 
 **New fact:** the supply operations lead asks for material to discuss with a prospective internal sponsor; no purchase, deployment, revenue or saving is established. **Learner action:** Demonstrate a fictional supply-information flow and identify what would be needed to substantiate a waste-reduction claim. Prepare a short problem/stakeholder summary, evidence-grounded demonstration, value/assumptions and cost note, and a proposed handover or commercial artefact. A pricing or business-model hypothesis must be labelled as a hypothesis and checked against evidence; the case specifies no market price.
 
-**Working handoff:** repository link under later approved access arrangements, demonstration, value/assumptions note and handover or proposal. **Check:** distinguish fictional facts, actual work, simulated results and proposed benefits. Identify the stakeholder (supply operations lead considering whether staff can locate operational information consistently) and a decision they could make without inventing a customer, contract, safety approval or measured outcome.
-
-## 5. Cross-stage evidence and tutor support
+**Working handoff:** repository link or equivalent local work, demonstration, value/assumptions note and handover or proposal. **Check:** distinguish fictional facts, actual work, simulated results and proposed benefits. Identify the stakeholder (supply operations lead considering whether staff can locate operational information consistently) and a decision they could make without inventing a customer, contract, safety approval or measured outcome.
 
-Carry forward the problem and authority note from F1, the task/source note from F2, the mock integration contract from F3 and actual-versus-expected evidence from F4 into the F5 explanation. Learners can revisit their earlier choices as new facts appear. Exact filenames, repo permissions, submission channel and mandatory evidence are not decided here.
+## 5. Cross-stage evidence
 
-**Candidate teaching response patterns, internal:**
-- If the learner explains a valid design, ask about an alternative and an explicit failure it might miss.
-- If the coding agent says it passed tests, ask what actually ran and where evidence is visible; never invent execution.
-- If the learner treats B as an approved outcome, point back to the supplied facts and ask which missing authority or policy would need confirmation.
-- If a learner proposes an unauthorised action or real data, restate the boundary and use the fictional mock; escalate concerns appropriately.
-- If a learner is stuck, return to one lesson concept and a smaller question or alternative explanation, without silently doing the project for them.
+Carry forward the problem and authority note from F1, the task/source note from F2, the mock integration contract from F3 and actual-versus-expected evidence from F4 into the F5 explanation. Learners can revisit their earlier choices as new facts appear.
 
-These are illustrative approaches, not a fixed tutor script, grading engine or automatic classification of learners. The tutor is distinct from any external coding agent; faculty and formal assessment roles follow separately approved rules.
-
-## 6. Equivalence, assignment and review
+## 6. Scenario comparability
 
 The pack uses the same capability spine as the Technology scenario: fictional record handling, bounded AI assistance with source/unknown cases, mock integration and authority, evaluation and observability, and evidence-based value communication. This is a **designed comparison**, not a validated claim that workload, accessibility or assessment difficulty are equal. Domain-specific risks must remain intact; do not treat one field-name substitution as an adequate review.
 
-The Founder intends an onboarding-selected industry to provide the default, while the learner can freely select the closest available industry. The general-business pack is a proposed fallback, not an inferred learner identity. Onboarding, scenario switching, missing matches, B2C/B2B record separation, privacy and the actual selection mechanism remain for later design; nothing here authorises data collection or external-system changes.
+The learner can freely choose an available industry scenario. An industry suggestion is not mandatory. This exercise does not authorise data collection or external-system changes.
 
-For Founder review, check that the synthetic facts and guidance are coherent, the F1–F5 handoffs are usable by a beginner, and the domain boundary is appropriate. Validate workload, comparability, accessibility, technical currency, rights and any legal questions before use. Assessment-case fit and fairness need separate approval even if this practice pack is approved; assessors remain explicitly assigned Quintuple-approved humans. Do not use real customers, production integrations, accounts, payments, credentials or sensitive records in this exercise.
+Do not use real customers, production integrations, accounts, payments, credentials or sensitive records in this exercise.
 
-## CHANGELOG
-
-| Version | Date | Change |
-|---|---|---|
-| v0.1 | 2026-11-23 | Drafted this fictional industry pack and the common F1–F5 progression for Founder review; no live use or assessment approval. |
```

## Items for the Founder's attention (Arena 1 review; not approvals)

1. **F1 handoff still says "repository".** The F1 learner action now says external or local work, but the F1 working handoff still names a repository. Decide whether it should match.
2. **Section 6 names the Technology scenario.** The sentence "the same capability spine as the Technology scenario" stays. Decide whether a learner should see that reference.
3. **Front matter removed entirely.** The candidate has no front matter, so `title` is only the H1. Arena 2 must confirm the loader still gets the title. Under §94 only `title` may reach learners, and only via a bare wiki-link.
4. **Changelog and Founder-review paragraph removed.** Internal material, removed in full.
5. **Edits not traceable.** The original proposal cannot be found, so no edit can be shown as previously approved. Each edit needs a fresh decision.
6. **Extraction not run.** The reproducibility gap in §102 remains; the candidate cannot yet be reproduced from the source by the extractor.
