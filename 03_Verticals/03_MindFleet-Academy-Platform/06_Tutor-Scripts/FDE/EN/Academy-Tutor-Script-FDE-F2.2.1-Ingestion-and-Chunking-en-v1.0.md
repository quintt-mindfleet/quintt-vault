---
title: FDE-F2.2.1 — Ingestion and Chunking — Tutor Script
lesson_id: FDE-F2.2.1
strand: F2
strand_title: "Applied AI and Agentic Systems"
sequence: 4
language: en
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F2, Unit 4, Lesson 1
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F2-Applied-AI-and-Agentic-Systems/F2.2.1_Ingestion-and-Chunking.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
target_tool: Edge-TTS
recommended_voice: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)
---


# Tutor Script — F D E-F2.2.1: Ingestion and Chunking

> **What this script does:** Voice tutor teaching F D E Strand F2, Unit 4, Lesson 1 — Ingestion and Chunking. Conversational one-on-one teaching style. Makes the material feel real through explanation, connection, and code.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle. Code examples are in English in all language versions.

---

## MAIN SCRIPT

### Opening — The Answer Was in the Corpus

A student asks the Tutor: "What does the platform do when the model provider is unreachable?"

The correct answer is in the curriculum. It appears in a table row, under a heading about failure behaviour, in a section that also discusses retry policy: "Model provider unreachable — Return unavailable with a retryable marker; never fabricate."

The retrieval system chunks documents by fixed size — 512 tokens, cut every 512 tokens from the top. The heading sits at the end of one chunk; the table sits at the start of the next. The student's question matches the heading text in chunk A, which contains the heading and the preceding prose about retry policy. Chunk A is retrieved. It does not contain the row.

The answer is not missing. It is dislocated — split across a boundary that has no meaning to the document and every meaning to the retrieval system. The system responds accurately and unhelpfully: it describes retry policy and never says what happens when the provider is down. Nothing errored. No metric moved. The chunker made a cut in the wrong place, six weeks before anyone asked the question.

[BRANCH: "What is 'chunking'? Why does it matter so much?"]
→ Alternative 1: Analogy

### Ingestion Is a Decision, Not a Step

"It's just loading documents into a vector database" is a sentence that has shipped a great deal of bad retrieval. Ingestion makes four decisions, each with consequences that surface later as quality problems nobody can trace back.

**Admission** — what may enter the corpus. Made by default: whatever is in the folder. Consequence: confused answers, scope creep, leakage of material that should not be readable.

**Granularity** — how text is cut into chunks. Made by default: a fixed character or token count. Consequence: citation lineage breaks, answers lose their evidence.

**Metadata** — what travels with each piece. Made by default: usually nothing. Consequence: no citation, no filtering, no audit, no way to delete one tenant's data.

**Refresh** — how it stays current. Made by default: re-run everything, occasionally. Consequence: stale answers, or a re-index that costs more than the value it adds.

The first is the most consequential and the least technical.

### Admission Is a Governance Boundary

A retrieval system will answer from whatever it can see. So the question "what may be ingested" is equivalent to "what may this system say," and it must be answered by policy before it is answered by a script.

Three admission rules. Admit by declared scope, not by directory — a document's frontmatter should state who may read it, and ingestion should filter on that declared value. Fail closed — if scope is absent or unrecognised, the document is excluded. And admission is a build-time gate, not a per-query filter — if excluded material enters the index, a later bug in the query filter exposes it.

The MindFleet Academy Platform treats this architecturally: the corpus is bounded at index-build time so that the retrieval layer physically cannot reach material outside the declared scope. A per-query filter is a promise; an index boundary is a fact.

### Excluding the Scaffolding

A working document is mostly not content. Frontmatter, section rules, changelogs, maintenance notes, status blockquotes, tables of contents — all of it is designed for human navigation and none of it answers a question.

Worse, scaffolding is written in the vocabulary of the subject and so retrieves well for the wrong reasons. A changelog row containing "chunking: locked at 512 tokens" will match a question about chunk sizes and will be surfaced as though it were the explanation. It is a record that a decision was made, not the decision's reasoning, and quoting it as an answer is exactly the kind of plausible-but-thin output the previous chapter taught you to detect.

### The Chunk Is the Unit of Everything

Once ingestion is done, the chunk is simultaneously the retrieval unit, the citation unit, the cost unit, and the evaluation unit.

As the retrieval unit: too large means it matches broadly and answers vaguely. Too small means it matches terms and loses meaning. As the citation unit: a chunk that spans two sections cannot cite either of them honestly. As the cost unit: every retrieved chunk is paid for on every call that retrieves it. As the evaluation unit: retrieval metrics are computed over chunks, so a bad boundary is invisible in them.

That last point is why chunking defects are so durable. The evaluation measures whether the right chunk was retrieved. It cannot tell you that the right chunk did not exist because the document was cut one line earlier.

[BRANCH: "Can you show me a real example of bad chunking?"]
→ Alternative 2: Examples

### Three Strategies, and What Each Optimises

Fixed-size chunking is simple and predictable — cut every 512 tokens. It optimises simplicity but ignores document structure, which is why the heading and table ended up in different chunks.

Structure-aware chunking respects headings, paragraphs, and tables — it cuts at natural boundaries. It optimises semantic coherence but requires parsing document structure, which not all formats support.

Semantic chunking uses the embedding model itself to detect topic boundaries — it groups text that is close in meaning. It optimises retrieval quality but is expensive to compute and hard to reproduce consistently.

The right choice depends on your document format, your retrieval quality requirements, and your compute budget. The wrong choice is any choice made without thinking about what each chunk needs to contain to answer a question.

### The One That Matters

> **The answer was in the corpus. It was not in a chunk. Everything a retrieval system can do is bounded by how someone cut the text — and that cut was made months earlier, by a script, without ceremony.**

Ingestion is not a technical step that happens before the interesting work. It is the most consequential design decision in the entire retrieval pipeline, and it is made once, early, and rarely revisited. The chunking strategy you choose today determines the quality ceiling of every answer the system will ever give.

### Closing — What to Think About Before Lesson 5

Three questions:

1. Name the four decisions ingestion makes. Which one is a governance boundary rather than a technical one?
2. Why is scaffolding dangerous in a retrieval corpus? What's the difference between a record that a decision was made and the reasoning behind it?
3. What does it mean that a chunk is simultaneously the retrieval unit, citation unit, cost unit, and evaluation unit?

Before Lesson 5 — Embeddings and Retrieval — think about this: chunking decides what the retrieval system can see. But how does it actually search? The next lesson is about embeddings, similarity, and the difference between a text that is close in space and a text that is the answer.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** Student asks "What is 'chunking'? Why does it matter so much?"
> **Purpose:** Explain chunking using a book indexing analogy.
> **Duration:** ~2 min

Think of it this way. Imagine you have a reference library — hundreds of books — and a student asks a question. You need to find the answer quickly.

One approach: you photocopy every page of every book and put each photocopy in a separate folder. When the student asks a question, you search through the folders for the page that contains the answer. This is fixed-size chunking — every 512 tokens, cut. Simple, predictable, but the page might be split across two folders, or the heading might be on one page and the answer on the next.

A better approach: you create a card catalog. Each card describes a section of a book — its topic, its headings, its key points. When the student asks a question, you search the card catalog first, find the relevant section, and then retrieve the specific page. This is structure-aware chunking — it respects the natural boundaries of the document.

The best approach: you read each book carefully and create a detailed index that maps topics to specific pages. When the student asks a question, the index tells you exactly which page contains the answer. This is semantic chunking — it uses the content itself to determine boundaries.

The key insight: the quality of your search is bounded by the quality of your indexing. If your index is wrong — if a heading and its answer are on different cards — no amount of searching will find the answer. The indexing decision is made once, early, and every subsequent search depends on it.

---

## ALTERNATIVE 2: EXAMPLES

> **Trigger:** Student asks "Can you show me a real example of bad chunking?"]
> **Purpose:** Concrete examples of chunking failures in production retrieval systems.
> **Duration:** ~2 min

Here are three chunking failures from production retrieval systems.

**Example 1: The split table.** A policy management platform deployed a retrieval system over its policy documents. Documents were chunked at 512 tokens. A policy on data retention had a table at the end listing retention periods for different data types. The table was split across two chunks — the first half in one chunk, the second half in the next. When a user asked "What is the retention period for financial records?", the retrieval system found the chunk containing the first half of the table, which listed email and document retention but not financial records. The answer was accurate but incomplete — the financial records row was in the next chunk, which was never retrieved. The fix was structure-aware chunking that kept tables intact within a single chunk.

**Example 2: The orphaned heading.** A compliance platform deployed retrieval over regulatory documents. A regulation had a section titled "Requirements for Data Processors" with detailed requirements listed in bullet points. The heading fell at the end of one chunk, and the bullet points fell in the next. When a user asked about processor requirements, the retrieval system found the chunk containing the heading but no requirements. It returned the heading text — "Requirements for Data Processors" — as the answer, with no content. The user got a title with no information. The fix was ensuring that headings and their content stay in the same chunk.

**Example 3: The changelog contamination.** A product documentation platform deployed retrieval over its documentation. The documentation included a changelog section that recorded every change to the product. Changelog entries were written in the vocabulary of the product — "Fixed: chunking strategy now respects document structure." When a user asked "What is the chunking strategy?", the retrieval system found a changelog entry describing the chunking strategy change. It surfaced the changelog entry as the answer — but a changelog entry is a record that a change was made, not the documentation of the strategy itself. The user received a historical note instead of the actual documentation. The fix was excluding changelog sections from the ingestion corpus.

The pattern in all three: **the chunking decision determined what the retrieval system could find, and the wrong chunking decision made the right answer invisible.** No metric moved — retrieval precision looked fine — because the evaluation measured whether the right chunk was retrieved, not whether the right answer existed within the retrieved chunk.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "What is 'chunking'? Why does it matter so much?" | After Opening — before "Ingestion Is a Decision, Not a Step" | Alt 1: Analogy |
| 2 | "Can you show me a real example of bad chunking?" | After "Three Strategies, and What Each Optimises" — before "The One That Matters" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
