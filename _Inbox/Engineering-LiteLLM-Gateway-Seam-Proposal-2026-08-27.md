---
title: Proposal — LiteLLM as Provider/Model Gateway Seam v0.1
type: proposal-packet
status: RATIFIED — see 01_Canonical/Architecture/LiteLLM-Gateway-Seam-v1.0.md
version: v0.1
last_updated: 2026-08-28
ratification_date: 2026-08-28
addressed_to: Strategy & Capital / masterpod
prepared_by: Engineering / ctopod
write_authority: Proposal only; no canonical write
classification: Hybrid IP
---

# Proposal — LiteLLM as Provider/Model Gateway Seam v0.1

**Packet ID:** `ENG-CTOPOD-20260827-PROP-LITELLM-01`  
**Addressed to:** Strategy & Capital / masterpod  
**Co-review:** Engineering; Legal & Governance where provider, residency, or data-processing obligations change

## Proposed rule

Adopt the following as a cross-system engineering method, subject to Strategy/masterpod ratification:

> AI-enabled application code routes model calls through a governed gateway seam such as LiteLLM; application code does not call a provider directly. Provider, model, budget, guardrail, residency, and fallback choices remain configuration- and policy-controlled at the gateway boundary.

## Evidence

- Academy Platform ADR P-001 uses LiteLLM on Fly.io Mumbai and explicitly rejects direct Bedrock calls from application code: `03_Verticals/03_MindFleet-Academy-Platform/03_ADR/Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0.md` §§2, Architecture, Consequences.
- Edu OS deployment doctrine uses LiteLLM as the OpenAI-compatible provider-swap seam and identifies model/provider selection as configuration-driven: `03_Verticals/08_Edu-OS/08_Build-Guides/Edu-OS-Environment-Config-Deployment-v0.1.md` §5.
- MFQ AI/ML Infrastructure distinguishes gateway/routing from per-model runtime selection: `02_Functions/03_Engineering-and-Technology/AI-ML-Infrastructure-Architecture-v1.0.md` §2.2.

## Boundary and consequence

This proposal does not mandate Bedrock, Fly.io, a particular model, or one deployment topology. It proposes only the control seam. A vertical may select its provider and runtime under its own residency, legal, cost, and quality gates.

## Required decision output

```text
CANON_PROPOSAL_STATUS: RATIFIED
LITELLM_GATEWAY_SEAM: RATIFIED as 01_Canonical/Architecture/LiteLLM-Gateway-Seam-v1.0.md
EXCEPTIONS_AND_SCOPE: Per canonical document
```

**RATIFIED — see 01_Canonical/Architecture/LiteLLM-Gateway-Seam-v1.0.md**
