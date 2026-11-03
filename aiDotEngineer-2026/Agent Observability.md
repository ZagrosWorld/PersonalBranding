---
tags: [ai-engineer, observability, evals, sovereign-ai, slop, cybersecurity, chess, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 44
parent: Evals, Observability & Reliability
videos: 11
notebook: f36c8866-3bcd-4aaf-a25d-ab4cef80d298
updated: 2026-11-03
---

# Agent Observability

## TL;DR
- **Agents drift.** Evaluate continuously across stages (input → intent → tool calls → task adherence), not once (Microsoft Foundry).
- **Static evals don't fit adaptive systems.** Treat evals as living code and combine them with chaos engineering.
- **Sovereign AI** has four pillars: data, infrastructure, model (swappability) and operations (deepset/Haystack).
- **Slop** in code and prose: Boundary uses `architecture.md` invariants; Towards AI uses multi-metric judges with EQ-Bench slop scores.
- **Hybrid domain systems beat raw LLMs.** The chess coach combines Stockfish, tactic detectors and a human-likeness model, with the LLM *only* explaining.
- **Cyber RL** needs open-world "audit tasks" that score precision and recall across many bugs.
- 4 of 11 talks are not covered (Raindrop, Miranda Hypothesis, Factory, 1,368 Failures).

## Key ideas

### 1. Lifecycle observability
"Mind the gap" between requirements and behavior as agents drift. Related: [[Evaluating Vertical & Media AI]].

### 2. Living evals
Evaluate adaptive systems with adaptive tests; agentic CI/CD plus chaos engineering.

### 3. Sovereignty as architecture
Control data jurisdiction, compute placement (air-gapped, VPC, sovereign cloud), model choice and incident response.

### 4. Slop, with invariants and judges
Code: central architecture invariants instead of style guides. Writing: style, structure and accuracy metrics. Related: [[Code Quality & Autonomy]].

### 5. LLM as narrator, not oracle
Symbolic engines compute and the LLM explains. The same principle drives verifiable proofs of vulnerability in security.

```mermaid
flowchart LR
  subgraph Lifecycle observability
    I[Input] --> IN[Intent] --> TC[Tool calls] --> TA[Task adherence]
  end
  TA --> D{Drift?}
  D -->|yes| LE[Living evals / agentic CI + chaos]
  LE --> I
  subgraph Domain pattern
    SF[Stockfish] & DET[Tactic detectors] & MA[Maia human-move model] --> J[Context JSON] --> L[LLM explains]
  end
  subgraph Governance
    S1[Data] & S2[Infra] & S3[Model] & S4[Ops] --> SOV[Sovereign AI]
  end
  SOV -.constrains.-> I
```

## Shared themes and disagreements
- **Shared:**
  - Automation at machine speed.
  - Dynamic, multi-stage or open-world evaluation.
  - Managing non-determinism with invariants, oracles and structured context.
- **Disagreement: rigid governance vs. pragmatic "slop" acceptance.** Enterprise frameworks (deepset sovereignty, Microsoft Foundry) push compliance and structured pipelines. The slop and engineering-culture talks favor lightweight invariants and letting agents build, to remove human bottlenecks.

## Per-video notes
> Speakers and dates come from the metadata. Gemini spellings: "Nitia" = Nitya Narasimhan, "Vig" = Bilge Yücel, "Vibb" = Vaibhav Gupta, "Nance and Ospurn" = Anant Dole and Asbjorn Steinskog, "Maya" = Maia.

### [Everything You Need To Know About Agent Observability](https://www.youtube.com/watch?v=-aM2EDTiaMs)
- **Speakers:** Danny Gollapalli & Zubin Koticha (Raindrop) · **Date:** 2026-05-07
- Not covered in Gemini's answer (title only).

### [Malleable Evals: Why Are We Evaluating Adaptive Systems with Static Tests?](https://www.youtube.com/watch?v=4VhbYlfC7Gs)
- **Speaker:** Vincent Koc (OpenClaw) · **Date:** 2026-05-12
- Match inferred (Gemini: "Agentic CI/CD and Chaos Engineering", speaker unnamed).
- Move from static datasets to living, self-optimizing evaluation frameworks.
- Combine chaos engineering with AI and data workflows.
- Treat evals as living code.
- **Keywords:** malleable evals, chaos engineering, agentic CI/CD

### [Building a Chess Coach](https://www.youtube.com/watch?v=FlzpEGHNVKQ)
- **Speakers:** Anant Dole & Asbjorn Steinskog (Take Take Take) · **Date:** 2026-05-13
- History: Shannon 1949, Type A brute force (Deep Blue), then AlphaZero.
- Raw LLMs hallucinate at chess because they aren't trained on game trees.
- Pipeline: Stockfish, then tactic detectors, then Maia (human move probabilities), then an LLM explanation.
- Iterating on the context JSON and domain-expert evals is what improves quality.
- **Keywords:** Stockfish, Maia, chess coach, hybrid AI

### [Mind the Gap (In your Agent Observability)](https://www.youtube.com/watch?v=iOXM3zE-2dk)
- **Speakers:** Amy Boyd & Nitya Narasimhan (Microsoft) · **Date:** 2026-05-14
- Transit "mind the gap" analogy for guardrails and observability.
- Agents drift from requirements, so evaluate across the lifecycle.
- Multi-stage evals: input, intent, tools, adherence.
- Microsoft Foundry is an end-to-end build, host and observe platform; a GitHub repo is available to fork.
- **Keywords:** Microsoft Foundry, drift, multi-stage evals

### [What Breaks When You Build AI Under Sovereignty Constraints](https://www.youtube.com/watch?v=x2bH0RKPgdc)
- **Speaker:** Bilge Yücel (deepset) · **Date:** 2026-05-19
- Sovereign AI means operating AI on your own terms.
- Four pillars: data (GDPR), infrastructure (air-gapped, VPC, sovereign cloud), model (swappability) and operations (traceability, incidents).
- Haystack is used by European enterprises and the public sector.
- **Keywords:** sovereign AI, Haystack, GDPR

### [The Miranda Hypothesis: How Hamilton Poisoned Persona Evals](https://www.youtube.com/watch?v=IJXjTLPzvAU)
- **Speaker:** Jacob E. Thomas (Results Gen) · **Date:** 2026-06-25
- Not covered in Gemini's answer (title only).

### [fighting slop with slop](https://www.youtube.com/watch?v=AMiyLItEtLA)
- **Speaker:** Vaibhav Gupta (Boundary) · **Date:** 2026-07-30
- "Slop" is generated code nobody reads.
- `architecture.md` invariants instead of rigid style guides keep multi-model contributions stable.
- TypeScript optimizes for human productivity over machine correctness.
- Re-examine foundational layers and automate repetitive work.
- **Keywords:** slop, architecture invariants, TypeScript

### [Teaching AI to Find Real Vulnerabilities](https://www.youtube.com/watch?v=ZFxh7sqbUZo)
- **Speaker:** Prof. David Brumley (Bugcrowd / CMU) · **Date:** 2026-08-01
- Hacking is a ladder: crash, then control-flow hijack, then arbitrary code execution.
- First-generation benchmarks stall after the easiest bug; audit tasks measure precision and recall.
- Real zero-days (e.g. reverse-engineering Math.random in Chrome) seed RL environments.
- **Keywords:** RL environments, proof of vulnerability, AIxCC

### [What It Actually Takes to Build a Software Factory](https://www.youtube.com/watch?v=vGCJ7diEtrw)
- **Speaker:** Tereza Tížková (Factory) · **Date:** 2026-09-27
- Not covered in Gemini's answer (title only).

### [1,368 AI Failures and What They Teach About Evals](https://www.youtube.com/watch?v=mMw3arwQsL0)
- **Speakers:** Vishal Srivastava (New York Life) & Tanmay Sah · **Date:** 2026-10-22
- Not covered in Gemini's answer (title only).

### [Why AI Writing Still Reads Like Slop](https://www.youtube.com/watch?v=_dTF3NpPzGo)
- **Speaker:** Louis-François Bouchard (Towards AI) · **Date:** 2026-10-22
- Match inferred (Gemini: "Defining and Fighting AI Slop", speaker unnamed).
- Slop is generic, formulaic prose ("delve").
- It persists even as models improve.
- Uses a multi-metric judge for style, structure, length, formatting and accuracy, plus EQ-Bench slop scores.
- **Keywords:** writing slop, LLM judge, EQ-Bench

## Glossary
| Term | Definition |
|---|---|
| Agent observability | Tracking and evaluating agents across input, intent, tools and outcome |
| Sovereign AI | Explicit control of data, infrastructure, models and operations |
| Slop | Formulaic or unread AI output that adds no value |
| Proof of vulnerability | Concrete input or exploit proving a flaw exists |
| Type A / Type B engines | Shannon's brute-force vs. selective chess search |
| Chaos engineering | Deliberately injecting failures to test resilience |

## Background and context
- **Maia:** The Maia project presents itself as a "human-like" chess engine for play, analysis and training puzzles. This is the human-move model the chess coach uses alongside Stockfish ([maiachess.com](https://www.maiachess.com/)).

## References
- Videos linked above (11).
- https://www.maiachess.com/
- Gemini notebook `f36c8866-3bcd-4aaf-a25d-ab4cef80d298` (Nabat account)
- Index: [[README]]
