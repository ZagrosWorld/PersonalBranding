---
tags: [ai-engineer, eval-platforms, observability, tracing, healthcare-ai, compound-engineering, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 57
parent: Security, Privacy & Governance
videos: 11
notebook: 8a222723-11eb-4707-87eb-ff7a181ab48e
updated: 2026-11-04
---

# Eval Platforms & Agent o11y

## TL;DR
- **Two pillars of agent quality:** evals (pre-production confidence) and observability (confidence in production).
- **The "evals iceberg":** spreadsheets and for-loops give way to datasets, scorers and debugging layers.
- **Agent traces break warehouses:** hundreds of MB of semi-structured JSON; Braintrust forked **Tantivy** for fast full-text trace filtering.
- **Agents are non-deterministic and deeply nested**, unlike traditional control flows; combine online scoring with human annotation for unknown unknowns.
- **Healthcare: deterministic code above the model** every turn (911 routing, identity). "Don't policy what you can architect; don't prompt what you can code; don't gate what you can monitor" (Hinge Health).
- **Compound engineering:** plan → AI executes → review → write solution docs into the repo so future prompts inherit them.
- **Ownership:** agents need cross-functional teams, not just data scientists.
- 4 of 11 talks uncovered.

## Key ideas

### 1. Traces and spans
Traces capture full workflows; spans capture steps. Related: [[Agent Observability]].

### 2. Search over traces
Full-text indexing over massive JSON feeds coding agents for automated fixes.

### 3. Deterministic guardrails
Irreversible high-stakes decisions belong in code. Related: [[Guardrails & Compliance]].

### 4. Compounding knowledge
Solution documents make systems more token-efficient over time. Related: [[Self-Improving Agents]].

### 5. The trust problem
Confident, plausible, wrong answers (e.g., fake revenue) are the elder sibling of hallucination. Related: [[Verifiable AI in Finance & Biology]].

```mermaid
flowchart LR
  DEV[Plan: human] --> EX[AI executes]
  EX --> EVAL[Offline evals: dataset + scorers]
  EVAL --> PROD[Production]
  PROD --> TR[Traces / spans: semi-structured JSON]
  TR --> IDX[Tantivy full-text index]
  IDX --> SC[Online scoring + human annotation]
  SC --> DOCS[Solution docs / new eval cases]
  DOCS --> DEV
  GUARD[Deterministic code above the model] --> PROD
```

## Shared themes and disagreements
- **Shared:**
  - Non-determinism demands new tooling for evals and tracing.
  - Deterministic structure (code, rules, harnesses) around probabilistic models.
  - Feedback loops from production back into development.
- **Disagreement: who owns agents.** Data scientists bring rigor, domain experts bring proximity; Hetzel concludes cross-functional.
- **Disagreement: autonomy level.** Compound engineering lets the middle run autonomously; healthcare insists code-level gates come before the model.

## Per-video notes
> Speakers and dates come from the metadata. Gemini spellings: "Phil Hessel" = Phil Hetzel, "Tantivi" = Tantivy, "Sautri" (likely Southbridge), "Rashi Agarwal" = Rashi Agrawal.

### [Why building eval platforms is hard](https://www.youtube.com/watch?v=_fQ7Z_Wfouk)
- **Speaker:** Phil Hetzel (Braintrust) · **Date:** 2026-04-28
- Match inferred (Gemini §5, "Phil Hessel / Hussein").
- Two pillars: evals and observability.
- Evals iceberg: from spreadsheets to datasets, scorers, debugging.
- Traces of hundreds of MB of JSON break traditional warehouses.
- Custom Tantivy-based indexing feeds traces back to coding agents.
- **Keywords:** evals iceberg, trace storage

### [Does GenAI "belong" to data scientists?](https://www.youtube.com/watch?v=NKwIX3CiRgU)
- **Speaker:** Phil Hetzel (Braintrust) · **Date:** 2026-05-25
- GenAI changes behavior via context and prompts, not training pipelines.
- Data scientists bring testing rigor and risk awareness; domain experts are closer to the problem.
- Conclusion: cross-functional teams.
- **Keywords:** team ownership, context engineering

### [The maturity phases of running evals](https://www.youtube.com/watch?v=FB-MLPhL9Ms)
- **Speaker:** Phil Hetzel (Braintrust) · **Date:** 2026-05-27
- Not covered in Gemini's answer (title only).

### [How agent o11y differs from traditional o11y](https://www.youtube.com/watch?v=XBaznoTRDFI)
- **Speaker:** Phil Hetzel (Braintrust) · **Date:** 2026-05-28
- Traditional observability tracks deterministic flows; agents are variable and nested.
- Traces = full workflows; spans = steps.
- Forked Tantivy for full-text filtering over trace logs.
- Online scoring plus human annotation for unknown unknowns.
- **Keywords:** traces, spans, Tantivy

### [Design Patterns for AI Trust: Juries, Libraries, and Agent Tiers](https://www.youtube.com/watch?v=YZQsWVeN3rE)
- **Speaker:** Alex Bauer (Upside.tech) · **Date:** 2026-07-10
- Match inferred, low confidence (Gemini §4, unnamed).
- The trust problem: confident, plausible, wrong answers (e.g., fake revenue).
- Agents as an infinite supply of valedictorian CS interns.
- Prioritize guardrails and verification loops over prompt incantations.
- **Keywords:** trust problem, verification loops

### [Privacy-Preserving Intelligence](https://www.youtube.com/watch?v=IvE8n-ylFYY)
- **Speaker:** Steve Korshakov (Bee, acq. Amazon) · **Date:** 2026-07-20
- Not covered in Gemini's answer (title only).

### [Guardrails First: Engineering Member-Facing Health AI](https://www.youtube.com/watch?v=YXEqC05WEI0)
- **Speaker:** Rashi Agrawal (Hinge Health) · **Date:** 2026-08-19
- Real failures: dangerous diet advice, under-triaged emergencies.
- PHI protection as an architectural constraint; safety as continuous evaluation.
- Deterministic code above the model each turn (911 routing, intent, identity).
- "Don't policy what you can architect; don't prompt what you can code; don't gate what you can monitor."
- **Keywords:** healthcare AI, PHI, deterministic routing

### [The Era of Compound Engineering](https://www.youtube.com/watch?v=_ehJyfHg1Vk)
- **Speaker:** Kieran Klaassen (Every/Cora) · **Date:** 2026-08-20
- Match inferred (Gemini §1, unattributed; topic matches title).
- Human-AI sandwich: plan, AI executes, review, polish, compound, repeat.
- Solution documents in the repo so future prompts inherit past thinking.
- Compounding is token-efficient over time; make AI workflows boring infrastructure.
- **Keywords:** compound engineering, solution docs

### [GTM Engineering: The Technical Bits](https://www.youtube.com/watch?v=UhCY231d0FQ)
- **Speaker:** Everett Berry (Clay) · **Date:** 2026-08-26
- Not covered in Gemini's answer (title only).

### [Why Building an Eval Platform Is Harder Than It Looks](https://www.youtube.com/watch?v=mUQoVz7THu0)
- **Speaker:** Braintrust · **Date:** 2026-10-06
- Not covered in Gemini's answer (title only). Gemini's §5 may draw on this talk or Hetzel's April version; it is mapped to the latter.

### [Just-in-Time Ontologies: What Cheap Intelligence Means for Data](https://www.youtube.com/watch?v=Fa3hQVIKShw)
- **Speaker:** Hrishi Olickel (Southbridge AI) · **Date:** 2026-10-12
- Match inferred (Gemini §3, "Sautri").
- Repeatable data pipelines move work off the main thread, from benchmark design to subtitles.
- Workers for quick context vs. "hill climbers/surfers" that self-optimize within safe bounds.
- Needs stable open harnesses, bounded resources, sound method, reliable failure surface.
- **Keywords:** headless data work, hill climbing

## Glossary
| Term | Definition |
|---|---|
| Trace / span | Full agent workflow / one step within it |
| Evals iceberg | Hidden complexity beneath simple eval loops |
| Online scoring | Automated scoring of live production traces |
| PHI | Protected health information |
| Compound engineering | Feeding solved work back as docs so future runs inherit it |
| Tantivy | Rust full-text search library |

## Background and context
- **Tantivy:** its GitHub repo describes it as "a full-text search engine library inspired by Apache Lucene and written in Rust" ([GitHub](https://github.com/quickwit-oss/tantivy)).

## References
- Videos linked above (11).
- https://github.com/quickwit-oss/tantivy
- Gemini notebook `8a222723-11eb-4707-87eb-ff7a181ab48e` (Nabat account)
- Index: [[README]]
