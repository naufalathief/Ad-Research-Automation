# Decision Log

Accepted decisions persist across sessions. Change them only with owner approval or a documented proposal accepted by the owner.

## Accepted

### D-001 — Internal tool first
Status: Accepted. Build a single-user internal research tool. No SaaS user management, multi-tenancy, subscriptions, billing, or customer administration in MVP. Keep modular boundaries for possible future evolution.

### D-002 — Global research ambition with source-dependent coverage
Status: Accepted. Target global research, but expose actual coverage by source, country, category, and date. Do not imply universal Meta commercial-ad coverage. Use official/authorized sources and permitted imports; no prohibited scraping or access-control bypass.

### D-003 — Two research entry points
Status: Accepted. Support keyword/niche and advertiser/Page research. Both feed the same canonical data and analysis pipeline.

### D-004 — Individual and bulk analysis
Status: Accepted. Individual ad analysis is the reusable unit; bulk/market aggregation operates on persisted analyses and a defined dataset.

### D-005 — Copywriting is the primary intelligence value
Status: Accepted. Cover market, audience/behavior, copywriting, persuasion, creative/offer, and competitor intelligence. Copy analysis emphasizes hook, angle, framework, problem, agitation, solution, proof, offer, value proposition, and CTA where evidence exists.

### D-006 — Prefer free-tier AI providers initially
Status: Accepted. Gemini API and Groq API are initial candidates; maintain a provider-neutral interface. Ollama may be evaluated for local inference. Recheck official model availability, quotas, pricing, privacy/data policy, and feature support. No promise of unlimited free use.

### D-007 — Structured evidence-backed reports
Status: Accepted. Intended outputs: dashboard, PDF, XLSX, JSON. Persist structured analysis, provenance, evidence, uncertainty, and version metadata before generating reports.

### D-008 — Evidence labels
Status: Accepted. Distinguish observed facts, inferences, and hypotheses. Do not claim sales, ROAS, conversion, or profitability without a legitimate source.

## Proposed technical defaults — not yet locked by implementation
- Python 3.12+ and FastAPI.
- PostgreSQL; pgvector when embedding search is implemented.
- Streamlit candidate for first internal UI.
- Redis/background workers only when batch workloads require them.
- Modular monolith.
- Pydantic schemas for structured AI outputs.

## Decision-change protocol
For material changes: state the current decision and why it no longer fits; present evidence and alternatives; explain migration/compatibility impact; obtain owner approval; record the accepted change and consequences here.