---
title: "ADR-ENG-003 Inference Gateway Without LiteLLM — direct Bedrock, in-app gateway features"
type: architectural-decision-record
status: living
version: v1.2
last_updated: 2026-11-12
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, masterpod, engineer]
related:
  - "[[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]"
  - "[[ADR-ENG-002-AWS-Demo-Hosting-v1.0]]"
  - "[[AWS-Activate-Credit-and-Supabase-Migration-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/02_Architecture-Decisions/ADR-ENG-003-Inference-Gateway-Without-LiteLLM-v1.0.md
tags: [adr, architectural-decision-record, litellm, bedrock, inference, gateway, aws, academy]
---

# ADR-ENG-003 — Inference Gateway Without LiteLLM

**Status:** accepted, 7 Nov 2026
**Supersedes:** the LiteLLM gateway mechanism in [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]] (the gateway-as-portability-seam approach). P001 remains authoritative for what the product **is** — the voluntary sovereignty commitment and the Phase 1 Bedrock-Claude backend are unchanged. This ADR changes the **mechanism**: the LiteLLM gateway is decommissioned and its responsibilities move into the application.

## Context

`academy-litellm` is one of the six services running on Fly.io today (`academy-api`, `academy-frontend`, `academy-tutor`, `academy-litellm`, `academy-embeddings`, `quintt-official-website`) — see [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]].

ADR P-001 established the inference architecture: Bedrock-Claude (Sonnet-tier, ap-south-1) as the Phase 1 backend, with the **LiteLLM gateway as the portability seam** — a configuration-change path to self-hosted open-source inference when Phase 2 GPU infrastructure arrives (the voluntary sovereignty commitment).

The decision taken in this session removes the gateway layer:

## Decision

1. **Drop LiteLLM.** The `academy-litellm` service is decommissioned. `academy-api` and `academy-tutor` call Amazon Bedrock **directly** via the AWS SDK (boto3 / AWS SDK for JS), authenticated by an **IAM instance role** (EC2/ECS instance profile) — no gateway key, no gateway service, no gateway network hop.

2. **Build the gateway features in-app, without LiteLLM:**
   - **Rate limiting** — per-key throttling at the application layer
   - **Token logging / cost tracking** — prompt and completion token counts logged per request; cost computed from Bedrock pricing
   - **Virtual keys / budgets** — API keys with spend caps, enforced by the application
   - **Model routing** — the application's own routing layer maps model requests to Bedrock model IDs

3. **Keep Ollama for embeddings.** The embedding model (`nomic-embed-text`) stays on Ollama, running on the same instance. The pgvector index pipeline continues to use it.

## Consequences

**Positive:**
- One less service to run, patch, and secure — the gateway was a second attack surface and a second ops dependency
- Direct IAM authentication: no gateway API key to manage or rotate; the instance role is the only credential
- Full ownership of cost logging: token counts and costs are recorded at the point of use, not via a gateway's accounting
- No LiteLLM version/upgrade risk; the Bedrock API surface is stable and well-documented

**Negative / costs of the decision:**
- The gateway features (rate limiting, budgets, routing, token logging) must be built and maintained in-app — this is real engineering work that LiteLLM provided for free
- Loss of LiteLLM's ecosystem: model catalog, built-in fallbacks, response caching — each must be replaced or accepted as absent
- The portability seam changes: the seam is no longer "swap the gateway config" but "the application's own model-routing layer" — see Amendment to P001 below

**Risks:**
- The Bedrock API surface is wider than a gateway's — retries, throttling (`ThrottlingException`), and model-ID handling are the application's responsibility now
- Budget enforcement is only as good as the in-app key/budget checks — a bug here is a cost leak, whereas LiteLLM enforced at the gateway

## Amendment to P001

P-001's locked decisions stand: Bedrock-Claude, ap-south-1, in-region inference from Phase 1, and the voluntary sovereignty commitment (self-hosted open-source inference as the target architecture).

What changes is the **mechanism** of the portability seam:

| | P-001 (as written) | This ADR |
|---|---|---|
| Phase 1 backend | Bedrock-Claude, ap-south-1 | Unchanged |
| Sovereignty commitment | Self-hosted open-source inference as target | Unchanged |
| Portability seam | LiteLLM gateway (config change) | The application's own model-routing layer (code change) |
| Migration path | Eval-gated gateway swap | Eval-gated routing-layer swap |

The eval-gated migration discipline is preserved: model changes remain gated by the same evaluation criteria; only the swap mechanism moves from configuration to code.

## Migration steps

1. Decommission `academy-litellm` (Fly.io service) — remove from deployment, DNS, and secrets
2. `academy-api` / `academy-tutor`: replace the LiteLLM client with a direct Bedrock client (AWS SDK); authenticate via the IAM instance role
3. Implement the in-app gateway features: rate limiting (per-key), token logging + cost tracking, virtual keys with budgets, model routing
4. Confirm Ollama (`nomic-embed-text`) continues to serve embeddings on the same instance
5. Update P-001 to reference this ADR as the mechanism amendment (P-001 stays locked for what the product is; this ADR governs the mechanism)

## CHANGELOG

| Version | Date | Change | Author |
|---------|------|--------|--------|
| v1.2 | 2026-11-12 | **Go-live verified.** The three open caveats from v1.1 are closed: (1) `openai.gpt-oss-20b` answers on the `/v1` prefix in ap-south-1 (availability confirmed); (2) tool-calling caveat moot — the tutor uses no tools; (3) the instance role is least-privilege: `bedrock-mantle:CreateInference` + `ListModels`, both scoped to `arn:aws:bedrock-mantle:ap-south-1:486208158119:project/default` (the foundation-model ARN shape is rejected; `project/default` is the live resource). Tutor live on `academy-prod` behind Caddy at `/tutor/*`; N-574 gate passed 3/3 (citations in every run, identical retrieved chunk IDs). Citation guard (PR #7) closes the model's marker-compliance gap. Remaining ADR scope: in-app gateway features (rate limiting, virtual keys/budgets, model routing) per decision 3 — tracked as N-582. | AG via session decision |
| v1.1 | 2026-11-12 | **Decommission forced; direct surface locked as Mantle.** Fly is deactivated and unreachable — `academy-litellm` and the tutor's Fly deployment are gone; there is no gateway to migrate past. The tutor calls Bedrock Mantle directly (`bedrock-mantle.ap-south-1.api.aws/v1`, `openai.gpt-oss-20b`) via AWS credentials from the IAM instance role. R-17 (`BEDROCK_MANTLE_API_KEY` provenance) is moot: the old key died with Fly, and IAM instance-role auth replaces static keys per this ADR's own decision 1. Founder ruling: Mantle locked as the direct surface; the tutor goes live with the migration. Verify gpt-oss-20b availability and tool-calling support in ap-south-1 before go-live. | AG via session decision |
| v1.0 | 2026-11-07 | Initial document. LiteLLM decommissioned; direct Bedrock via AWS SDK with IAM instance role; gateway features (rate limiting, token logging/cost tracking, virtual keys/budgets, model routing) built in-app; Ollama retained for embeddings. Amends P-001's LiteLLM-gateway portability seam. | AG via session decision |
