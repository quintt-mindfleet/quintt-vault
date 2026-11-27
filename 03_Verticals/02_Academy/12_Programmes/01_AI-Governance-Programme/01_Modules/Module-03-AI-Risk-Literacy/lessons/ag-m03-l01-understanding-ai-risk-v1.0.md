---
title: "AG M3 L1 — Understanding AI Risk"
type: vertical-kb
status: locked
version: v1.0
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[ag-m03-module-overview-v1.0]]"
  - "[[ag-m03-l02-identifying-and-prioritising-ai-risks-v1.0]]"
  - "[[ag-graduate-capability-map-v1.0]]"
  - "[[academy-lesson-and-tutor-delivery-decision-v1.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/12_Programmes/01_AI-Governance-Programme/01_Modules/Module-03-AI-Risk-Literacy/lessons/ag-m03-l01-understanding-ai-risk-v1.0.md"
tags: [academy, ai-governance, lesson, risk-literacy, locked]
---

# AG M3 L1 — Understanding AI Risk

**Working identity:** `ag-m03-l01` · **Order:** 1 of 3 · **Master language:** English · **Primary capability:** GC3 · **Duration:** to be tested.

> **Review and delivery note:** The numbered steps are the proposed written learner lesson. Metadata and this note are internal authoring information. The Founder has approved this written lesson. Approval does not authorise learner release or a voice-generation script. Internal guidance is in [[ag-m03-l01-internal-guidance-v1.0]] and must not automatically appear in learner content or an audio package. Step identities are working labels, not a validated frontend or database schema.

---

## Step 01 — The useful suggestion with an unknown cost | Opening hook

The fictional Harbour Dairy Distribution is considering an AI assistant that suggests delivery order. A dispatcher notices that following the suggested order seems to make route planning faster. A driver then asks whether smaller shops might repeatedly receive late deliveries if the suggestion relies too heavily on order size.

The manager has not yet checked whether this pattern exists. One colleague says, “There is no evidence of a problem, so there is no risk.” Another says, “The AI is definitely unfair, so it must be stopped.”

Which claim is justified by what we know?

**Pause and think:** Write one question that would help determine whether the concern is real and one possible consequence if it occurred. Neither the delivery business nor its results in this lesson describe a real customer or Quintuple deployment.

## Step 02 — What you will learn | Learning purpose

In earlier modules you mapped an AI-enabled use case and its decisions. Now we will examine **what could go wrong, why and for whom**.

By the end of this lesson, you should be able to describe a risk in context; distinguish an uncertain event from a cause, consequence or existing issue; identify affected parties and unknowns; and explain why the same AI capability can have different consequences in different situations.

Risk literacy is not the ability to recite a list. It is the ability to use evidence and judgment to identify concerns worth investigating.

## Step 03 — What do we mean by risk? | Content block 1

For this programme, an **AI risk** is a possibility that the way an AI-enabled system is designed, used or operated may contribute to an unwanted outcome. The unwanted outcome may affect people, an organisation, the environment in which it operates or more than one of these.

A risk is not the same thing as a model feature. “The application produces a delivery suggestion” describes a capability. “The suggestion may repeatedly place small shops last, causing delayed deliveries and lost sales” describes a possible harmful outcome in a particular use.

A risk is also not automatically a proven incident. If we have not checked delivery patterns, we should not say repeated delay **has happened**. We can say it **might happen**, describe why it is plausible, and decide what evidence to seek.

AI can also support valuable outcomes. Identifying risks does not mean rejecting AI. It means understanding what might prevent the intended benefit from being achieved appropriately and what harm might arise alongside it.

### A simple analogy

A weather forecast can help plan a journey. The possibility of rain does not mean it is already raining, and a clear forecast does not make a journey risk-free. We consider what might happen, the information we have and the consequences for the journey. The analogy is limited: organisational AI risks also involve decisions, data, people and responsibilities, not simply natural events outside anyone's control.

## Step 04 — Cause, event and consequence | Content block 2

A useful risk description separates three ideas:

- **Cause or condition:** a circumstance that could contribute to the problem.
- **Event:** what could happen.
- **Consequence:** what unwanted effect could follow, and who may experience it.

For Harbour Dairy:

> **Possible cause:** delivery information does not adequately reflect small-shop requirements, or the process gives inappropriate weight to order size.
>
> **Possible event:** the suggested order repeatedly places small shops late.
>
> **Possible consequence:** some shops receive delayed deliveries, with possible lost sales or reduced trust.

The word **possible** is important. We have not established that the tool uses order size, that a pattern exists or that any shop lost sales. These are hypotheses to investigate, not facts.

A more complete risk statement might be:

> “If the delivery-ordering process uses incomplete or inappropriate information, it may repeatedly place some shops late, potentially causing delays and lost sales. We need evidence to determine whether this is occurring.”

A risk may have several causes or consequences, and one event may affect different groups differently. Separate descriptions can make the analysis clearer, but do not assume every risk fits only one category or one causal explanation.

## Step 05 — Risk, issue and uncertainty | Content block 3

An **issue** is a problem that has occurred or is occurring, based on the information available. A driver reporting that a shop was missed is an issue to investigate. The possibility that more shops might be missed under similar conditions is a risk.

**Uncertainty** is a limit in what we know. We might not know which data the assistant uses, whether a dispatcher can override a suggestion, or whether delays affect particular shops. Lack of information should not be converted into a confident claim that the risk is either high or low.

Think of the difference this way:

| Statement | How to treat it |
|---|---|
| “One driver reported a missed shop.” | A reported issue; verify and investigate it. |
| “Other shops may be missed if addresses remain outdated.” | A possible risk, conditional on relevant circumstances. |
| “The system definitely discriminates against small shops.” | An unsupported conclusion unless appropriate evidence establishes it. |
| “We do not know whether order size influences the suggestion.” | An uncertainty and an investigation question. |

These distinctions help teams discuss risk honestly. A risk statement is not an accusation against a person or a verdict about a model.

## Step 06 — Context changes consequences | Worked example

Consider two fictional uses of a similar text-generation capability:

1. A staff member uses it to brainstorm a name for an internal workshop and checks the suggestions.
2. A support team relies on it to prepare information for a person facing a time-sensitive issue, and the process does not include a reliable review.

In both cases, the output could be inaccurate. But the **decision, affected person, opportunity to correct an error and possible consequence** are different. It would be misleading to assign the same priority simply because the same type of model is involved.

This does not mean the second use is always unacceptable or the first has no risk. It means we must examine the specific use, not a technology label alone. The next lesson develops a structured way to compare risks without pretending we know probabilities we have not measured.

## Step 07 — Practice: describe a risk, not just a concern | Practice activity

A fictional college considers an application that suggests the order in which staff review student support requests. Staff make the review decision. We do not know which information is used or how urgent requests are identified.

Complete the following in your own words:

1. Describe one possible cause or condition.
2. Describe one event that could follow.
3. Identify a possible consequence and who may be affected.
4. List two unknowns you would investigate.
5. Explain why your statement is a risk hypothesis rather than a claim that harm occurred.

Avoid assuming the system makes admissions or grading decisions; those uses are not in the scenario. This activity is practice, not formal assessment. You can ask the text tutor to challenge your reasoning when available or review it against Steps 04–05. Do not use real student or workplace information.

## Step 08 — Apply to your use-case map | Application activity

Return to the fictional use-case map you built in Module 1. Choose one decision or handoff and write a first risk note:

| Field | Your working note |
|---|---|
| Use case and decision | |
| Possible cause or condition | |
| Possible event | |
| Potential consequence and affected party | |
| Known facts / assumptions | |
| Questions or evidence needed | |

If information is missing, say so. For now you do not need a numerical score, a definitive owner or a complete control. This practice note may support later lessons but is not automatically a formal Applied Project.

## Step 09 — Understanding check | Check and reflection

Answer in your own words:

1. How does a possible risk differ from a reported incident?
2. Why is “AI might be wrong” less useful than a cause–event–consequence description?
3. How might the same model output have different consequences in different workflows?
4. What should you do when you do not have enough evidence to judge a concern confidently?

Revisit the worked example or use appropriate text-tutor support if available. No formal pass mark or progression gate is established here.

## Step 10 — What to carry forward | Closure

An AI risk is understood in context: a potential event, its causes, its consequences and the people or operations affected. Facts, hypotheses and unknowns must remain distinct.

In the next lesson, you will use structured lenses to identify additional risks and compare which ones deserve attention—while being honest about the limits of the information available.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Initial complete written lesson draft on AI risk, context, uncertainty and causal reasoning. |
| v1.0 | 2026-11-23 | Founder approved revised Module 3; locked this document. Learner release and outstanding framework review remain separate. |
