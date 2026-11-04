---
tags: [ai-engineer, verifiable-ai, finance, biology, insurance, provenance, sharding, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 51
parent: Evals, Observability & Reliability
videos: 6
notebook: 7676b656-839a-4457-a8c1-427b7374e541
updated: 2026-11-04
---

# Verifiable AI in Finance & Biology

## TL;DR
- **Models plan, code computes.** Every regulated-domain talk splits probabilistic reasoning from deterministic execution: math, retrieval and verification go to code and databases.
- **Kepler: "Do not let models invent numbers."** Models cite numbers but never write or calculate them; a post-processing filter strips any number without a source. Tenets: **atomic provenance, scope determinism, derivation chains**.
- **Biology needs verifiable substrates.** LatchBio's **SpatialBench** (146 problems) tests agents on real data workflows; multi-round peer grading by scientists stands in for missing ground truth.
- **Insurance claims are messy data.** Wisedocs built the **MLCR benchmark** with Artificial Analysis across six complexity tiers.
- **Agents load databases.** PlanetScale: isolate data planes, shard, and don't pile OLTP, analytics, queues and caching onto one service.
- **Compiled plans over loose prompts** for compliance forms, with human approval gates (Perpetual).
- All 6 talks covered (2 matches inferred).

## Key ideas

### 1. Deterministic substrate
LLMs reason; code does math and data extraction. You can't get deterministic accuracy by judging one LLM with another. Related: [[LLM-as-Judge & Eval Basics]].

### 2. Provenance everywhere
Each extracted value keeps its exact source (document ID, location); unverifiable numbers are removed.

### 3. Domain benchmarks
SpatialBench and MLCR test real workflows rather than simple Q&A. Related: [[Evaluating Vertical & Media AI]].

### 4. Closed domains and gates
Forms are small branching programs; agents run only actions the firm already knows how to do safely, with humans approving sends and filings. Related: [[Guardrails & Compliance]].

### 5. Infrastructure for agent traffic
Fault isolation, sharding and git-like branch workflows for schema changes.

```mermaid
flowchart LR
  Q[Analyst question] --> PL[LLM: plan + reason]
  PL --> RET[Retrieval: e.g. Turbopuffer]
  RET --> SRC[(Sources with atomic provenance)]
  PL --> CODE[Deterministic code: math, extraction]
  SRC --> CODE
  CODE --> DRAFT[Draft with cited numbers]
  DRAFT --> FIL{Post-filter: every number sourced?}
  FIL -->|no| STRIP[Strip number]
  FIL -->|yes| GATE[Human approval gate]
  GATE --> OUT[Verifiable output]
```

## Shared themes and disagreements
- **Shared:**
  - LLMs are good at planning and language, bad at arithmetic and ungrounded execution.
  - Harnesses, deterministic layers and domain benchmarks are required.
  - Human gates for approvals, verification and outbound messages.
- **Disagreement: autonomy vs. constraint.** PlanetScale and LatchBio explore more agent autonomy (sharding, research workflows); Kepler strips unverified numbers and refuses creative use.
- **Disagreement: open vs. closed domains.** Biology pipelines handle variable, open-ended data; finance and form-processing systems forbid stepping outside compiled paths.

## Per-video notes
> Gemini gave two Kepler sections and left two speakers unnamed. Matches marked inferred are judged from content. Speakers and dates come from the metadata. Gemini spellings: "Venu Ganesh" = Vinoo Ganesh, "Wisdocs" = Wisedocs, "Dennis" = Denys Linkov, "Latch" = LatchBio, "Spatial Bench" = SpatialBench.

### [How Kepler Built Verifiable AI for Financial Services](https://www.youtube.com/watch?v=Tt2kX2sgQio)
- **Speaker:** Vinoo Ganesh (Kepler) · **Date:** 2026-07-29
- Match inferred (Gemini §2, "Part 1").
- Finance AI talk centers on token maxing and productivity, not trustworthy numbers.
- An LLM can't evaluate another LLM into deterministic accuracy.
- Models reason and plan; code does all math and extraction.
- Tenets: atomic provenance, scope determinism, derivation chains.
- PMs want AI analysts for 10-Ks, 10-Qs and earnings transcripts, not AI PMs.
- **Keywords:** deterministic substrate, provenance, analyst augmentation

### [Verifiable Environments for AI in Biology](https://www.youtube.com/watch?v=3ZMUiFaQ3qg)
- **Speaker:** Kenny Workman (LatchBio) · **Date:** 2026-07-31
- Biology data is growing fast (single-cell, spatial, proteomics).
- Data-analysis pipelines can be biology's verifiable substrate, like code for software.
- SpatialBench (and SpatialBench Long): 146 problems on real biological data workflows.
- Multi-round peer grading by scientists approximates ground truth.
- Routine tasks fail more often than red-team scenarios.
- **Keywords:** SpatialBench, verifiable environments, peer grading

### [Move Fast and Don't Break Things: Scaling Databases for the AI Era](https://www.youtube.com/watch?v=uKUA1a0Kdfc)
- **Speaker:** PlanetScale · **Date:** 2026-10-06
- AI coding agents and tools have multiplied database load (Gemini cites GitHub traffic spikes).
- Isolate data planes so one failure doesn't take down the app.
- Sharding via proxies scales past single-node limits.
- Don't combine OLTP, analytics, queues and caching in one service.
- Agents plus schema config files and git-like branches prototype sharding and migrations safely.
- **Keywords:** sharding, fault isolation, branching

### [Reliable, Smart Workflows for Finance, Wealth and Insurance](https://www.youtube.com/watch?v=8g0g1ncwzG0)
- **Speaker:** Karthic Rao (Perpetual) · **Date:** 2026-10-12
- Match inferred (Gemini §6, unnamed "agentic form processing" presenter).
- Every compliance form (e.g., W-9) is a branching program.
- Closed domain: agents only invoke actions the firm can do safely.
- Compiled plans with explicit nodes (send form, wait, verify) instead of loose prompts.
- Human approval for client emails and filings; grammar injects required steps (attach PDF, check reply).
- **Keywords:** compiled plans, closed domain, human gates

### [Insurance Claims Are AI's Messiest Data Problem](https://www.youtube.com/watch?v=W4pnzOURwHQ)
- **Speaker:** Denys Linkov (Wisedocs) · **Date:** 2026-10-18
- Claims processing has conflicting diagnoses, missing records and independent medical evaluations.
- Adoption needs goals, cross-functional talent, governance, security and data infrastructure.
- MLCR benchmark with Artificial Analysis, six complexity tiers.
- Incomplete context causes hallucinations; clean structured data enables underwriting and fraud detection.
- Aim: shorter claims and better patient care.
- **Keywords:** medical claims, MLCR, data quality

### [Do Not Let Models Invent Numbers](https://www.youtube.com/watch?v=dZgA6btnb_s)
- **Speaker:** Vinoo Ganesh (Kepler) · **Date:** 2026-10-25
- Match inferred (Gemini §5, "Architecture and Turbopuffer").
- Kepler's architecture featured in an Anthropic case study.
- Models cite numbers but never calculate them.
- Loop: retrieval (Turbopuffer) → code does math → post-filter strips uncited numbers.
- Zero tolerance makes it unsuitable for creative writing or speculative sales; the future is "quantimental".
- **Keywords:** citation filter, Turbopuffer, quantimental

## Glossary
| Term | Definition |
|---|---|
| Verifiable AI | Every output value traceable to an authentic source |
| Atomic provenance | Exact source stored for each data point |
| Scope determinism | Limiting LLM scope; deterministic code does calculations |
| Derivation chain | Recorded steps from sources to a result |
| Database shard | Horizontal partition of data on separate servers |
| Closed-domain agent | Agent limited to known-safe tools and workflows |
| Loss ratio | Claims paid divided by premiums earned |

## Background and context
- **Sharding:** Wikipedia defines a database shard as "a horizontal partition of data within a database or search engine", where each shard "may be held on a separate database server instance in order to spread across multiple servers" ([Wikipedia](https://en.wikipedia.org/wiki/Shard_(database_architecture))).

## References
- Videos linked above (6).
- https://en.wikipedia.org/wiki/Shard_(database_architecture)
- Gemini notebook `7676b656-839a-4457-a8c1-427b7374e541` (Nabat account)
- Index: [[README]]
