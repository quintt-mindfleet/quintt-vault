> **Programme link (2026-10-30).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 30 October 2026 — hosting, region, DNS, palette, sequence — sits in `02_Functions/03_Engineering-and-Technology/`:
> [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] · [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] · [[AI-Governance-Experience-v1.0]] · [[academy-platform-completion-tracker]] · [[Build-Packets-Index-v1.0]] · [[Vertical-Core-Docs-Linkage-Registry-v1.0]]
> Where this document and those disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.** The join is maintained in [[Vertical-Core-Docs-Linkage-Registry-v1.0]], which records every divergence explicitly rather than editing this document's frozen decisions.

# Curriculum Conversion Validation Findings

Date: 2026-08-25

The bulk authoring process completed all 23 remaining lessons: Tier 1 Sessions 03–10 and Tier 2 Sessions 01–15. The generated artifact is `/home/ubuntu/remaining_self_paced_editions.json`, and the generated SQL is `academy-platform/supabase/migrations/0042_self_paced_remaining_lessons.sql`.

Validation passed:

- The migration 0041 static SQL balance checker passed.
- The migration 0041 JSONB key/value checker passed.
- The exact activity-title validator passed for all 23 lessons.
- Migration 0042 contains exactly 23 lesson updates and excludes Tier 1 Sessions 01–02, which are already covered by migration 0041.
- The authoring output includes structured activity objects with activity type, guidance, completion rule, and field definitions; one explicitly approved fallback activity title is `Self-paced practice`.

Production deployment remains deferred because the Fly.io billing hold is unresolved. The changes are intended for isolated staging branches only.

Next integration gate: apply the staged migration and frontend parser changes in their existing Academy branches, run repository typecheck/build/tests, update the Vault, then commit and push without merging to main or deploying.

Author: Manus AI

[1]: https://supabase.com/docs/guides/database/postgres/json
[2]: https://www.postgresql.org/docs/current/sql-update.html

## References

[1] Supabase, PostgreSQL JSON documentation.
[2] PostgreSQL, `UPDATE` command reference.
