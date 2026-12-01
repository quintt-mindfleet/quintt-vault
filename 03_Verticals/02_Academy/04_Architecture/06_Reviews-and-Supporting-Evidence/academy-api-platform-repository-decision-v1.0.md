---
title: "Academy — API repository placement"
version: "1.0"
status: locked
---

# D-606 — API repository placement

Founder-selected decision from the four [[academy-founder-priority-decision-questions-v0.1|priority questions]], following [[academy-decision-cases-preparation-approval-v1.0|D-602]]. This amendment controls the stated scope; preserve earlier locked records as history.

The Founder selected keeping the API **inside the Platform repository initially**, in its approved logical `apps/api` location. Platform and Infra remain the two independent Git repositories, with the vault separate. Auth and Persona remain reusable logically isolated Platform modules, not separate repositories by default. A future extraction or different repository arrangement requires a deliberate approved decision; the folder structure does not itself determine service deployment or grant access to data.

This resolves the separate-API-repository question for the initial architecture. It does not create repositories, decide runtime/framework or authorise development. Preserve existing legacy MVP repositories. See [[academy-decision-case-repositories-v0.1|decision preparation]].

This decision does not approve completed detailed design, a provider or physical implementation; execute tests; authorise development or release; or waive legal duties and independent human assessment. Complete the separate Founder-led frontend discussion and obtain Founder approval of the completed Tech PMO before development in a separate chat.
