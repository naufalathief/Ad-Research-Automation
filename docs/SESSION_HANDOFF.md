# Session Handoff

This is the compact continuity record for ChatGPT and coding agents.

## Resume procedure
1. Read AGENTS.md, PROJECT_CONTEXT.md, DECISIONS.md, ARCHITECTURE.md, ROADMAP.md, and this file.
2. Inspect current branch, latest commit, tree, working tree, relevant code, and tests.
3. Compare actual implementation with this record.
4. If docs and code disagree, trust code/tests for implementation facts and update docs.
5. Report verified state and the next smallest task before editing.

## Project snapshot
- Repository: https://github.com/naufalathief/Ad-Research-Automation
- Product: internal AI-powered Meta Ad Library research and copywriting intelligence tool.
- Mode: single-user internal MVP; no SaaS features now.
- Geography: global ambition, source-dependent actual coverage.
- Inputs: keyword/niche and advertiser/Page.
- Modes: individual ad and bulk/market analysis.
- Priority: copywriting, while covering market, audience, psychology, creative/offer, and competitor intelligence.
- AI candidates: Gemini API and Groq API free tiers; provider-neutral abstraction required.
- Outputs: dashboard, PDF, XLSX, JSON.
- Phase: planning/foundation.
- Current sprint: Sprint 01 — Foundation.

## Verified implementation at documentation baseline
Only the initial README was inspected before this documentation was added. No application code, dependencies, tests, or running endpoint have been verified. Do not assume any feature is implemented.

## Next task
Inspect the repository tree and implement the smallest runnable Sprint 01 foundation: Python project configuration, FastAPI app, settings, health endpoint, test, safe environment template, and setup instructions. The app must start without AI provider keys. Do not add PostgreSQL/Redis/pgvector until their sprint requires them.

## Work log
### Documentation baseline
- Added persistent project instructions, product context, architecture, decisions, roadmap, and handoff.
- This documentation commit does not implement application features.
- Tests: not applicable; documentation-only change.
- Next: inspect repository and implement Sprint 01.

## Update after each meaningful session
Record date/time and timezone, sprint/task, files changed, decisions, commands and exact test outcomes, blockers, current branch/commit if known, and one precise next action. Never say "done" without evidence.