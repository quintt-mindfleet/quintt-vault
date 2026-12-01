---
title: "Quintuple — Company-Wide Brand Identity Work Area"
version: "0.1"
status: draft
classification: Hybrid IP
agent_scope: internal-exclude
---

# Company-wide visual identity — work area

This area will hold Founder-reviewed visual identity work for Quintuple and its products, with Academy as the first application. It is located under Academy for the current vault redesign, not because the identity applies to Academy alone. Start with the [[quintuple-company-vision-mission-and-values-v0.1|company foundation]], [[quintuple-brand-hierarchy-and-product-relationships-v0.1|brand hierarchy]] and the [[quintuple-origin-and-logo-concept-v0.1|Founder’s five-loop concept]].

The Founder has described a premium, rich experience with inspiration from Apple's clarity and craft, adapted to Quintuple's own identity. The [[academy-frontend-design-craft-discussion-guidance-v0.1|frontend craft research]] is a discussion input, not a fixed design system. The existing [[Brand-Color-System-v2.0|company colour-system source]] is historical/current-source evidence to review: its metadata and text have different review-status wording, and it is **not automatically the new palette**. A final replacement or amendment requires an explicit controlled decision.

**Not selected:** final logo or loop rendering, colours, fonts, brand lockups, dark/light modes, design tokens, screen layouts, accessibility standard, technology or implementation. After the foundation is reviewed, prepare recommendations and later **two or three separate sample UI layouts** for Founder choice. Originality, legibility, licensing, accessibility and trademark review remain relevant; no production claim or public asset follows from a sample.

The existing website is a later application of the new identity, after Academy development and production go-live as the Founder directed. No website changes are made here.

## Brand personality and experience — active discussion

The Founder considers brand scope and hierarchy complete as the first discussion stage and wants to discuss the brand personality and experience next. This milestone does not independently approve unresolved technical architecture, visual design, trademarks or development. Existing [[quint-mindfleet-brand-hierarchy-controlled-decision-v1.0|D-554]] names QUINT as the technology layer intended to power MindFleet and distinguishes it from the personas; the Founder subsequently described QUINT as a central governance layer. The detailed technical relationship still needs controlled reconciliation, without presuming a deployed system.

The Founder wants an AI-native experience centred on identifiable AI personas, not a conventional chatbot attached to an ordinary interface. They are exploring 3D characters and realistic conversation, with early models that can be improved rather than delaying progress for visual perfection. How to visualise QUINT and how to visualise each persona are separate choices. D-556 already records the AI-native direction and the 3D concept as exploratory: [[academy-pre-product-experience-and-quint-oversight-decision-v1.0|pre-product experience direction]].

### Working recommendations — concept approval is recorded below

- **Personality:** capable, clear, thoughtful and accountable; warm without pretending to be human; calm and respectful without being passive. The identity should explain uncertainty and limitations and let the user direct, question and choose.
- **QUINT:** the Founder has approved the selected abstract design concept described below; the exact five-loop geometry, colours, animation and any final logo remain open. QUINT should not be confused with Nex or represented as an extra human approver. Any visual status must be backed by actual evidence; animation or a symbol does not prove a control has run.
- **Personas:** explore a family of identifiable characters with a common visual grammar but distinct roles. A refined, stylised human-like 3D identity is one promising direction to compare with realistic digital-human and non-human options. Human-like conversation means clarity, timing and responsiveness, not a claim that the persona is human. The Founder has not selected gender, likeness, appearance, voice, animation, avatar type or realism level.
- **Interaction:** conversation and structured content should work together. Make the persona's role visible, distinguish a suggestion from an action and its actual state, enable user control and show useful evidence where authorised. Do not imply a handoff or action occurred if it did not. Important states must not depend only on colour, sound or motion.
- **Inclusive fallbacks:** equivalent core tasks via text and accessible semantic controls, keyboard/screen-reader support, captions or transcripts for any voice, reduced-motion/static option, and graceful no-3D/low-bandwidth fallback. A static representation is not an inferior experience or a different permission model. Voice input/output, privacy, processing locations and consent remain separate decisions.
- **Iterate:** consider one representative persona with simple, replaceable assets and a small set of truthful presentation states before detailed visual refinement. Preserve a path for an artist to improve the character without changing its governed identity or permissions. A concept exercise is not approval to build Academy.

### Tool research — shortlist, not a selection

| Tool | Best candidate role | Qualification |
|---|---|---|
| PlayCanvas | Candidate real-time web 3D engine for code-controlled characters and environment. Its [engine documentation](https://developer.playcanvas.com/user-manual/engine/) describes WebGL 2 / WebGPU, animation, glTF and MIT-licensed core. | Visual quality depends on assets and lighting, not the engine alone; verify device performance and product/editor/hosting terms. |
| Needle Engine | Candidate when artists need a Blender/Unity-to-web pipeline; its [documentation](https://engine.needle.tools/docs/why.html) describes a three.js and glTF-based workflow. | [Commercial licensing](https://engine.needle.tools/docs/reference/faq.html) and hosting/export terms need review. |
| Spline | Candidate for quick visual 3D scene exploration and embedded interactive accents; [code export](https://docs.spline.design/exporting-your-scene/web/exporting-as-code) supports React and other formats. | [Self-hosted export](https://docs.spline.design/exporting-your-scene/web/exporting-as-self-hosted-project) is listed as Enterprise; check dependencies, licensing, security, ownership and portability before adoption. Not assumed to solve realistic character rigging or lip sync. |
| Three.js / React Three Fiber | Additional candidate for code-led web 3D and, if React is chosen, a React scene layer; see [React Three Fiber documentation](https://r3f.docs.pmnd.rs/getting-started/your-first-scene). | Requires more assembly; React itself is not yet selected for this work. |
| Remotion | Candidate for code-driven **video** explainers, not the primary live avatar engine; [official site](https://www.remotion.dev/) and [licensing](https://www.remotion.dev/pricing). | Verify commercial licence and rendering/data handling; a pre-rendered video is not the same as an interactive avatar. |
| Manim | Candidate for scripted mathematical and technical explainer animations; its [quickstart](https://docs.manim.community/en/stable/tutorials/quickstart.html) renders video. | Not the primary live interactive persona engine. |

None of these tools alone supplies a finished high-quality character, animation rig, voice, reliable lip sync, governance or accessible UI. Gaussian splatting is worth evaluating for scanned scenes if needed, but should not be assumed to be the right representation for an expressive, deforming speaking character. Evaluate actual asset quality, commercial rights, authoring and runtime costs, offline/self-hosting options, device performance, privacy and supplier dependencies before choosing. No library or provider has been approved.

### Founder clarification — text interaction and QUINT exploration

- The Founder confirmed QUINT as **an abstract, recognisable governing presence**. Explore the historical five Möbius-inspired loop concept, including whether a shared visual form might serve both the mark and the animated QUINT presence. A shared mark is an option, not a final logo or visual identity decision.
- The Founder wants an initial **3D persona-style element that adapts to different screen sizes**. The current release's interactive AI conversation is **text-based**; facial expressions, lip sync and conversational voice are not needed for this release. Conversational voice and greater avatar realism can be explored in phase two, without treating that phase or its implementation as approved.
- This conversational-voice direction does not by itself remove the separate first-release direction for **prepared English lesson audio** in [[academy-product-scope-and-first-release-boundary-v0.8|Academy scope]] §§2 and 5. Prepared lesson audio is not a live voice conversation. Any change to that separate scope needs explicit review.
- The Founder **approved the selected AI-generated [[quint-governance-presence-exploration.png|QUINT presence image]] as a design concept**. It is a **2D still**, not an editable 3D model or animated asset, and it is not proven to contain five mathematically valid Möbius strips. Approval is at concept level: it does not select a final logo or asset, establish trademark clearance, or authorise implementation. A shared form for the company mark and QUINT presence remains a possibility to be reviewed, not a separately approved logo decision. The visual itself must not be treated as proof that a governance control has been verified.
- **Colour direction from Founder:** the eventual QUINT element should use colour that reflects the brand voice, not simply one plain colour. The silver/charcoal appearance in the concept is illustrative only, not an approved palette. Explore specific colours and their application later in the dedicated colour-palette discussion; no hues, gradients or material treatments are selected yet.
- Illustrative responsive placement, non-visual/text access, a still or reduced-motion alternative, and real state-driven communication remain to be designed and tested. Never use the visual alone to communicate permissions or falsely imply a completed check.

### Persona visual samples — Founder review

At the Founder’s request, four AI-generated visual samples explore one consistent human-like 3D-rendered family. The Founder clarified that these are **references only** and that the eventual persona designs should be **Indian-based**; develop and review those designs during the later implementation stage. Do not treat the current samples as selected final appearances, or infer a particular region, skin tone, ethnicity, gender, attire, accent or stereotype from that direction. India includes diverse appearances; specific representations remain for Founder review.

These samples are **2D still images**, not rigged 3D models, animated characters or approved persona appearances. Likeness, perceived gender, clothing, colour and assignment to a role are illustrative, not decisions. They are intentionally realistic-looking, so an eventual interface must identify the personas as AI, not imply they are real people. The palette remains for separate review. Accessibility, image and likeness rights, technical feasibility and the non-visual experience remain open. The Founder’s reference to a later implementation stage does not itself authorise development.

- [[persona-nex-concept.png|Nexor / Nex — coordination concept]]
- [[persona-lumi-concept.png|Lumitor / Lumi — learning concept]]
- [[persona-orbi-concept.png|Orbitor / Orbi — support concept]]
- [[persona-pris-concept.png|Prismor / Pris — ethics advisory concept]]

The samples can be discussed as an overall family and individually; the Founder can approve, reject or request revisions. None grants persona authority or changes existing scope, privacy, access, assessment or release rules.

### Approved persona-charter baseline

The Founder correctly identified that the individual Academy persona charters already define purpose, users, behaviour and governance boundaries. These are the starting point, not blank-slate personality exercises:

- [[academy-nex-persona-charter-v1.0|Nex §1]] — coordinate governed handoffs and prepare actual denied requests for Founder review with minimum relevant context.
- [[academy-lumi-persona-charter-v1.0|Lumi §1]] — explain approved teaching, adapt explanations, identify as AI and communicate uncertainty.
- [[academy-orbi-persona-charter-v1.0|Orbi §1]] — explain approved information and known status, disclose AI and handoffs, and provide the appropriate human-support route.
- [[academy-pris-persona-charter-v1.0|Pris §1]] — advise on authorised governance questions, flag uncertainty and prepare concerns for an authorised human; independent controls enforce access.

These are approved initial Academy charters at their stated scope, not evidence of deployed personas or a fully specified company-wide copy and visual style guide. Do not infer that a persona is available to every user or that another persona's rights transfer to it.

### Founder’s broader persona-led experience vision

The Founder’s examples describe the **brand experience as a whole**, not a decision on the onboarding screen or any other individual screen. They envisage identifiable Indian-based personas as responsive 3D elements with basic animation, communicating through text. QUINT is presented as the recognisable governing presence; personas are distinct AI identities that can work together around the user’s needs rather than appearing as an ordinary chatbot.

A welcome that introduces QUINT and the personas and an onboarding agent that learns user needs and recommends an appropriate journey illustrate the desired sense of guided introduction. The Founder envisages Nex introducing this experience, without giving all users ongoing Nex access. Another illustration is Orbi visibly joining a learner’s interaction with Lumi to help with a support request, then leaving so Lumi can continue. These examples convey coordination, clarity and continuity; they do not select screens, detailed flows, copy, fields, recommendation rules, a new agent identity or implementation. Individual screens and journeys will be discussed during their respective design phases.

Build on the approved persona charters for roles, behaviours and audiences; the Founder suggested that each persona’s writing style could also belong in its charter. Any substantive charter change needs controlled review and explicit approval. Nex’s current Academy charter restricts its audience, so a general user-facing Nex welcome would need reconciliation before being treated as authorised; that decision can be considered in the relevant design phase. Similarly, persona coordination must preserve existing account, permission and privacy boundaries, share only authorised minimum context, and describe a support request as created only when creation is confirmed. These illustrations do not change the approved release scope or establish deployed capabilities.

### Remaining brand personality and experience discussions

1. **Personality and tone:** begin with the Founder-approved Academy persona charters, not a fresh generic choice. The charters define roles, audiences, permitted behaviour and important communication boundaries; compare their wording with the desired company-wide voice and discuss only gaps such as shared writing style, warmth and application in specific interactions. Do not represent this comparison as a new approval or alter the charters without a controlled decision.
2. **Human direction and initiative:** build on the existing charters' approved boundaries; discuss only unresolved interaction details such as how a suggestion or authorised action is presented to the user. Do not reopen or relax existing permissions or required approvals.
3. **Persona roles and coordination:** use the approved roles and handoff safeguards as the baseline; discuss their visible presentation, not automatic changes to privacy, access or denial-routing rules.
4. **QUINT’s experience:** when and how the approved abstract concept appears alongside the personas and how users inspect actual states or evidence; no visual by itself proves a control.
5. **Responsive and inclusive presentation:** 3D placement, animation states, optional or static/nonvisual alternatives, accessible text, keyboard and assistive-tech operation, performance and small-screen behaviour.
6. **Illustrative scenarios:** discuss representative interactions and their success, pending, failure, unclear and boundary states before screen-by-screen layouts. Voice and more realistic expression are later exploration; prepared lesson audio remains separately scoped.

Specific persona appearance, colour palette, typography, final logo, tool selection and the two or three sample layouts for one representative screen remain separate later reviews. These questions are a discussion plan, not new approved product features or permissions.

## Change log

| Revision | Change | Decision / status |
|---|---|---|
| 0.1 | Created company-wide identity work area and recorded Founder design inputs. | Discussion draft; no visual design or technology selected. |
| Discussion update | Recorded stage-one milestone, Founder’s 3D/persona exploration, candidate interaction principles and tool research in this same document. | Founder requested discussion; all personality, visual and technology recommendations remain open. |
| Concept exploration | Recorded abstract QUINT direction, text-only AI conversation for this release, a responsive persona element and the selected still for discussion. | At this stage the selection was a visual preference, not approval of a logo, palette, finished model, conversational voice, change to prepared lesson audio or development. |
| Concept approval | Founder approved the selected QUINT image as a design concept and requested brand-voice-led colour rather than a single plain colour, to be explored in the colour-palette discussion. | Concept approved; final logo, specific colours, 3D model, motion, implementation and release remain open. |
| Persona visual exploration | Generated one still-image sample each for Nex, Lumi, Orbi and Pris at the Founder’s request, linked in this document. | Draft concepts for review; no persona appearance, palette, 3D model, animation or product implementation approved. |
| Indian-based persona direction | Founder clarified the four images are references only; eventual persona designs should be Indian-based and can be developed during implementation. | Direction recorded; specific representation, design and implementation remain for review. Reinstated the prior QUINT concept-approval and colour-direction detail in the discussion section to match the existing approval record. |
| Persona charter baseline | Linked the four Founder-approved Academy persona charters and adjusted the discussion plan to build on their approved roles and behavioural boundaries. | Documentation clarification only; does not approve new personality traits, visual treatment, permissions or implementation. |
| Broader persona-led experience | Captured the Founder’s examples as brand-level illustrations and clarified that onboarding and other individual screens will be discussed in their own design phases. | Discussion input; no screen, charter amendment, access change, new agent or implementation approved. |
