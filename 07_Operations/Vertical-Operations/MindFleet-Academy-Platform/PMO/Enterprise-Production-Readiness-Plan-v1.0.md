---
title: "Enterprise Production Readiness Plan"
type: plan
status: living
version: v1.0
last_updated: 2026-11-07
tags: [enterprise, production-readiness, security, compliance, reliability, observability, ci-cd, disaster-recovery]
owner: masterpod (Strategy & Capital)
approver: AG (Founder)
---

# Enterprise Production Readiness Plan — MindFleet Academy Platform

## 1. Purpose

This document defines the engineering standards the MindFleet Academy Platform must meet to be **enterprise-level production ready**, and lists the concrete tasks to achieve them. It is the baseline for planning engineering work.

**What "enterprise-level production ready" means:**

| Dimension | Standard |
|-----------|----------|
| Security | SOC 2 Type II aligned; OWASP ASVS L2; least-privilege throughout |
| Compliance | GDPR, India DPDP Act, FERPA-aligned (education data); PCI-DSS scope for payments |
| Reliability | 99.9% uptime SLO (43m/month budget); tested rollback; documented DR |
| Observability | Structured logs, metrics, traces with SLO dashboards and alerting |
| CI/CD | Gated pipelines, automated rollback, progressive rollout, migration-aware deploys |
| Data | Encrypted at rest + in transit; tested backups; documented RPO/RTO; RLS on all tenant-scoped tables |
| AI-specific | Prompt-injection defense, model versioning, RAGAS quality gate, cost controls, audit logging of model calls |

## 2. Current State Assessment

The deep audit (2026-11-06) established the exact code state. Mapped against enterprise standards:

| Enterprise Area | Current Status | Gap |
|----------------|---------------|-----|
| Authentication & Authorization | JWT + Supabase Auth; SQL role functions (`is_admin`, `is_student`, etc.); RLS on all tenant-scoped tables | No SSO/SAML; no MFA enforcement; no ABAC; no session revocation; admin keys in browser bundle risk |
| Secrets Management | API keys in build args (Docker); Supabase keys in build args | No secrets manager (Vault/AWS Secrets Manager/SSM); no rotation runbook; no repository history scan |
| Application Security | Input validation on API routes; CORS configured; Caddy reverse proxy | No SAST/DAST in CI; no dependency vulnerability scanning; no pen test; OWASP ASVS not mapped; security headers not verified |
| Database & Data | 105 migrations, 42 tables, RLS, audit substrate (`audit_log`, `system_errors`) | No tested backup/restore; no documented RPO/RTO; no connection pooling config; no read replica; no encryption at rest verified |
| Payments & Billing | Razorpay integration, webhook handling, idempotent design | Webhook signature verification unverified; no billing event lifecycle audit; PCI-DSS scope undefined |
| Error Handling & Reliability | Structured error responses; health endpoint live | No circuit breakers; no retry/backoff policy; no dead-letter queue; no graceful degradation plan; no load testing |
| CI/CD & Deployment | GitHub Actions CI; Docker compose deploy on EC2; manual deploy process | No canary/progressive rollout; no automated rollback; no migration-aware deploy gate; no three-environment isolation; production branch protection unverified |
| Logging & Monitoring | Basic logging; health endpoint | No structured JSON logs with correlation IDs; no metrics collection; no trace propagation; no alerting; no SLO dashboards |
| Performance | App boots, public pages 200 | No load testing; no caching strategy; no CDN; no capacity plan; no auto-scaling |
| Code Health | 91/91 frontend tests; 1/1 platform tests; API/tutor blocked by pnpm gate | API test suite blocked; tutor test suite blocked; no contract tests; no e2e tests; no chaos engineering |
| Privacy & Compliance | Consent tracking; data export on request | No personal-data inventory; no data retention policy; no GDPR/DPDP compliance documentation; no subprocessor list; no DPA with model providers |
| AI Engineering | Scope-out classifier; 6 style modes; RAGAS reports; audit substrate | RAGAS quality gate failing (3/28); no prompt-injection defense; no model versioning; no cost quotas; no model call audit logging |
| Handover | Build packets, cadence, PMO registers | No production readiness report; no runbooks; no incident response plan; no on-call rotation; no architecture diagram |

## 3. Enterprise Standards Framework

### 3.1 SOC 2 Trust Service Criteria (mapped to platform)

| Criterion | What It Requires | Platform Implementation |
|-----------|-----------------|------------------------|
| **Security (CC6, CC7)** | Access controls, monitoring, incident response | RLS + SQL role functions + JWT. Needs: SSO/MFA, audit logging, pen test, incident response plan |
| **Availability (A1)** | System available per SLA | EC2 + Caddy + Docker. Needs: SLO definition, load testing, auto-scaling, DR plan |
| **Processing Integrity (PI1)** | Complete, valid, accurate processing | Migration-driven schema. Needs: contract tests, migration dry-runs, data validation |
| **Confidentiality (C1)** | Protect confidential data | RLS on tenant data. Needs: encryption at rest, DLP, data classification |
| **Privacy (P1-P8)** | Personal information handled per policy | Consent tracking exists. Needs: GDPR/DPDP compliance, data inventory, retention policy, deletion paths |

### 3.2 12-Factor App Compliance

| Factor | Status | Action |
|--------|--------|--------|
| 1. Codebase | ✅ 5 repos, Git | — |
| 2. Dependencies | ⚠️ Lock files present, no SBOM | Generate SBOM, add dependency scanning |
| 3. Config | ⚠️ Env vars used, but keys in build args | Move to secrets manager; never embed in client bundle |
| 4. Backing Services | ⚠️ Postgres via Supabase, no circuit breakers | Add circuit breakers for Supabase/LLM API calls |
| 5. Build, Release, Run | ⚠️ Manual Docker compose deploy | Automate pipeline; migration-aware deploy gate |
| 6. Processes | ⚠️ Stateless API, but no auto-scaling | Add HPA / auto-scaling group |
| 7. Port Binding | ✅ Caddy → containers | — |
| 8. Concurrency | ❌ Single instance, no auto-scaling | Multi-instance with ALB; auto-scaling policy |
| 9. Disposability | ⚠️ Containers start fast | Add graceful shutdown (SIGTERM handling) |
| 10. Dev/Prod Parity | ❌ Dev = local, Prod = EC2 | Container-based dev environment; parity checklist |
| 11. Logs | ❌ No structured logging pipeline | Structured JSON logs to stdout; centralize via CloudWatch/Loki |
| 12. Admin Processes | ⚠️ Migrations run manually | Automate migration runner; separate admin jobs |

### 3.3 OWASP Top 10 (2025) — Platform Mapping

| Risk | Platform Status | Action |
|------|----------------|--------|
| A01 Broken Access Control | ✅ RLS + SQL roles | Verify no endpoint bypasses RLS; add object-level permission tests |
| A02 Cryptographic Failures | ⚠️ TLS via Caddy | Verify TLS 1.3; enable HSTS; verify encryption at rest on Postgres |
| A03 Injection | ⚠️ Parameterized queries via Supabase client | Add SQL injection tests; verify no raw query strings |
| A04 Insecure Design | ⚠️ No threat model | Create threat model; add security review gate to PRs |
| A05 Security Misconfiguration | ⚠️ Caddy config exists | Verify security headers (CSP, X-Content-Type-Options, Referrer-Policy); audit CORS |
| A06 Vulnerable Components | ❌ No dependency scanning | Add Snyk/Trivy to CI; block on critical CVEs |
| A07 Identification & Auth Failures | ⚠️ JWT auth | Add MFA; add session revocation; add password policy; add rate limiting on auth endpoints |
| A08 Software & Data Integrity | ⚠️ No SBOM | Generate SBOM; verify supply chain |
| A09 Logging & Monitoring Failures | ❌ Basic logging only | Structured logging with correlation IDs; audit log all auth events |
| A10 SSRF | ⚠️ No outbound HTTP proxy | Verify no user-controlled URL fetches; add SSRF protection if needed |

### 3.4 AI-Specific Enterprise Controls (ISO 42001 / NIST AI RMF)

| Control | Platform Status | Action |
|---------|----------------|--------|
| Model versioning | ⚠️ Prompt templates in code | Version control prompt templates; model version registry |
| Prompt-injection defense | ❌ Not implemented | Input sanitization; output validation; system prompt hardening |
| RAGAS quality gate | ❌ Failing (3/28) | Fix pipeline; enforce gate before deploy |
| Model call audit logging | ⚠️ Audit substrate exists | Log every model call: prompt hash, response hash, user, timestamp, cost |
| Cost controls | ❌ No quotas | Per-user token quotas; daily spend caps; model fallback chain |
| Bias testing | ❌ Not implemented | Add bias/fairness evaluation to RAGAS suite |
| Model drift monitoring | ❌ Not implemented | Track accuracy metrics over time; alert on degradation |
| DPA with model providers | ❌ Not verified | Confirm DPA with OpenAI/Bedrock; verify zero-training commitment |

## 4. Task List — Enterprise Production Readiness

### Priority 1: Foundation (Must-Have Before Enterprise Sales)

These are the minimum controls enterprise buyers will ask about in the first security questionnaire.

#### 4.1 Authentication & Authorization

| # | Task | Repo | Standard | Verification |
|---|------|------|----------|-------------|
| 1.1.1 | Enable MFA enforcement for all admin and staff accounts | platform | SOC 2 CC6.1 | MFA enabled on all non-student accounts |
| 1.1.2 | Implement SSO/SAML via Supabase SSO or external IdP | platform, api | SOC 2 CC6.1 | SAML flow tested with a real IdP |
| 1.1.3 | Add session revocation (logout invalidates JWT) | api | SOC 2 CC6.1 | Token rejected after logout |
| 1.1.4 | Audit all endpoints for auth bypass (verify no endpoint skips JWT + RLS) | api | OWASP A01 | Automated test: all 101 endpoints require auth |
| 1.1.5 | Add object-level permission tests (teacher can only see own students) | api | OWASP A01, FERPA | Integration tests for role boundaries |
| 1.1.6 | Add rate limiting on auth endpoints (login, signup, reset) | api | OWASP A07 | Burst test: 100 requests/min blocked |
| 1.1.7 | Implement ABAC for content access (programme entitlements) | platform, api | SOC 2 CC6.2 | Entitlement-gated access tests |

#### 4.2 Secrets Management

| # | Task | Repo | Standard | Verification |
|---|------|------|----------|-------------|
| 1.2.1 | Move all secrets to AWS Secrets Manager or SSM Parameter Store | infra | 12-Factor III, SOC 2 CC6.1 | No secrets in env files or build args |
| 1.2.2 | Remove Supabase service-role key from browser bundle | frontend | SOC 2 CC6.1 | Network trace confirms no service-role key in JS |
| 1.2.3 | Scan repository history for leaked secrets | all | SOC 2 CC6.1 | `trufflehog` or `gitleaks` scan clean |
| 1.2.4 | Rotate all production secrets | infra | SOC 2 CC6.1 | Rotation runbook executed |
| 1.2.5 | Add secret rotation schedule and runbook | infra | SOC 2 CC6.1 | Documented rotation policy |
| 1.2.6 | Add metered-service spend alerts (Supabase, OpenAI/Bedrock, AWS) | infra | Cost control | Alert triggered on test threshold |

#### 4.3 Application Security

| # | Task | Repo | Standard | Verification |
|---|------|------|----------|-------------|
| 1.3.1 | Add SAST (static analysis) to CI pipeline | all | OWASP A06 | CodeQL or Semgrep in CI; blocks on errors |
| 1.3.2 | Add dependency vulnerability scanning (Snyk/Trivy) to CI | all | OWASP A06 | Blocks on critical CVEs |
| 1.3.3 | Verify and tune security headers (CSP, HSTS, X-Content-Type-Options, Referrer-Policy, X-Frame-Options) | infra | OWASP A05 | Security header scan (securityheaders.com) passes |
| 1.3.4 | Audit CORS configuration | api | OWASP A05 | CORS policy reviewed; no wildcard with credentials |
| 1.3.5 | Conduct penetration test (external) | all | SOC 2 CC7.1 | Pen test report; findings remediated |
| 1.3.6 | Map platform to OWASP ASVS L2; document gaps | all | OWASP ASVS | ASVS v5.0 compliance matrix |
| 1.3.7 | Add security review gate to PR checklist | all | SOC 2 CC8.1 | Template updated; security checklist in PR |
| 1.3.8 | Verify webhook signature verification (Razorpay) | api | OWASP A04 | Integration test: forged webhook rejected |

#### 4.4 Data Protection

| # | Task | Repo | Standard | Verification |
|---|------|------|----------|-------------|
| 1.4.1 | Verify Postgres encryption at rest (RDS encryption or Supabase encryption) | infra | SOC 2 C1.1 | Confirm encryption enabled |
| 1.4.2 | Document data classification (public, internal, confidential, restricted) | PMO | SOC 2 C1.1 | Data classification matrix |
| 1.4.3 | Add DLP rules for AI prompts (prevent PII leakage to LLM) | tutor | SOC 2 C1.1 | DLP test: PII in prompt is masked |
| 1.4.4 | Implement backup and restore test (Supabase/RDS snapshot + restore drill) | infra | SOC 2 A1 | Restore test: RTO < 1 hour |
| 1.4.5 | Document RPO/RTO targets | PMO | SOC 2 A1 | RPO < 15 min; RTO < 1 hour documented |
| 1.4.6 | Add connection pooling configuration | api, infra | 12-Factor IV | PgBouncer or Supabase pooler configured |

### Priority 2: Reliability & Observability

These are what enterprise buyers expect to see in an SLA and what keeps the system running.

#### 4.5 Error Handling & Reliability

| # | Task | Repo | Standard | Verification |
|---|------|------|----------|-------------|
| 1.5.1 | Define SLOs: 99.9% availability, 95% p95 latency < 500ms | PMO | SLO | SLO document published |
| 1.5.2 | Implement circuit breakers for Supabase and LLM API calls | api, tutor | Reliability | Circuit breaker trips on dependency failure |
| 1.5.3 | Add retry with exponential backoff + jitter for external calls | api, tutor | Reliability | Retry tests pass |
| 1.5.4 | Implement dead-letter queue for failed jobs | platform, tutor | Reliability | Failed job lands in DLQ; retried |
| 1.5.5 | Add graceful degradation (LLM failure → static fallback content) | tutor | Reliability | Fallback content shown when LLM down |
| 1.5.6 | Conduct load test (expected peak + 50% margin) | infra | SLO | Load test report: error rate < 0.1% at peak |
| 1.5.7 | Add health check endpoints (liveness + readiness) | api, tutor | SLO | Health endpoints return correct status |
| 1.5.8 | Document failure modes and degraded-mode plan | PMO | Reliability | Degraded-mode runbook |

#### 4.6 Logging, Monitoring & Alerting

| # | Task | Repo | Standard | Verification |
|---|------|------|----------|-------------|
| 1.6.1 | Implement structured JSON logging with correlation IDs | api, tutor, frontend | SOC 2 CC7.2 | Logs include request_id, user_id, tenant_id |
| 1.6.2 | Sanitize logs (no passwords, tokens, PII in logs) | all | SOC 2 CC7.2 | Log audit confirms no sensitive data |
| 1.6.3 | Add metrics collection (request rate, latency, error rate, token usage) | api, tutor | SLO | Metrics visible in CloudWatch/Datadog |
| 1.6.4 | Implement distributed tracing (OpenTelemetry) across frontend → API → tutor | all | SLO | Trace spans cover critical paths |
| 1.6.5 | Set up alerting: error spikes, latency breaches, SLO budget burn | infra | SLO | Alerts tested; reach on-call |
| 1.6.6 | Create SLO dashboard (availability, latency, error rate, token cost) | infra | SLO | Grafana dashboard published |
| 1.6.7 | Audit log all authentication events (login, logout, failed attempts) | api | SOC 2 CC7.2 | Auth events logged immutably |
| 1.6.8 | Audit log all admin actions (user creation, enrollment, payment) | api | SOC 2 CC7.2 | Admin actions traceable |
| 1.6.9 | Set up uptime monitoring (external) | infra | SLO | Uptime monitor checks every 1 min |

#### 4.7 CI/CD & Deployment

| # | Task | Repo | Standard | Verification |
|---|------|------|----------|-------------|
| 1.7.1 | Protect production branch (require PR, CI green, approval) | all | SOC 2 CC8.1 | Branch protection rules verified |
| 1.7.2 | Implement migration-aware deploy gate (migrations run before app boot) | infra | 12-Factor XII | Deploy test: migration failure halts deploy |
| 1.7.3 | Implement progressive rollout (canary: 10% → 50% → 100%) | infra | SOC 2 CC8.1 | Canary deploy tested; rollback on error |
| 1.7.4 | Automate rollback on SLO breach | infra | SOC 2 CC8.1 | Auto-rollback tested |
| 1.7.5 | Three-environment isolation (dev, staging, production) | infra | 12-Factor X | Staging action has no production side effect |
| 1.7.6 | Record rollback target (previous image) before each deploy | infra | Reliability | Rollback target logged |
| 1.7.7 | Add feature flags / kill switches | frontend, api | SOC 2 CC8.1 | Feature flag tested; kill switch works |
| 1.7.8 | Document deployment runbook | PMO | Handover | Runbook published |
| 1.7.9 | Add e2e test suite (critical user journeys) | frontend, api | SOC 2 PI1 | Playwright e2e: login → lesson → assessment |
| 1.7.10 | Add contract tests (API ↔ frontend ↔ platform schema) | all | SOC 2 PI1 | Contract tests in CI |

#### 4.8 Performance & Scalability

| # | Task | Repo | Standard | Verification |
|---|------|------|----------|-------------|
| 1.8.1 | Implement caching strategy (CDN for static, Redis for sessions) | infra, frontend | Performance | CDN enabled; cache hit rate > 80% |
| 1.8.2 | Add read replica for Postgres | infra | Performance | Read replica configured; queries routed |
| 1.8.3 | Configure auto-scaling (multi-instance behind ALB) | infra | 12-Factor VIII | Auto-scaling policy; instances scale on load |
| 1.8.4 | Write capacity statement (expected growth, storage, cost) | PMO | Performance | Capacity document published |
| 1.8.5 | Verify accessibility baseline (WCAG 2.1 AA) | frontend | Legal | Axe.js scan; no critical violations |
| 1.8.6 | Add rate limiting at edge (Caddy/CloudFront) | infra | Reliability | Edge rate limits configured |

### Priority 3: Compliance & Privacy

These are the legal and regulatory requirements for an EdTech + AI platform handling student data.

#### 4.9 Privacy & Compliance

| # | Task | Repo | Standard | Verification |
|---|------|------|----------|-------------|
| 1.9.1 | Create personal-data inventory (what data, where stored, who can access) | PMO | GDPR Art. 30 | Data inventory document |
| 1.9.2 | Implement data export path (user can download all their data) | api, platform | GDPR Art. 15 | Export API tested |
| 1.9.3 | Implement data deletion path (user can request deletion) | api, platform | GDPR Art. 17 | Deletion API tested; cascading deletes |
| 1.9.4 | Document data retention policy (what's kept, for how long, when deleted) | PMO | GDPR Art. 5 | Retention policy published |
| 1.9.5 | Create subprocessor list (Supabase, Razorpay, OpenAI/Bedrock, AWS) | PMO | GDPR Art. 28 | Subprocessor list published |
| 1.9.6 | Sign DPA with model providers (OpenAI/Bedrock) confirming zero-training | PMO | SOC 2 C1 | Signed DPA on file |
| 1.9.7 | Create privacy policy and terms of service | PMO | GDPR Art. 13 | Legal review; published |
| 1.9.8 | Implement cookie consent controls | frontend | GDPR Art. 13 | Consent UI; opt-in for tracking |
| 1.9.9 | Map platform to India DPDP Act requirements | PMO | DPDP Act 2023 | DPDP compliance matrix |
| 1.9.10 | Create SOC 2-style controls checklist | PMO | SOC 2 | Controls mapped to owners + evidence |
| 1.9.11 | Document incident response plan (breach notification timeline) | PMO | GDPR Art. 33 | IR plan; 72h notification commitment |
| 1.9.12 | Create data residency documentation (where data is stored) | PMO | GDPR Art. 44 | Data residency document: EU/US/India |

#### 4.10 Payments & Billing

| # | Task | Repo | Standard | Verification |
|---|------|------|----------|-------------|
| 1.10.1 | Verify webhook signature verification (Razorpay) | api | PCI-DSS | Forged webhook rejected in test |
| 1.10.2 | Audit billing event lifecycle (payment → enrollment → entitlement → certificate) | api, platform | Processing Integrity | End-to-end billing test |
| 1.10.3 | Scope PCI-DSS applicability (Razorpay handles card data; platform must not store card data) | PMO | PCI-DSS | PCI scope document: platform is SAQ-A |
| 1.10.4 | Add idempotency keys for payment webhooks | api | Reliability | Duplicate webhook does not create duplicate enrollment |
| 1.10.5 | Implement server-side entitlement verification (not frontend-only) | api | Processing Integrity | Bypass frontend → API still enforces access |

#### 4.11 AI Engineering Controls

| # | Task | Repo | Standard | Verification |
|---|------|------|----------|-------------|
| 1.11.1 | Fix RAGAS quality gate (28/30 failing → target >80% pass) | tutor | ISO 42001 | RAGAS suite passes with threshold |
| 1.11.2 | Implement prompt-injection defense (input sanitization, output validation) | tutor | OWASP AI | Injection test cases pass |
| 1.11.3 | Version control all prompt templates and model configs | tutor | SOC 2 PI4 | Prompt templates in Git with versioning |
| 1.11.4 | Log every model call (prompt hash, response hash, user, timestamp, cost) | tutor, api | SOC 2 CC7.2 | Model call audit log populated |
| 1.11.5 | Implement per-user token quotas and daily spend caps | tutor, api | Cost control | Quota exceeded → graceful rejection |
| 1.11.6 | Implement model fallback chain (primary → secondary → static) | tutor | Reliability | Fallback tested when primary fails |
| 1.11.7 | Add bias/fairness evaluation to RAGAS suite | tutor | NIST AI RMF | Bias metrics reported |
| 1.11.8 | Implement model drift monitoring (accuracy tracking over time) | tutor | ISO 42001 | Drift alert triggered on degradation |
| 1.11.9 | Document AI system inventory (what models, what data, what decisions) | PMO | ISO 42001 | AI inventory document |
| 1.11.10 | Implement AI disclosure to users (tutor is AI-generated) | frontend | AI transparency | Disclosure visible in tutor UI |

### Priority 4: Code Health & Handover

These are the engineering hygiene items that make the platform maintainable and handoff-able.

#### 4.12 Code Health

| # | Task | Repo | Standard | Verification |
|---|------|------|----------|-------------|
| 1.12.1 | Fix pnpm gate for API and tutor test suites (`pnpm approve-builds`) | api, tutor | CI | Tests run in CI without manual approval |
| 1.12.2 | Add contract tests (API ↔ frontend ↔ platform schema) | all | SOC 2 PI1 | Contract tests in CI; blocks on mismatch |
| 1.12.3 | Add e2e test suite (Playwright: login → lesson → assessment → certificate) | frontend, api | SOC 2 PI1 | E2e suite in CI; blocks on failure |
| 1.12.4 | Add critical-path smoke tests (health, auth, dashboard, lesson, payment) | all | Reliability | Smoke tests in CI; < 5 min runtime |
| 1.12.5 | Generate SBOM for all repos | all | OWASP A06 | SBOM in each release |
| 1.12.6 | Audit open-source licenses | all | Legal | License audit; no GPL in proprietary code |
| 1.12.7 | Set code coverage threshold (> 70% for critical paths) | all | Quality | Coverage gate in CI |

#### 4.13 Handover & Operations

| # | Task | Repo | Standard | Verification |
|---|------|------|----------|-------------|
| 1.13.1 | Write production readiness report | PMO | Handover | PRR document published |
| 1.13.2 | Create architecture diagram (frontend → API → platform → tutor → Supabase → LLM) | PMO | Handover | Diagram published |
| 1.13.3 | Write operating runbooks (deploy, rollback, migrate, debug) | PMO | Handover | Runbooks published |
| 1.13.4 | Write incident response plan (roles, escalation, comms, vendor contacts) | PMO | SOC 2 CC7.3 | IR plan; tabletop exercise done |
| 1.13.5 | Establish on-call rotation | PMO | SOC 2 | On-call schedule published |
| 1.13.6 | Conduct game day (simulated outage drill) | all | Reliability | Game day report; findings remediated |
| 1.13.7 | Write technical due diligence pack (for enterprise buyers) | PMO | Handover | TD pack published |
| 1.13.8 | Create trust center page (security, privacy, compliance) | PMO | Enterprise | Trust center live |

## 5. Implementation Roadmap

### Phase 1: Foundation (Weeks 1-8)

**Goal:** Pass enterprise security questionnaire baseline.

- Week 1-2: Secrets management (1.2.1–1.2.6), repository history scan (1.2.3)
- Week 2-3: SAST + dependency scanning in CI (1.3.1–1.3.2), security headers (1.3.3)
- Week 3-4: MFA enforcement (1.1.1), auth endpoint rate limiting (1.1.6), session revocation (1.1.3)
- Week 4-5: Audit all endpoints for auth bypass (1.1.4), object-level permission tests (1.1.5)
- Week 5-6: Backup + restore test (1.4.4), RPO/RTO documentation (1.4.5), encryption at rest (1.4.1)
- Week 6-7: Structured logging (1.6.1–1.6.2), metrics collection (1.6.3), alerting (1.6.5)
- Week 7-8: SLO definition (1.5.1), health endpoints (1.5.7), production branch protection (1.7.1)

**Exit criteria:** No secrets in repo. SAST + dependency scan in CI. MFA on admin. Backup tested. Structured logs + alerts live. SLOs defined.

### Phase 2: Reliability & Observability (Weeks 9-16)

**Goal:** Meet SLA commitments; full observability.

- Week 9-10: Circuit breakers (1.5.2), retry/backoff (1.5.3), dead-letter queue (1.5.4)
- Week 10-11: Graceful degradation (1.5.5), load testing (1.5.6)
- Week 11-12: OpenTelemetry tracing (1.6.4), SLO dashboard (1.6.6)
- Week 12-13: Auth event logging (1.6.7), admin action audit (1.6.8), uptime monitoring (1.6.9)
- Week 13-14: Migration-aware deploy gate (1.7.2), progressive rollout (1.7.3), auto-rollback (1.7.4)
- Week 14-15: Three-environment isolation (1.7.5), feature flags (1.7.7)
- Week 15-16: E2e test suite (1.7.9), contract tests (1.7.10), caching strategy (1.8.1)

**Exit criteria:** Load test passes. Full traceability. Auto-rollback works. E2e suite in CI. Circuit breakers + DLQ in place.

### Phase 3: Compliance & Privacy (Weeks 17-24)

**Goal:** Legal and regulatory readiness for enterprise EdTech + AI.

- Week 17-18: Personal-data inventory (1.9.1), data export/deletion paths (1.9.2–1.9.3)
- Week 18-19: Data retention policy (1.9.4), subprocessor list (1.9.5), DPA with model providers (1.9.6)
- Week 19-20: Privacy policy + terms (1.9.7), cookie consent (1.9.8), DPDP Act mapping (1.9.9)
- Week 20-21: SOC 2 controls checklist (1.9.10), incident response plan (1.9.11), data residency (1.9.12)
- Week 21-22: Webhook signature verification (1.3.8, 1.10.1), billing event lifecycle (1.10.2), PCI scope (1.10.3)
- Week 22-23: Idempotency keys (1.10.4), server-side entitlement verification (1.10.5)
- Week 23-24: RAGAS quality gate fix (1.11.1), prompt-injection defense (1.11.2), model call audit logging (1.11.4)

**Exit criteria:** GDPR/DPDP compliance documented. DPAs signed. RAGAS passing. Prompt-injection defense in place. Incident response plan documented.

### Phase 4: AI Engineering & Handover (Weeks 25-32)

**Goal:** AI governance complete; handover package ready.

- Week 25-26: Prompt template versioning (1.11.3), per-user token quotas (1.11.5), model fallback chain (1.11.6)
- Week 26-27: Bias/fairness evaluation (1.11.7), model drift monitoring (1.11.8)
- Week 27-28: AI system inventory (1.11.9), AI disclosure to users (1.11.10)
- Week 28-29: Fix pnpm gate for API/tutor tests (1.12.1), critical-path smoke tests (1.12.4)
- Week 29-30: SBOM generation (1.12.5), license audit (1.12.6), code coverage threshold (1.12.7)
- Week 30-31: Production readiness report (1.13.1), architecture diagram (1.13.2), runbooks (1.13.3)
- Week 31-32: Incident response plan (1.13.4), on-call rotation (1.13.5), game day (1.13.6), trust center (1.13.8)

**Exit criteria:** RAGAS passing. AI governance complete. Handover package published. Trust center live. Game day completed.

## 6. Cost Estimate (Approximate)

| Category | Items | Est. Cost (USD) | Notes |
|----------|-------|----------------|-------|
| Secrets Manager (AWS) | 6 | ~$3/mo | SSM Parameter Store free at this volume |
| SAST (CodeQL/Semgrep) | 1 | Free (GitHub) | GitHub Advanced Security |
| Dependency scanning (Snyk/Trivy) | 2 | $0 (Trivy) / paid | Trivy is open-source |
| Load testing (k6) | 1 | Free | Open-source |
| Observability (CloudWatch) | 4 | ~$30-50/mo | CloudWatch logs + metrics |
| OpenTelemetry | 2 | Free | Open-source |
| Monitoring (uptime) | 1 | ~$10-20/mo | UptimeRobot or similar |
| Pen test | 1 | $5,000-15,000 | One-time external |
| SOC 2 Type II audit | 1 | $30,000-75,000 | Annual; after controls in place |
| Legal (privacy policy, DPA review) | 3 | $3,000-8,000 | One-time + annual review |
| Multi-instance EC2 | 1 | ~$158-316/mo | 2 instances instead of 1 |
| Read replica (Supabase) | 1 | ~$25-75/mo | Depends on Supabase plan |
| Total Year 1 | — | ~$40,000-100,000 | Excludes engineering time |

## 7. What We Have vs What We Need

| Capability | Have Today | Need for Enterprise | Gap |
|------------|------------|-------------------|-----|
| Auth | JWT + Supabase Auth + RLS + SQL roles | + MFA + SSO + session revocation | MFA, SSO |
| Secrets | Build args (Docker) | Secrets manager + rotation + scan | Full secrets program |
| Security | Input validation, CORS, Caddy | + SAST + dep scan + pen test + ASVS | Security program |
| Data | 105 migrations, 42 tables, RLS, audit substrate | + backup test + RPO/RTO + encryption at rest + read replica | Backup, DR |
| Reliability | Health endpoint | + SLOs + circuit breakers + retry + DLQ + graceful degradation | Full reliability stack |
| Observability | Basic logging | + structured logs + metrics + traces + alerting + SLO dashboards | Full observability |
| CI/CD | GitHub Actions, Docker compose | + branch protection + migration gate + canary + auto-rollback + e2e | Production CI/CD |
| Performance | Works on single instance | + load test + caching + CDN + auto-scaling + read replica | Scalability |
| Compliance | Consent tracking | + GDPR + DPDP + data inventory + retention + DPA + incident response | Compliance program |
| AI | Scope-out classifier, RAGAS, 6 styles | + RAGAS passing + injection defense + cost quotas + model logging + bias testing | AI governance |
| Handover | Build packets, PMO registers | + PRR + architecture diagram + runbooks + IR plan + on-call + trust center | Operations package |

## 8. How This Will Be Tracked

This plan will be tracked as a living document in the PMO folder. Each task will be:

1. **Assigned** to a repo and owner
2. **Built** as a build packet (following the existing build packet convention)
3. **Verified** by an audit (following the audit packet standard)
4. **Registered** in the Master Index and Execution Register

The plan will be reviewed biweekly. Task status will be updated in the CHANGELOG.

---

## CHANGELOG

| Version | Date | Change | Author |
|---------|------|--------|--------|
| v1.0 | 2026-11-07 | Initial plan. 87 tasks across 13 enterprise areas. Four-phase roadmap (32 weeks). Covers SOC 2, OWASP ASVS, 12-Factor App, GDPR/DPDP, ISO 42001, NIST AI RMF. Current state assessment maps every area to exact code state. Cost estimate included. | masterpod (Strategy & Capital) |
