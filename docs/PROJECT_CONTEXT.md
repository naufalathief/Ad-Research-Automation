# Project Context

## Product definition
Name: Ad Research Automation  
Repository: naufalathief/Ad-Research-Automation  
Type: Internal AI-assisted advertising research tool  
Domain: Meta Ad Library research and copywriting intelligence  
Stage: Planning / foundation

The application ingests advertising information from permitted sources, normalizes it, analyzes it with AI, detects patterns across ads, and produces structured reports. It is a research assistant, not an ad-performance attribution platform.

## Owner-confirmed scope
| Dimension | Decision |
|---|---|
| Usage | Internal single-user tool |
| Future | Keep modularity for possible SaaS evolution; do not build SaaS now |
| Geography | Global ambition; actual coverage depends on source availability and rights |
| Inputs | Keyword/niche and advertiser/Page |
| Analysis | Individual ad and bulk/market analysis |
| Priority | All intelligence dimensions; copywriting is primary |
| AI | Prefer free tiers initially; Gemini API and Groq API are candidates |
| Outputs | Dashboard, PDF, XLSX, JSON |

## Problems to solve
1. Reduce manual work collecting and organizing ads.
2. Explain advertising copy structure and persuasive approach.
3. Identify topics, problems, desires, objections, and language expressed in ads.
4. Classify hooks, angles, frameworks, value propositions, proof, offers, and CTAs.
5. Interpret creative choices when media is actually accessible.
6. Compare messaging and positioning across advertisers.
7. Find recurring patterns and underused angles across a defined dataset.
8. Turn evidence-backed findings into copywriting experiments.

## Intelligence dimensions

### Market and topic
Industry, category, niche, topic, subtopic, product/service type, problem, desired outcome, use case, offer category, and positioning.

### Audience and behavior
Inferred persona, awareness stage, motivations, pains, objections, desired outcomes, customer-language phrases, and behavioral hypotheses. Actual buyer demographics and behavior cannot be known from ad copy alone.

### Copywriting — primary focus
Original primary text, headline, description, CTA, hook, opening strategy, angle, framework (PAS/AIDA/BAB etc. when evidence supports it), problem/agitation/solution, proof, offer, value proposition, differentiation, storytelling, and objection handling.

### Psychology and persuasion
Social proof, authority, scarcity, urgency, curiosity, reciprocity, loss aversion, aspiration, fear, identity, convenience, and other relevant mechanisms. Each classification needs evidence.

### Creative and offer
Image/video/carousel/unknown format, visual hook, subject, scene, text overlay, composition, narrative, offer, price, discount, bonus, guarantee, risk reversal, and landing-page destination when available. A snapshot URL does not guarantee media access.

### Competitive intelligence
Advertiser identity, positioning, repeated themes, angles, offers, creative variations, observed dates/status, comparisons, and differentiation opportunities. Ad longevity or creative count is not proof of performance.

## Research modes
- Individual ad: detailed facts, copy breakdown, audience/psychology inferences, creative/offer analysis, evidence, uncertainty, limitations.
- Advertiser research: ads, message/offer patterns, creative variations, observed time range, positioning.
- Keyword/niche research: ads matching keyword, geography, date, and other supported filters.
- Bulk/market analysis: clusters, frequency distributions, representative examples, differences, opportunities, sample size, and coverage caveats.

## Report types
1. Individual Ad Report.
2. Advertiser/Competitor Report.
3. Market Intelligence Report.
4. Copywriting Intelligence Report.
5. Opportunity Report.

Every report should include query/filter parameters, data sources and coverage, retrieval time, sample size, missing-data notes, methodology/version, evidence, and limitations.

## Evidence policy
Every analytical item should be traceable to evidence where possible:
- observed: directly present in source data/media;
- inferred: interpretation supported by observed evidence;
- hypothesis: plausible idea requiring external validation.

Confidence is model-estimated uncertainty, not a calibrated probability unless explicitly validated. If evidence is missing or ambiguous, use unknown/null rather than inventing a value.

## MVP non-goals
No SaaS accounts, multi-tenancy, billing, subscriptions, ad buying/publishing, unsupported performance claims, prohibited scraping/bypass, proprietary foundation-model training, or complex agent swarm.

## Success criteria
A researcher can create a scoped project, ingest permitted data, inspect provenance, analyze one ad and a batch with validated structured outputs, inspect evidence/uncertainty, compare patterns, and export a reproducible report. Quality and traceability matter more than raw volume.