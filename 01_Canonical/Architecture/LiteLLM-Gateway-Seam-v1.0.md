---
title: "LiteLLM as Provider/Model Gateway Seam"
type: canonical-architecture
status: locked
version: v1.0
last_updated: 2026-08-28
owner: Anand Ganesan (Founder & MD)
co_owner: masterpod, Engineering
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - ctopod
  - masterpod
related:
  - "[[8-Layer-Architecture]]"
  - "[[Engineering-and-Technology-Blueprint-v1.0]]"
  - "[[AI-ML-Infrastructure-Architecture-v1.0]]"
  - "[[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]"
  - "[[Edu-OS-Environment-Config-Deployment-v0.1]]"
vault_path: Quintuple-KB/01_Canonical/Architecture/LiteLLM-Gateway-Seam-v1.0.md
tags: [architecture, gateway, litellm, model-routing, provider-seam, canon, v1.0]
---

# LiteLLM as Provider/Model Gateway Seam v1.0

> **Canonical Architecture Rule.** Ratified by masterpod on 2026-08-28.

## §1 — The Rule

AI-enabled application code routes model calls through a governed gateway seam such as LiteLLM; application code does not call a provider directly. Provider, model, budget, guardrail, residency, and fallback choices remain configuration- and policy-controlled at the gateway boundary.

## §2 — Rationale & Evidence

The gateway seam ensures model portability, provider redundancy, and centralized governance without requiring application-code changes for operational adjustments.

- **Academy Platform:** LiteLLM on Fly.io Mumbai routes Phase 1 generation to AWS Bedrock Mumbai, explicitly rejecting direct provider calls. Cite: Academy Platform ADR P-001 [1].
- **Edu OS:** Uses LiteLLM as the OpenAI-compatible provider-swap seam, treating model/provider selection as configuration-driven. Cite: Edu-OS Environment/Deployment Guide [2].
- **MFQ Infrastructure:** Distinguishes gateway/routing from per-model runtime selection. Cite: AI/ML Infrastructure Architecture §2.2 [3].

## §3 — Boundary & Consequence

This rule does not mandate a specific provider (e.g., Bedrock), hosting platform (e.g., Fly.io), or model. It mandates the **control seam**. Each vertical or system selects its provider and runtime under its own residency, legal, cost, and quality gates, provided they are routed through the gateway.

## §4 — References

[1] [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]  
[2] [[Edu-OS-Environment-Config-Deployment-v0.1]]  
[3] [[AI-ML-Infrastructure-Architecture-v1.0]]

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-08-28 | Initial canonical release. Ratified by masterpod (Strategy & Capital). | masterpod |
