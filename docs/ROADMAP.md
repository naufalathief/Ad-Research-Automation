# MVP Roadmap and Progress

Update statuses only after inspecting code and running relevant validation. Documentation alone does not prove implementation.

## Overall status
- Phase: Planning / foundation.
- Current sprint: Sprint 01 — Foundation.
- Implementation: Not yet verified beyond the initial README at documentation-baseline time.
- Next: inspect repository tree and establish the minimal runnable foundation.

## Sprint 01 — Foundation
Goal: create a maintainable, runnable application skeleton.
- Python project metadata and dependency management.
- Minimal FastAPI application and health endpoint.
- Central settings/configuration.
- Placeholder-only .env.example; ignore real .env.
- Basic logging and test setup.
- Health endpoint test and accurate setup documentation.

Acceptance: documented local setup works; app starts without provider keys; health endpoint succeeds; tests pass; no secrets committed; no unnecessary infrastructure.

Status: Not started / verify against repository.

## Sprint 02 — Data model and persistence
Goal: persist research projects and normalized ads.
- PostgreSQL and migration tooling.
- Core entities for projects, sources, advertisers, ads, creatives, and jobs as required.
- Provenance, retrieval timestamps, missing-field tracking.
- Source-scoped deduplication and tests.

Acceptance: reproducible migrations; provenance retained; external IDs source-scoped; repeat imports do not create unintended duplicates.

## Sprint 03 — Acquisition vertical slice
Goal: ingest a small legitimate dataset end-to-end.
- CSV/JSON import first.
- Adapter contract and capability reporting.
- Meta official API adapter only after eligibility, current fields, permissions, and coverage are verified.
- Authorized provider adapter only after terms, coverage, and cost review.

Acceptance: import, validate, normalize, deduplicate, persist, and query a sample dataset with provenance. Unsupported capabilities are explicit.

## Sprint 04 — Individual ad analysis
Goal: produce evidence-backed analysis for one ad.
- AI provider abstraction.
- Gemini and/or Groq adapter based on current free-tier capability.
- Versioned prompts and Pydantic schema.
- Copywriting, market, audience, persuasion, and creative/offer analysis where evidence permits.
- Timeout, rate-limit, malformed-output, and retry handling.

Acceptance: strict schema validation; observed/inferred/hypothesis labels; evidence and limitations persisted; provider/model/prompt/schema versions recorded; missing data not fabricated.

## Sprint 05 — Bulk analysis and market patterns
Goal: analyze a bounded dataset.
- Batch orchestration and bounded concurrency.
- Retry/resume behavior.
- Taxonomy/frequency summaries.
- Embeddings/clustering if useful and affordable.
- Representative evidence and sample/coverage reporting.

Acceptance: failed items can be retried safely; aggregates show sample size and filters; frequency is not described as effectiveness.

## Sprint 06 — Advertiser comparison and reports
Goal: deliver usable research outputs.
- Advertiser comparison.
- Market/copywriting opportunity reports.
- Internal UI.
- JSON, XLSX, PDF export.
- End-to-end tests and user documentation.

Acceptance: keyword and advertiser research, individual inspection, dataset comparison, and reproducible reports with source/methodology/coverage caveats.

## Sprint discipline
Work sequentially unless dependencies are independent. Do not build SaaS features during MVP. Avoid complex infrastructure before need is proven. Record exact validation commands and outcomes in the session handoff.