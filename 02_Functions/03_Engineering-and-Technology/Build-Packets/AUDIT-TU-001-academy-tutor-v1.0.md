---
title: "AUDIT-TU-001 — academy-tutor read-only audit"
type: audit
packet_type: audit
packet_id: AUDIT-TU-001
status: living
version: v1.0
last_updated: 2026-10-30
owner: Founder
classification: internal
agent_scope: internal-exclude
repository: academy-tutor
changes_repository: false
estimated_minutes: 20
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/AUDIT-TU-001-academy-tutor-v1.0.md"
tags: [build-packet, audit, read-only, academy-tutor, rag]
related:
  - "[[Audit-Packet-Standard-v1.0]]"
  - "[[BUILD-TU-001-academy-tutor-v1.0]]"
  - "[[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
---

# AUDIT-TU-001 — academy-tutor read-only audit

> **This packet changes nothing — it is READ-ONLY (Rule 1).** It reads the repository and prints what it finds. Run every command from the repository root.
>
> **The repository's job** is the retrieval-augmented Tutor: it must abstain rather than guess, cite what it used, scope retrieval to admissible content, and write an audit record that cannot be skipped. Every parameter below is locked by ADR-P-003 and the Tutor specification, so the audit tests the code against those locked values rather than against opinion.

## RULES — read before running anything

1. **READ-ONLY.** Create, modify, move or delete no file. No commit, push, install, embed, re-index, migrate, deploy or configuration change. If a step appears to need a write, stop and report the step number.
2. **NO SECRETS.** Never print the value of an environment variable, token, model ARN with credentials, or API key. Names and non-secret identifiers only.
3. **VERBATIM OUTPUT.** For each step, print a heading `=== STEP n ===` then the raw output. Do not summarise or tidy.
4. **NO FIXES.** If a command fails, paste the error and continue.
5. **RESPECT THE BOUNDS.** Do not remove a `| head -N`.
6. **STAY IN THIS REPOSITORY.** Do not query the vector store, the database, or a model provider.

---

## Step 1 — Identity

```bash
pwd
git rev-parse --show-toplevel
git rev-parse --abbrev-ref HEAD
git rev-parse HEAD
git status --porcelain=v1 | head -40
git log -12 --format='%H|%ad|%an|%s' --date=iso-strict
git remote -v | sed -E 's#//[^@/]*@#//***REDACTED***@#'
```

---

## Step 2 — Toolchain and shape

```bash
node -v 2>&1; echo "---"; (pnpm -v || npm -v) 2>&1
ls -1 package.json pnpm-lock.yaml package-lock.json 2>&1
node -e "const s=require('./package.json').scripts||{};console.log(Object.keys(s).sort().join('\n'))" 2>&1 | head -30
echo "--- source tree ---"
find src -maxdepth 2 -type d 2>/dev/null | head -30
echo "--- entry points ---"
ls -1 src/index.ts src/server.ts src/app.ts 2>/dev/null
```

---

## Step 3 — Locked retrieval parameters (ADR-P-003 D-B1, D-B2, D-B3)

**Expect exactly:** `top_k = 8`, `similarity_floor = 0.70`, `min_chunk_count = 2`, RRF `k = 60`, and **no reranker in Phase 1** (rerank scores logged as null).

```bash
grep -rnE "top_k|topK" --include='*.ts' --include='*.js' --include='*.json' . 2>/dev/null | grep -v node_modules | head -20
grep -rnE "similarity_floor|similarityFloor" . 2>/dev/null | grep -v node_modules | head -20
grep -rnE "min_chunk_count|minChunkCount" . 2>/dev/null | grep -v node_modules | head -20
grep -rnE "\brrf\b|reciprocal|k\s*[:=]\s*60" --include='*.ts' --include='*.js' . 2>/dev/null | grep -v node_modules | head -15
out=$(grep -rniE "rerank" . --include='*.ts' --include='*.js' 2>/dev/null | grep -v node_modules | head -15); echo "${out:-"NO RERANK REFERENCE — consistent with Phase 1"}"
```

---

## Step 4 — Chunking parameters (ADR-P-003 D-A1)

**Expect:** heading-aware, section-anchored chunking, **512 tokens with 15% overlap, max 768**.

```bash
grep -rnE "512|768|0\.15|overlap" --include='*.ts' --include='*.js' . 2>/dev/null | grep -v node_modules | grep -iE "chunk|overlap|token" | head -20
grep -rniE "heading|section" --include='*.ts' . 2>/dev/null | grep -v node_modules | grep -iE "chunk" | head -15
```

---

## Step 5 — Corpus boundary: retrieval scoped to `agent_scope='tutor'`

**Expect:** the filter exists and is applied server-side. This is the single most consequential control in the product: content marked `internal-exclude` — answer keys, rubrics, governance documents — must be unreachable.

```bash
grep -rn "agent_scope" . --include='*.ts' --include='*.js' --include='*.sql' 2>/dev/null | grep -v node_modules | head -25
grep -rn "'tutor'\|\"tutor\"" --include='*.ts' . 2>/dev/null | grep -v node_modules | head -20
echo "--- is the filter in the query or in code? ---"
f=$(grep -rln "agent_scope" --include='*.ts' . 2>/dev/null | grep -v node_modules | head -1); [ -n "$f" ] && sed -n '1,60p' "$f"
```

---

## Step 6 — Abstention gate and fail-closed behaviour

**Expect:** abstain before generation when fewer than `min_chunk_count` chunks clear `similarity_floor`; abstention is a valid outcome, not an error; a retrieval or model failure returns an error rather than a guess; **503 when the Tutor cannot retrieve** (tracker B-03).

```bash
grep -rnE "abstain|abstention" --include='*.ts' . 2>/dev/null | grep -v node_modules | head -25
grep -rnE "no_chunks|low_score|scope_out" --include='*.ts' . 2>/dev/null | grep -v node_modules | head -20
grep -rnE "503|SERVICE_UNAVAILABLE|fail.?closed" --include='*.ts' . 2>/dev/null | grep -v node_modules | head -15
```

---

## Step 7 — Style modes (six) and per-mode faithfulness

**Expect:** six style modes, applied at the prompt layer only, with no mode permitted to drop a citation.

```bash
grep -rnE "style_mode|styleMode" --include='*.ts' . 2>/dev/null | grep -v node_modules | head -25
echo "--- mode values ---"
grep -rhoE "'(socratic|direct|formal|casual|exam|mentor|default|concise|detailed|explanatory|quiz|debate)[a-z_-]*'" --include='*.ts' . 2>/dev/null | grep -v node_modules | sort -u | head -20
```

---

## Step 8 — Audit write, hard-stop (C4 / G2 / AGF Rule 1)

**Expect:** a per-turn immutable record written in the Tutor's own transaction **before** the response surfaces; a write failure produces no response, a `system_errors` record and an alert. **The raw query is not stored** — a SHA-256 hash is.

```bash
grep -rn "turn_id\|audit_ref" --include='*.ts' . 2>/dev/null | grep -v node_modules | head -20
grep -rniE "query_hash|sha256|createHash" --include='*.ts' . 2>/dev/null | grep -v node_modules | head -20
grep -rniE "system_errors|audit_fail" --include='*.ts' . 2>/dev/null | grep -v node_modules | head -15
grep -rnE "retrieved_chunk_ids|retrieved_text|token_cost|latency_ms" --include='*.ts' . 2>/dev/null | grep -v node_modules | head -20
```

---

## Step 9 — Escalation emit on abstain (C7 / TU-D3)

**Expect:** fire-and-forget POST to the API's internal escalation endpoint; never blocks the student's response; failure retries with a bound.

```bash
grep -rniE "escalat" --include='*.ts' . 2>/dev/null | grep -v node_modules | head -20
```

---

## Step 10 — RAGAS gate in CI (P-003 D-C1) and the golden set

**Expect:** a workflow or script gating four dimensions at `faithfulness ≥ 0.90`, `answer relevancy ≥ 0.85`, `context precision ≥ 0.80`, `context recall ≥ 0.80`, with per-style-mode faithfulness at ≥ 0.90. **The golden Q&A set (AP-045) is the gate's dependency** — the vault records it as *to-author*, and this step establishes whether it now exists and how many items it holds.

```bash
echo "--- CI workflows ---"
ls -1a .github/workflows 2>/dev/null || echo "NO .github/workflows"
find .github -name '*.y*ml' 2>/dev/null | head -10
echo "--- RAGAS references ---"
grep -rniE "ragas|faithfulness|context_precision|context_recall|answer_relevancy" . --include='*.ts' --include='*.js' --include='*.y*ml' --include='*.json' --include='*.md' 2>/dev/null | grep -v node_modules | head -30
echo "--- thresholds as literals ---"
grep -rnE "0\.9|0\.85|0\.8[0-9]?" --include='*.y*ml' --include='*.ts' . 2>/dev/null | grep -v node_modules | grep -iE "faith|relev|precision|recall" | head -20
echo "--- golden set ---"
find . -path ./node_modules -prune -o -iname '*golden*' -print 2>/dev/null | head -10
f=$(find . -path ./node_modules -prune -o -iname '*golden*' -print 2>/dev/null | head -1); [ -n "$f" ] && { echo "file: $f"; wc -l "$f"; } || echo "NO GOLDEN SET FILE FOUND"
```

---

## Step 11 — Model access, region and portability (ADR-P-001, AP-053)

**Expect:** inference through the LiteLLM gateway, in-region, with no provider SDK hard-wired into business logic. Report **names** of environment variables, never values.

```bash
grep -rhoE "process\.env\.[A-Z0-9_]+" --include='*.ts' . 2>/dev/null | grep -v node_modules | sed 's/process\.env\.//' | sort -u | head -40
echo "--- provider SDKs ---"
grep -E '"(bedrock|@aws-sdk|openai|anthropic|cohere|litellm)' package.json 2>/dev/null | head -10
echo "--- region strings ---"
grep -rnoE "ap-south-[12]|us-east-[12]|eu-[a-z]+-[0-9]" --include='*.ts' --include='*.json' --include='*.y*ml' . 2>/dev/null | grep -v node_modules | sort -u | head -10
echo "--- model identifiers (non-secret) ---"
grep -rnoE "(anthropic|amazon|meta|mistral|cohere)\.[a-z0-9.:-]+" --include='*.ts' --include='*.json' . 2>/dev/null | grep -v node_modules | sort -u | head -15
```

---

## Step 12 — Test inventory (do not run)

```bash
grep -rlnE "describe\(|it\(|test\(" --include='*.test.ts' --include='*.spec.ts' . 2>/dev/null | grep -v node_modules | wc -l
grep -rlnE "describe\(|it\(|test\(" --include='*.test.ts' --include='*.spec.ts' . 2>/dev/null | grep -v node_modules | head -30
ls -1 jest.config* vitest.config* 2>/dev/null || echo "no runner config at root"
node -e "const s=require('./package.json').scripts||{};for(const k in s) if(/test|eval|ragas/.test(k)) console.log(k+' :: '+s[k])" 2>&1 | head -15
```

---

## Step 13 — Boundaries of this audit

```bash
echo "Root entries:"; ls -1a | head -30
echo "--- docs in repo ---"; find . -maxdepth 2 -iname '*.md' -not -path './node_modules/*' 2>/dev/null | head -20
echo "--- anything that could re-index or write to the vector store ---"
grep -rlnE "upsert|index_documents|create_collection|delete_collection" . --include='*.ts' --include='*.sh' 2>/dev/null | grep -v node_modules | head -10
```

**Do not run anything listed in the last block.**

---

## Step 14 — Evidence bundle

```
=== BUNDLE AUDIT-TU-001 ===
1  ENVIRONMENT     <date -u> · <whoami> · <machine label>
2  BASE            branch=< > head=<40-char SHA> dirty=<yes/no + count>
3  TOOLCHAIN       node=<v> pm=<pnpm|npm>@<v> TS=<v> lockfile=<y|n>
4  INVENTORY       source modules=<n> files=<n> test files=<n> routes=<n>
5  CLAIMS          top_k / floor / min_chunks / rrf / rerank / agent_scope / abstention / audit hard-stop / ragas — each matched or not
6  GAPS            locked parameters absent from code; style modes below six; golden set absent; RAGAS gate absent
7  RETRIEVAL       top_k=<v> similarity_floor=<v> min_chunk_count=<v> rrf_k=<v> rerank=<present|ABSENT>
8  CHUNKING        size=<v> overlap=<v> max=<v> heading-aware=<y|n>
9  CORPUS BOUNDARY agent_scope filter=<present|absent> applied=<where>
10 ABSTENTION      gate before generation=<y|n> reasons=<list> 503 fail-closed=<y|n>
11 STYLE MODES     count=<n> prompt-layer only=<y|n>
12 AUDIT WRITE     immutable per-turn=<y|n> own transaction=<y|n> hard-stop=<y|n> raw query stored=<yes — FINDING|no, hash only>
13 ESCALATION      emit on abstain=<y|n> non-blocking=<y|n>
14 RAGAS GATE      workflow=<path|ABSENT> thresholds=<0.90/0.85/0.80/0.80|other> per-mode=<y|n> golden set=<path|ABSENT> golden items=<n|0>
15 MODEL           gateway=<name|direct SDK> region=<value> env names=<count>
16 ABSENCE         re-rank and golden-set results: <as printed>
17 DEVIATIONS      <anything found that this packet did not ask for>
18 NOT EXAMINED    live retrieval quality; vector store contents; running the RAGAS gate; model responses
19 CONTRADICTIONS  <where the repo disagrees with the locked ADR values in Steps 3, 4 and 10>
=== END BUNDLE AUDIT-TU-001 ===
```

**Do not include:** any API key, AWS credential, model ARN containing account identifiers, or connection string.

---

## What the vault does with this

Steps 3, 4 and 10 are checked against locked ADR values, so any difference is a finding rather than a preference. Step 10 also answers a question the FDE curriculum now depends on: **whether the golden Q&A set exists and how many items it holds.** FDE's F4.1.2 chapter teaches from that gate, and it currently describes the set as a prerequisite that had not yet been authored.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-30 | Initial packet. Fourteen read-only steps testing the Tutor against its own locked specifications: retrieval parameters, chunking parameters, the `agent_scope` corpus boundary, abstention and fail-closed behaviour, six style modes, the audit hard-stop with the no-raw-query requirement, escalation emit, the RAGAS gate with per-mode faithfulness and the golden set's existence, model access and region, and test inventory without execution. | masterpod (Strategy & Capital) |
