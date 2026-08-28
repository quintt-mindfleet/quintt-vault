---
title: LiteLLM as Provider/Model Gateway Seam
type: canonical-architecture-document
status: locked
version: v1.0
last_updated: 2026-08-28
ratified_by: Strategy & Capital / masterpod
ratification_date: 2026-08-28
source_proposal: ENG-CTOPOD-20260827-PROP-LITELLM-01
classification: Hybrid IP
---

# LiteLLM as Provider/Model Gateway Seam

## Rule
AI-enabled application code routes model calls through a governed gateway seam such as
LiteLLM; application code does not call a provider directly. Provider, model, budget,
guardrail, residency, and fallback choices remain configuration- and policy-controlled at
the gateway boundary.

## Scope and exceptions
This does not mandate Bedrock, Fly.io, a particular model, or one deployment topology. It
mandates only the control seam. A vertical may select its provider and runtime under its
own residency, legal, cost, and quality gates. No exceptions granted at ratification. A
vertical requiring direct provider access must bring a documented rationale (latency,
contractual, or technical constraint) as an amendment request to masterpod.

## Evidence
- Academy Platform ADR P-001 uses LiteLLM on Fly.io Mumbai and explicitly rejects direct
  Bedrock calls from application code.
- Edu-OS deployment doctrine uses LiteLLM as the OpenAI-compatible provider-swap seam.
- MFQ AI/ML Infrastructure distinguishes gateway/routing from per-model runtime selection
  (§2.2).

## Co-review
Legal & Governance where provider, residency, or data-processing obligations change.
