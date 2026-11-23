---
title: WS-T2-S08 — Indian AI Governance Policy Framework — Tutor Script
lesson_id: WS-T2-S08
tier: 2
sequence: 8
language: en
version: v1.0
status: approved
tutor_style: conversational
source_content: Supabase lessons table (module_id: 63279157-37c2-4475-8f90-56b3b439d7aa, sequence: 8)
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/01_AI-Governance-Programme/06_Delivery-Toolkit/Tier2/ws-t2-s08-lesson.md
estimated_audio_duration: 13 min (main) + 2 min (alt 1) + 2 min (alt 2) + 2 min (alt 3)
created: 2026-11-08
target_tool: Edge-TTS
recommended_voice: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)
---


# Tutor Script — WS-T2-S08: Indian A I Governance Policy Framework

> **What this script does:** Voice tutor teaching Tier 2 Session 8 — India's A I governance landscape: MeitY advisories, R B I guidelines, D P D P Act, and how Indian organisations align with global frameworks.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points.

---

## MAIN SCRIPT

### Opening — India's A I Governance Landscape

India is developing its own approach to A I governance — one that's distinct from both the EU's comprehensive regulatory model and the US's framework-based approach. India's approach is sectoral: different regulators govern different aspects of A I, depending on the sector.

The Indian A I governance landscape is a patchwork — not a single law, but a set of directives, advisories, and sectoral regulations that together create a governance environment. Understanding this patchwork is essential for any Indian organisation deploying A I systems, and for any global organisation operating in India.

### The MeitY Advisories — The Starting Point

The Ministry of Electronics and Information Technology (MeitY) issued an advisory in March 2024 requiring A I platforms to obtain government permission before deploying "under-testing or unreliable" A I systems in India. The advisory targeted generative A I platforms specifically.

The advisory's key requirements:
- A I platforms must seek government permission before deploying under-tested systems
- Platforms must not allow biased or discriminatory content
- Platforms must ensure transparency about A I-generated content
- Platforms must respect linguistic diversity

This advisory marked India's first formal engagement with A I governance at the national level. It was criticised by industry for being vague — "under-tested or unreliable" was not defined — but it signalled that India was taking A I governance seriously.

### R B I Guidelines — The Financial Sector

The Reserve Bank of India has issued guidelines relevant to A I deployment in the financial sector:

**R B I Master Direction on IT** — The R B I's Master Direction on Information Technology applies to all banks and financial institutions. It requires IT governance frameworks, cybersecurity measures, and business continuity planning. For A I systems, this means: A I systems deployed by banks must be integrated into the bank's IT governance framework, must meet cybersecurity standards, and must have business continuity plans.

**R B I Digital Lending Guidelines** — The R B I's Digital Lending Guidelines apply to digital lenders, including fintech companies. They require transparency in lending algorithms, prohibition of unfair practices, and human oversight of algorithmic decisions. For A I credit scoring systems, this means: the A I system's decisions must be transparent, must not be discriminatory, and must be subject to human review.

### D P D P Act 2023 — The Data Protection Foundation

The Digital Personal Data Protection Act 2023 (D P D P Act) is India's data protection law. It establishes obligations for "Data Fiduciaries" — entities that determine the purpose and means of processing personal data.

For A I systems, the D P D P Act creates specific obligations:
- **Consent:** Personal data can only be processed with consent (or under specific exemptions)
- **Purpose limitation:** Data can only be used for the purpose it was collected for
- **Data minimisation:** Only data necessary for the purpose can be collected
- **Data accuracy:** Data must be accurate and complete
- **Security safeguards:** Data must be protected using appropriate security measures
- **Breach notification:** Data breaches must be notified to the Data Protection Board

The D P D P Act doesn't directly regulate A I — it regulates data processing. But A I systems are data-intensive, so the D P D P Act effectively governs A I systems through their data pipelines. An A I credit scoring system that processes personal data without consent, or that uses data for purposes beyond what was collected for, violates the D P D P Act.

### India's Approach — Sectoral, Not Comprehensive

India's A I governance is sectoral rather than comprehensive. There is no single "A I Act" — instead, multiple regulators govern different aspects:

- **MeitY** — A I platforms, software, and general IT
- **R B I** — Financial sector A I systems
- **S E B I** — Securities market A I systems
- **I R D A I** — Insurance sector A I systems
- **D P D P Act** — Data processing across all sectors

This sectoral approach has advantages: each regulator understands its sector's specific risks and can tailor regulations appropriately. It also has disadvantages: organisations must comply with multiple regulatory frameworks, and gaps can emerge between sectors.

[BRANCH: "How does India's approach compare to the E U A I Act? Which is better?"]
→ Alternative 1: Analogy

### Enterprise Case Study — NBFC A I Alignment

A 480 crore rupees Indian NBFC deployed an A I credit scoring system. The NBFC had to comply with multiple Indian regulations simultaneously:

**R B I Digital Lending Guidelines:** The A I system's decisions had to be transparent — the NBFC had to explain to borrowers how the A I made its decision. The A I system had to be subject to human review — loan officers could override A I recommendations.

**D P D P Act:** The NBFC processed personal data (income, credit history, employment details) for A I credit scoring. The NBFC had to obtain consent from borrowers, use data only for the purpose it was collected for, and implement security safeguards.

**R B I Master Direction on IT:** The A I system had to be integrated into the NBFC's IT governance framework. Cybersecurity measures had to be implemented. Business continuity plans had to cover A I system failures.

The NBFC also implemented E U A I Act alignment (from Session 7) because its A I vendor was European and its investors included European firms. The NBFC's governance system had to satisfy both Indian regulations and EU expectations simultaneously.

The lesson: Indian organisations deploying A I must navigate a complex regulatory landscape — domestic regulations, sectoral guidelines, and global expectations. The Tier 2 graduate's discipline: map every applicable regulation to the Quintuple framework, identify gaps, and implement governance mechanisms that satisfy all requirements simultaneously.

[BRANCH: "What about organisations that aren't in finance? What regulations apply to them?"]
→ Alternative 2: ELI5

### India's A I Governance — Global Comparison

India's A I governance approach sits between the EU's comprehensive regulation and the US's framework-based approach:

| Aspect | E U A I Act | India | US |
|---|---|---|---|
| Approach | Comprehensive law | Sectoral regulations | Framework + sectoral |
| Risk classification | Four tiers | Sector-specific | Voluntary frameworks |
| Extraterritorial reach | Yes | Limited | No |
| Human oversight | Mandatory for high-risk | Sector-specific | N I S T recommendation |
| Data protection | GDPR | D P D P Act 2023 | State-level (CCPA, etc.) |
|  enforcement | Fines up to €35M / 7% | Sector-specific penalties | Varies by sector |

India's approach is pragmatic — it avoids the compliance burden of a comprehensive law while still addressing A I risks through sectoral regulation. The D P D P Act provides the data protection foundation, and sectoral regulators (R B I, S E B I, I R D A I) provide sector-specific A I governance.

[BRANCH: "Is India developing its own A I Act? What's coming next?"]
→ Alternative 3: Examples

### Capstone Contribution — V1 India A I Governance Alignment

This session contributes to your V1 A I Risk Register initial draft capstone artefact. The V1 artefact requires your India A I governance alignment assessment for your chosen deployment context.

Today's Hour 3 work: create your India A I governance alignment map. Identify which Indian regulations apply to your deployment context. For each applicable regulation, specify how your deployment complies. Then identify the three highest-priority gaps in your India A I governance alignment.

### Closing — What to Think About Before Session 9

Session 9 teaches Autonomous Enterprise — how A I governance enables fully autonomous business operations.

Three questions for your comprehension:

1. Why is India's A I governance sectoral rather than comprehensive?
2. How does the D P D P Act govern A I systems through their data pipelines?
3. What are the advantages and disadvantages of India's sectoral approach compared to the EU's comprehensive approach?

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "How does India's approach compare to the E U A I Act? Which is better?"
> **Purpose:** Compare sectoral vs. comprehensive regulation.
> **Duration:** ~2 min

Think of it like building codes. The E U A I Act is like a single national building code — one comprehensive document that covers every aspect of construction, from foundations to roof to electrical wiring. Every builder in the country follows the same code.

India's approach is like city-specific building codes — each city has its own code, tailored to local conditions. The code for flood-prone areas is different from the code for earthquake zones. Each code is appropriate for its context, but if you're building in multiple cities, you have to comply with multiple codes.

Which is better? It depends on your perspective.

If you're a builder in one city, the city-specific code is better — it's tailored to your local conditions and doesn't force you to comply with irrelevant national standards.

If you're a builder operating in multiple cities, the national code is better — it's consistent, predictable, and you only have to comply with one set of rules.

If you're a regulator, the city-specific code is harder to enforce — you have to monitor multiple codes and deal with inconsistencies. The national code is easier to enforce — one standard, one enforcement body.

For A I governance, the same trade-off applies. India's sectoral approach is better for sector-specific risks — the R B I understands financial A I risks better than a general A I regulator would. The EU's comprehensive approach is better for consistency and predictability — one law, one enforcement body, one standard.

The Tier 2 graduate's discipline: don't ask "which is better?" Ask "which applies to my deployment context?" If you're deploying A I in Indian financial services, you need to comply with Indian sectoral regulations. If you're deploying A I in the EU, you need to comply with the E U A I Act. If you're deploying globally, you need to comply with both — and the Quintuple framework is the operational tool that makes multi-jurisdictional compliance possible.

---

## ALTERNATIVE 2: ELI5

> **Trigger:** "What about organisations that aren't in finance? What regulations apply to them?"
> **Purpose:** Explain A I governance for non-financial sectors in India.
> **Duration:** ~2 min

Okay, so the finance examples are prominent because R B I has been active in A I governance, but the same principles apply to other sectors. Here's what applies to non-financial organisations in India:

**For any organisation processing personal data:** The D P D P Act 2023 applies. If you're using A I to process personal data — customer names, email addresses, browsing behaviour, purchase history — you're a Data Fiduciary under the D P D P Act. You need consent, purpose limitation, data minimisation, security safeguards, and breach notification.

**For any organisation using A I platforms:** MeitY's advisory applies. If you're deploying a generative A I platform — like a chatbot or content generator — you need to ensure it doesn't produce biased or discriminatory content, and you need to be transparent about A I-generated content.

**For organisations in specific sectors:**
- **Healthcare:** The Medical Council of India and the Digital Information Security in Healthcare Act (DISHA) govern A I in healthcare.
- **Insurance:** I R D A I's Information and Cyber Security Guidelines govern A I in insurance.
- **Securities:** S E B I's regulations govern A I in securities markets.
- **Telecom:** The Telecommunications Act and TRAI regulations govern A I in telecom.
- **Education:** The UGC and Ministry of Education have guidelines for A I in education.

The pattern: every sector has its own regulator, and every regulator is beginning to address A I. The Tier 2 graduate's discipline: identify which regulators apply to your deployment context, and comply with each one's requirements.

The Quintuple framework is the unifying tool — it provides the operational architecture that satisfies regulatory requirements across all sectors. Whether you're in finance, healthcare, insurance, or education, the Governance Cycle, Periodic Table, and Protocol Stack give you the mechanisms to comply with sectoral regulations.

---

## ALTERNATIVE 3: EXAMPLES

> **Trigger:** "Is India developing its own A I Act? What's coming next?"
> **Purpose:** Explain India's A I governance trajectory.
> **Duration:** ~2 min

India is moving towards a more formal A I governance framework, but not in the E U A I Act style. Here's what's coming:

**1. IndiaAI Mission:** The Government of India launched the IndiaAI Mission with a budget of ₹10,397 crore. The mission aims to build A I infrastructure, promote A I research, and develop A I applications for sectors like healthcare, agriculture, and education. The mission includes a focus on responsible A I — ensuring that A I systems are fair, transparent, and accountable.

**2. A I Safety Institute:** India is establishing an A I Safety Institute, similar to the UK's A I Safety Institute and the US's A I Safety Institute. The institute will develop A I safety standards, conduct A I system evaluations, and provide guidance on responsible A I deployment.

**3. Sectoral A I Guidelines:** Individual regulators are developing A I-specific guidelines:
- R B I is expected to issue detailed A I governance guidelines for banks and financial institutions.
- I R D A I has already issued Information and Cyber Security Guidelines that address A I systems.
- S E B I is developing A I governance guidelines for securities market participants.
- MeitY is expected to issue a more detailed A I governance framework that builds on its March 2024 advisory.

**4. D P D P Act Implementation:** The D P D P Act's rules are being finalised. When the rules are issued, they will create specific obligations for Data Fiduciaries, including A I systems that process personal data.

**5. No Single A I Act:** India is unlikely to enact a single comprehensive A I Act like the E U A I Act. Instead, India will continue its sectoral approach — each regulator develops A I governance guidelines appropriate to its sector, and the D P D P Act provides the data protection foundation.

The practical implication for the Tier 2 graduate: monitor regulatory developments in your sector. India's A I governance landscape is evolving rapidly. The frameworks you learn today will need to be updated as new regulations are issued. The Quintuple framework's modular design — Periodic Table, Governance Cycle, Protocol Stack — allows you to update governance mechanisms without rebuilding the entire system.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "How does India's approach compare to the E U A I Act? Which is better?" | After "India's Approach — Sectoral, Not Comprehensive" — before "Enterprise Case Study" | Alt 1: Analogy |
| 2 | "What about organisations that aren't in finance? What regulations apply to them?" | After "Enterprise Case Study" — before "India's A I Governance — Global Comparison" | Alt 2: ELI5 |
| 3 | "Is India developing its own A I Act? What's coming next?" | After "India's A I Governance — Global Comparison" — before "Capstone Contribution" | Alt 3: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-08 | Initial draft | Arena Agent |
