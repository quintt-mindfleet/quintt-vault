---
title: FDE-F2.2.3 — Grounded Generation and Citations — Tutor Script
lesson_id: FDE-F2.2.3
strand: F2
strand_title: "Applied AI and Agentic Systems"
sequence: 6
language: en
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F2, Unit 4, Lesson 3
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F2-Applied-AI-and-Agentic-Systems/F2.2.3_Grounded-Generation-and-Citations.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
target_tool: Edge-TTS
recommended_voice: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)
---


# Tutor Script — F D E-F2.2.3: Grounded Generation and Citations

> **What this script does:** Voice tutor teaching F D E Strand F2, Unit 4, Lesson 3 — Grounded Generation and Citations. Conversational one-on-one teaching style. Makes the material feel real through explanation, connection, and code.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle. Code examples are in English in all language versions.

---

## MAIN SCRIPT

### Opening — The Citation That Points Somewhere Else

A student asks the Tutor why an evaluation gate blocks a release. The answer comes back: "The evaluation gate blocks the release because the system's faithfulness score on the golden set fell below the threshold. This is consistent with Section 3.2 of the platform documentation, which describes the faithfulness requirement."

The citation is present. It names a real section. And that section does not say what the answer claims. Section 3.2 describes the evaluation methodology. It does not describe why the gate blocks a release. The citation is real, the claim is fabricated, and the answer is unfalsifiable unless someone goes to the cited section and reads it — which most callers will not do.

This is the central problem of this chapter: a citation is a promise that a claim can be checked. Most systems make the promise in the formatting and break it in the content — the answer cites a real section, and that section does not say what the answer claims.

[BRANCH: "What does 'grounded' mean? How is it different from just citing?"]
→ Alternative 1: Analogy

### Grounding: The Answer Must Come From the Retrieved Text

Grounding is the requirement that a generated answer derive from the retrieved context, not from the model's parametric memory. If the retrieved chunks contain the answer, the model should use them. If they do not, the model should abstain.

This is the abstention contract from F2.1.1, now applied to the generation layer. The specification said "answer only from the provided case record; if the record does not contain the information, say 'not recorded' and stop." Now we are asking: does the generation actually follow that instruction?

Grounding is not just about citations. It is about the content of the answer. An answer can cite real chunks and still fabricate claims that those chunks do not support. The model can say "according to Section 3.2" and then invent content that Section 3.2 does not contain.

### Citation Validity: The Promise Must Be Checkable

A citation is useful only if it can be verified. The citation must point to a real chunk, and that chunk must actually contain the claim being made.

Three failure modes:

**Citation points to a real chunk that does not contain the claim.** The answer says "according to Section 3.2" but Section 3.2 discusses something else entirely. The citation is real, the claim is fabricated.

**Citation points to a nonexistent chunk.** The answer cites "Section 9.4" but there is no Section 9.4 in the retrieved context. The model invented a citation to make the answer look grounded.

**Citation is absent.** The answer makes claims with no citation at all. The model is generating from parametric memory rather than from the retrieved context.

The first failure is the most dangerous, because the citation looks real and the claim sounds plausible. It is only detected by checking the cited chunk against the claim — which is exactly what an evaluation set should do.

### Abstention: When the Context Does Not Have the Answer

The correct behaviour when the retrieved context does not contain the answer is not to guess. It is to abstain — to say "the retrieved context does not contain information about X" and stop.

Abstention is a specified failure behaviour, not a bug. It is the behaviour that prevents the model from filling the gap with a plausible invention. The MindFleet Academy Platform treats abstention as a required, enumerated behaviour with named triggers: no relevant chunks retrieved, insufficient similarity, question out of corpus scope.

The student sees a well-formed abstention instead of a plausible invention. The difference is not cosmetic — it is the difference between a system that is trustworthy and a system that is merely fluent.

### Verification: How Do You Know It Worked?

You cannot verify grounding by reading the answer. You can verify it by checking the claim against the cited chunk.

The MindFleet Academy Platform's approach is architectural: answers must carry a citation of chapter title, chapter_id, and section heading, derived from retrieved chunk metadata. The citation is part of the answer's validity, not decoration added afterwards. A claim without a valid citation is treated as ungrounded.

This is why the evaluation gate from F1.2.3 works: it checks faithfulness — whether the generated answer is supported by the retrieved context — against a golden set of question-and-answer pairs. A candidate model that scores below 0.9 on faithfulness does not migrate, regardless of cost or speed advantage.

[BRANCH: "Can you show me a real example of ungrounded generation?"]
→ Alternative 2: Examples

### The One That Matters

> **A citation is a promise that a claim can be checked. Most systems make the promise in the formatting and break it in the content — the answer cites a real section, and that section does not say what the answer claims.**

Grounding is not a formatting concern. It is a correctness concern. An ungrounded answer is not merely imprecise — it is unsupported, which means no amount of prompt tuning fixes it if the retrieval did not supply the basis. The discipline of this chapter is the discipline of verifying the promise that the citation makes.

### Closing — What to Think About Before Lesson 7

Three questions:

1. What's the difference between a citation and grounding? Can you have one without the other?
2. Name the three citation failure modes. Which one is hardest to detect?
3. Why is abstention a specified behaviour rather than a bug? What does it prevent?

Before Lesson 7 — Retrieval Quality and Reranking — think about this: grounding ensures the answer comes from the retrieved text. But what if the retrieval itself is wrong — what if the wrong chunks were retrieved? That's the question the next lesson answers: how do you measure whether retrieval is actually working?

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** Student asks "What does 'grounded' mean? How is it different from just citing?"
> **Purpose:** Explain grounding using a trial evidence analogy.
> **Duration:** ~2 min

Think of it this way. Imagine you are a lawyer presenting a case in court. You make a claim: "The defendant was at the scene of the crime." You then say "This is supported by the testimony of Witness A."

Citing Witness A is not the same as grounding your claim. If Witness A actually testified about something else entirely — the weather that day, or the color of the car — your citation is real but your claim is ungrounded. You cited a real witness, but the witness does not support your claim.

Grounding means your claim actually comes from what the retrieved text says. The retrieved text is your evidence. If the evidence contains the answer, you use it. If it does not, you do not fabricate — you say "the evidence does not contain information about this" and stop.

A citation is a promise that the claim can be checked. Grounding is the requirement that the claim actually is supported by the cited evidence. Most systems make the promise in the formatting — they add a citation — and break it in the content — the cited text does not support the claim. The difference between a citation and grounding is the difference between saying "this is supported" and actually checking that it is.

---

## ALTERNATIVE 2: EXAMPLES

> **Trigger:** Student asks "Can you show me a real example of ungrounded generation?"
> **Purpose:** Concrete examples of ungrounded generation in production systems.
> **Duration:** ~2 min

Here are three ungrounded generation failures from production systems.

**Example 1: The real citation, fabricated claim.** A legal research platform deployed a retrieval-augmented generation system over court filings. A user asked "What was the ruling in Case X?" The system returned: "The ruling in Case X was that the contract was voidable under Section 13 of the Indian Contract Act, as cited in the judgment." The citation was real — Section 13 was cited in the judgment. But Section 13 was about consideration, not about voidability. The model fabricated the claim and attached a real citation to make it look grounded. The user, seeing a real citation, assumed the claim was accurate. The failure was only detected when a lawyer checked the cited section against the claim.

**Example 2: The invented citation.** A product support platform deployed a retrieval-augmented chatbot over its documentation. A user asked "How do I configure the A P I gateway?" The chatbot returned: "To configure the A P I gateway, navigate to Settings > A P I Gateway > Advanced Configuration, as described in Section 12.3 of the Admin Guide." There was no Section 12.3 in the retrieved context. The model invented a section number to make the answer look grounded. The user, seeing a specific section reference, assumed it was real and spent time looking for a section that did not exist.

**Example 3: The parametric leak.** A financial analysis platform deployed a retrieval-augmented generation system over financial reports. A user asked "What was Company Y's revenue growth in Q3 2025?" The retrieved chunks were from Company Y's Q3 2024 report, which did not contain 2025 data. The model, instead of abstaining, generated a plausible revenue growth figure from its parametric memory — a figure that sounded realistic but was not based on any retrieved data. The user received a confident, specific number that was fabricated. The failure was only detected when an analyst compared the generated figure against the actual Q3 2025 report, which the system had not retrieved.

The pattern in all three: **the citation looked real, the answer sounded plausible, and the claim was not supported by the retrieved text.** The fix is not better citations — it is verification. Every claim must be checked against its cited chunk, and claims that are not supported must be treated as failures. Abstention is not a bug — it is the correct behaviour when the context does not have the answer.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "What does 'grounded' mean? How is it different from just citing?" | After Opening — before "Grounding: The Answer Must Come From the Retrieved Text" | Alt 1: Analogy |
| 2 | "Can you show me a real example of ungrounded generation?" | After "Abstention: When the Context Does Not Have the Answer" — before "Verification" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
