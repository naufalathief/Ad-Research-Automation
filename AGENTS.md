# AI Agent Instructions

This is the entry point for ChatGPT and coding agents continuing this repository across sessions.

## Mandatory reading
Before changing code, read:
1. This file.
2. docs/PROJECT_CONTEXT.md
3. docs/DECISIONS.md
4. docs/ARCHITECTURE.md
5. docs/ROADMAP.md
6. docs/SESSION_HANDOFF.md

Then inspect the actual repository tree, current branch, latest commit, relevant code, tests, and working tree. Do not rely only on chat history or documentation.

## Project rules
- Continue the existing project. Do not redesign the architecture or expand scope without evidence and owner approval.
- MVP is a single-user internal research tool. Do not build SaaS authentication, multi-tenancy, subscription, billing, or customer administration.
- Preserve global research intent, keyword/niche and advertiser/Page inputs, individual and bulk analysis, and copywriting as the primary intelligence focus.
- Prefer small, testable changes. Complete the current sprint deliverable before unrelated work.
- Never claim a feature is implemented unless code and tests support that claim.
- Do not invent API capabilities, fields, country coverage, pricing, model names, or rate limits. Verify current official documentation before implementation.
- Use official APIs, authorized data providers, and permitted user-supplied imports. Do not implement prohibited scraping, access-control bypass, or rate-limit evasion.
- Keep raw source data, normalized records, AI analysis, evidence, and aggregated insights logically separate.
- Distinguish observed facts, inferences, and hypotheses. Never infer sales, ROAS, conversion, revenue, or profitability from ad copy or ad duration alone.
- Validate AI responses against explicit schemas. Handle malformed output, timeouts, rate limits, and provider fallback deliberately.
- Keep AI providers behind a vendor-neutral adapter. Domain logic must not depend on vendor SDKs.
- Keep secrets out of source control, logs, fixtures, examples, and documentation. Use environment variables and placeholder-only environment templates.
- Add/update tests for behavior changes. Run relevant tests, lint, formatting, and type checks when configured.
- Avoid unnecessary dependencies and premature infrastructure. Add pgvector, Redis, workers, and object storage only when justified by the active task.
- Do not silently change accepted decisions, public interfaces, or schemas. Document migration and compatibility impact.

## Session workflow
At the beginning of a resumed session, briefly report:
- current branch and latest commit;
- verified implementation state;
- current sprint and acceptance criteria;
- blockers or documentation/code discrepancies.

Then identify one precise next task.

For implementation:
1. Inspect before editing.
2. State the intended change briefly.
3. Make the smallest coherent patch.
4. Run relevant validation.
5. Report exact changed files and actual test outcomes.
6. Update ROADMAP.md and SESSION_HANDOFF.md whenever progress, decisions, or next steps change.
7. Commit/push only when requested or explicitly authorized. Never claim a commit or push without confirmation.

## Source-of-truth precedence
1. Actual code, tests, migrations, and Git history for implementation facts.
2. DECISIONS.md for accepted decisions.
3. PROJECT_CONTEXT.md and ARCHITECTURE.md for requirements/design.
4. ROADMAP.md and SESSION_HANDOFF.md for progress.
5. Chat history as supplemental context.

If a conflict cannot be resolved safely, ask the owner rather than guessing.

## Public repository safety
This repository is public. Never add real credentials, private customer/ad exports, personal data, or provider secrets. Use synthetic examples only.