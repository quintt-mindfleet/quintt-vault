---
title: "Academy Quality Requirements — Accessible and inclusive interaction"
version: "0.1"
status: draft
---

# Accessible and inclusive interaction

**Cross-cutting build-design requirements draft.** Sources: [[academy-experience-requirements-batch-v0.1]]; [[academy-technical-options-frontend-v0.1]]; [[academy-persona-interaction-batch-approval-v1.0|D-579]] approves persona briefs at discussion scope. Existing controlled requirements prevail.

| Concern | Candidate requirement or boundary | Future verification evidence |
|---|---|---|
| Navigation and actions | All essential authorised journeys must be operable without requiring a pointer; focus must remain visible and predictable. | Later verify complete keyboard-only tasks, focus order, modal recovery and error navigation against approved frontend journeys. |
| Assistive meaning | Present names, instructions, status and errors so supported assistive technology can identify their purpose. | Later check labels, reading order, dynamic updates and error association with representative screen readers and browser versions. |
| Motion and alternatives | Respect reduced-motion preferences and provide a usable structured route alongside persona interaction. | Later check reduced-motion behaviour and equivalent access to the approved learning path; written/prepared audio requirements remain. |
| Accessible communication | Important business facts and safe next steps must not depend solely on colour, sound or a transient animation. | Later review verified, pending, denied, expired and unknown states with users and assistive technology; do not announce an unverified success. |

## Selected standard

**The applicable standard is WCAG 2.2 Level AA.** It is recorded here as the minimum design and verification target for the Academy learner experience, replacing the earlier "standard not yet selected" position in this draft. The basis is the Founder-approved Phase 3 done-when in [[academy-tech-pmo-restart-phase-plan-v1.0|the restart phase plan v1.0]] ("WCAG 2.2 AA checks recorded"), which named the standard but left it unrecorded in the quality-requirements set; this section closes that gap. Recorded by Arena 1 on 2026-12-12 as a technical record of an already-approved target, not as a new business decision.

**What this does and does not mean.** It fixes the *target*: every learner-facing screen is verified against WCAG 2.2 AA, and a check that fails is an open defect, not a preference. It does **not** claim conformance for any screen, repository or release. No conformance has been measured, no audit has been performed, and no assistive-technology testing has been run. The specific success criteria, the support matrix (browsers, assistive technologies, device sizes), the measurement method and the acceptance gates remain open and are recorded below. The contrast figures used in build decisions are pair calculations on stated solid colours; they are not page-level or product-level evidence of conformance.

**Open decisions:** The support matrix, the per-criterion acceptance criteria and the named measurement owner remain open and are to be agreed with the Founder and qualified input. No accessibility conformance claim or specific UI design is approved.

**Status:** All verification is future candidate work, not a passed test, selected tool, quantitative target or release finding. Formalise applicable measurement, owner, evidence location and gate in the [[academy-tech-pmo-authoring-and-delivery-register-v0.1|Tech PMO]] before seeking Founder approval of the completed plan. No implementation or deployment is authorised.
