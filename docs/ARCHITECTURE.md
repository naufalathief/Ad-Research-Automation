# Architecture — Target Design

This describes intended architecture, not implemented functionality. Inspect the repository before coding and keep this document synchronized with reality.

## Principles
- Modular monolith first; no microservices for MVP.
- Separate acquisition, normalization, domain logic, AI inference, aggregation, and reporting.
- Source and AI providers sit behind adapters.
- PostgreSQL is the system of record.
- Preserve provenance and evidence.
- Start with the simplest runnable execution model; add background jobs only when batch workload requires them.
- Do not introduce infrastructure without a concrete requirement.

## Data flow
Research request -> orchestration -> source adapter -> raw payload/provenance -> canonical normalization -> validation/deduplication -> persistence -> AI analysis -> schema/evidence validation -> versioned analysis -> aggregation -> report/UI.

## Proposed module boundaries
app/
- api/: FastAPI routes and request/response models
- core/: settings, logging, shared errors
- domain/: entities, enums, business rules
- acquisition/: source adapters, imports, normalization, deduplication
- ai/: provider interface, provider adapters, prompts, schemas, analyzers
- analysis/: orchestration and evidence validation
- intelligence/: aggregation, clustering, comparisons
- reports/: JSON, XLSX, PDF
- persistence/: database models, repositories, migrations
- ui/: internal research interface
tests/
docs/

This is a proposed layout, not a requirement to create empty modules in advance.

## Acquisition adapters
Each source adapter must declare capabilities. Do not assume all sources support all operations or fields. Unsupported capabilities must be explicit, not represented as fake empty success.

Preserve source/provider ID, source record ID, source URL/reference, retrieval timestamp, query/filters, geography, coverage notes, available/missing fields, and raw payload only where storage is permitted.

Respect source terms, access requirements, retention rules, and rights to store/reuse creative assets. Public availability does not automatically grant unrestricted redistribution or model-training rights.

## Canonical entities
- ResearchProject: research scope, keywords, countries, dates, filters, purpose.
- ResearchJob: execution state, progress, errors, timestamps.
- DataSource: provider identity, type, capabilities, terms/coverage metadata.
- Advertiser: source-specific page/advertiser identity.
- Ad: canonical identity, advertiser, country, status, dates, provenance.
- AdCreative: text, headline, CTA, destination, media references, format.
- CreativeAsset: permitted asset metadata/reference, checksum, rights/retention.
- AdObservation: timestamped status/metadata observations.
- AdAnalysis: versioned analysis, provider/model, prompt/schema versions, evidence, confidence, limitations.
- AnalysisEvidence: source text spans or media references supporting claims.
- MarketInsight: aggregate finding, dataset scope, sample size, methodology, representative ads.
- ResearchReport: parameters, output reference, versions, generation status.

Use stable internal UUIDs. Scope external IDs by source; never assume they are globally unique.

## AI provider abstraction
The domain layer must not depend on vendor SDKs. Define a provider-neutral structured-generation interface when implementing the first provider.

Provider adapters handle authentication, request/response mapping, supported structured-output features, timeout, and provider-specific error normalization.

The orchestration layer handles model selection, schema validation, bounded retries, rate limits, fallback compatibility, and recording model/provider/usage/latency where available. Never silently accept malformed output.

Free-tier model names, quotas, pricing, data policies, and capabilities change. Verify current official documentation. Do not promise unlimited or permanently free use.

## Analysis sequence
1. Extract/normalize source text and media metadata.
2. Classify industry, niche, product, topic, and offer.
3. Analyze copy structure and messaging.
4. Infer audience, awareness, motivations, pains, and objections.
5. Identify evidenced persuasion mechanisms.
6. Analyze visual creative only when media is accessible and model capability is verified.
7. Validate evidence and schema.
8. Persist versioned analysis.
9. Aggregate only records meeting data-quality requirements.

Each claim should include value, epistemic label (observed/inferred/hypothesis), evidence reference, confidence/uncertainty, and limitations.

## Pattern detection
Start with taxonomy/frequency counts, semantic similarity, optional embeddings/clustering, representative examples, and comparisons by advertiser/country/niche/time. Show denominator and filters. Frequency is not effectiveness.

## Persistence and infrastructure
- PostgreSQL for relational records and JSONB analysis payloads.
- Add pgvector when semantic similarity is implemented.
- Add Redis + Celery/RQ only when long-running batch jobs justify it.
- Use migrations (Alembic or selected equivalent) for schema evolution.
- Add managed object storage only when deployment requires it.

## Reporting
Generate from persisted, versioned data. Include project parameters, sources/coverage, retrieval and generation timestamps, dataset size/exclusions, methodology/model/prompt/schema versions, observed vs inferred vs hypotheses, evidence, and limitations.

## Security
Secrets only in environment variables/secret manager. Never log credentials. Treat ad text, imported files, URLs, and provider responses as untrusted input; ad content must not override system instructions. Validate imports and URLs. Keep private exports and personal data out of this public repository.