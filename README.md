# Ad Research Automation

AI-powered Meta Ad Library research and copywriting intelligence automation.

**Status:** Sprint 01 — Foundation in progress. A minimal FastAPI application, configuration, health endpoint, and initial test have been added. Test execution has not yet been verified in a local environment.

## Product goal
Turn legally accessible advertising data into structured intelligence about markets, advertisers, audiences, creative approaches, offers, and copywriting. The system should help answer:
- What products, topics, problems, and offers are advertisers communicating?
- What hooks, angles, copy structures, and CTAs appear in ads?
- What audience motivations and objections are suggested by the messaging?
- Which patterns recur across advertisers and niches?
- What alternative copywriting opportunities can be tested?

The system must separate observed evidence, AI inference, and hypotheses. Ad presence or longevity is not proof of profitability or conversions.

## MVP decisions
- Internal single-user research tool; no SaaS accounts, multi-tenancy, subscription, or billing.
- Global research ambition, subject to real source coverage and data rights.
- Keyword/niche search and advertiser/Page research.
- Individual ad deep analysis and bulk/market analysis.
- All intelligence dimensions, with copywriting as the primary focus.
- Start with free-tier AI candidates (Gemini API and Groq API); provider integrations remain replaceable.
- Intended outputs: dashboard, PDF, XLSX, and JSON.

## Quick start

Requirements: Python 3.12 or newer.

```bash
git clone https://github.com/naufalathief/Ad-Research-Automation.git
cd Ad-Research-Automation

python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

python -m pip install --upgrade pip
python -m pip install -e ".[dev]"

# Optional: create local environment configuration
# Windows PowerShell: Copy-Item .env.example .env
# macOS/Linux: cp .env.example .env

uvicorn app.main:app --reload
```

Open:
- Health check: http://127.0.0.1:8000/health
- Interactive API docs: http://127.0.0.1:8000/docs

Run tests:

```bash
pytest
```

The application does not require AI API keys or a database at this stage.

## Read these documents first
1. [AGENTS.md](AGENTS.md) — persistent instructions for AI coding agents.
2. [Project Context](docs/PROJECT_CONTEXT.md) — product scope and requirements.
3. [Architecture](docs/ARCHITECTURE.md) — intended technical design and data flow.
4. [Decision Log](docs/DECISIONS.md) — accepted decisions and constraints.
5. [Roadmap](docs/ROADMAP.md) — sprint scope and acceptance criteria.
6. [Session Handoff](docs/SESSION_HANDOFF.md) — how to resume work accurately.

## Non-negotiable principles
- Do not assume Meta's official Ad Library API covers commercial ads in every country. Verify current official documentation, eligibility, permissions, and fields.
- Do not build unauthorized scraping, access-control bypass, or rate-limit evasion.
- Use official APIs, authorized providers, and permitted user imports.
- Preserve source provenance and retrieval timestamps.
- Never fabricate missing ad fields, demographics, engagement, conversions, revenue, or performance.
- Preserve evidence for material AI conclusions.
- Validate structured AI output against schemas.
- Keep secrets out of source control. Use environment variables and placeholder-only examples.
- Build and test the smallest useful vertical slice before adding complexity.

## Planned technology direction
Python 3.12+, FastAPI, PostgreSQL, and pgvector when semantic search is implemented. Streamlit is the current candidate for the internal UI. Add Redis/background jobs only when batch workloads require them. These are design choices, not implemented dependencies.

## Development status
See [docs/ROADMAP.md](docs/ROADMAP.md) and [docs/SESSION_HANDOFF.md](docs/SESSION_HANDOFF.md). Update both whenever implementation state or next steps change.

## Security
This is a public repository. Never commit API keys, tokens, passwords, private research exports, or personal data. Review changes before committing.

## License
A license has not yet been added. Do not assume MIT licensing until a LICENSE file exists and the owner confirms it.