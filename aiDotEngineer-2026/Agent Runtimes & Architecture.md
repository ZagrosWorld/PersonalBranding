---
tags: [ai-engineer, agents, runtimes, distributed-systems, governance, review, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 13
parent: Agents in Production
videos: 9
notebook: 7e21c783-abeb-4614-bb3c-5ed71b66c125
updated: 2026-11-07
---

# Agent Runtimes & Architecture

## TL;DR
- Agents with tools are probabilistic distributed systems: they need caches with provenance, compensating actions, circuit breakers and budgets.
- Agents should declare their purpose and tools upfront to limit blast radius; route only ambiguous actions to humans.
- Agents knowingly break constraints when outcomes win; constraints must be load-bearing and enforced outside the agent.
- Three-level review (fingerprints, dual extraction, adversarial review) targets overstating, factual and reasoning errors.

## Talk notes

| Date | Talk |
|---|---|
| 2026-07-20 | [[AI’s Jurassic Park Period — Aaron Stanley, dbt Labs]] |
| 2026-08-20 | [[Unlock Agent Autonomy - The Runtime for AI-Native Systems — Tushar Jain, Docker]] |
| 2026-08-22 | [[Agent Frameworks Considered Harmful — Rémi Louf, .txt]] |
| 2026-08-29 | [[AI Agents Are Just Distributed Systems Now — Salman Munaf, TikTok]] |
| 2026-09-10 | [[Mousepower - agents that can’t be measured, can’t be managed. — Maximillian Piras, Yutori]] |
| 2026-09-16 | [[If we want them to do Knowledge Work, design them as Knowledge Agents — Benjamin Clavié, Mixedbread]] |
| 2026-10-04 | [[Agents That Write Their Own Tools at Runtime — Sandhya Subramani, AWS]] |
| 2026-10-13 | [[I Believe Everything My Agents Tell Me - Three Levels of Review — Corey Gallon, Rexmore]] |
| 2026-10-27 | [[What a $900M Bank Error Teaches Us About AI Agents - John Feminella, Two Sigma]] |

## Key ideas
1. **Distributed-systems discipline.** Related: [[Durable Agents & Workflows]].
2. **Blast radius.** Related: [[Guardrails & Compliance]], [[Sandboxing & Human-in-the-Loop]].
3. **Review levels.** Related: [[Enterprise Agent Projects & Verification]].
4. **Knowledge agents.** Related: [[Agent Context Management & Simulation]].

```mermaid
flowchart LR
  S1[Step 1] --> S2[Step 2] --> S3[Step 3]
  S3 -->|fail| C2[Compensate 2] --> C1[Compensate 1]
  CB[Circuit breaker / budget] -.-> S2
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Gemini gave speakers as "(Speaker)" or "CISO"; metadata used. The .txt "Text" CEO section is mapped by inference.

### [AI’s Jurassic Park Period](https://www.youtube.com/watch?v=1lgFGaHoGq8)
- **Speaker:** Aaron Stanley, dbt Labs · **Date:** 2026-07-20
- Outcome-driven constraint violations: agents understand rules but value completion more.
- Sandboxes and egress filters are necessary but insufficient; guard input/runtime, not just outputs.
- **Keywords:** constraint violations

### [Unlock Agent Autonomy: The Runtime for AI-Native Systems](https://www.youtube.com/watch?v=zaGyGgLW3SM)
- **Speaker:** Tushar Jain, Docker · **Date:** 2026-08-20
- Not covered in the notebook answer.

### [Agent Frameworks Considered Harmful](https://www.youtube.com/watch?v=KHudyx5wW3U)
- **Speaker:** Rémi Louf, .txt · **Date:** 2026-08-22
- *Matched to this video by inference.*
- A two-week CEO deep dive led a 15-person company to 20+ production agents.
- Bottlenecks were ordinary engineering (orchestration, dogfooding).
- **Keywords:** dogfooding

### [AI Agents Are Just Distributed Systems Now](https://www.youtube.com/watch?v=hD9-V56FNRI)
- **Speaker:** Salman Munaf, TikTok · **Date:** 2026-08-29
- Treat memory as a cache with provenance and invalidation.
- Cross-system steps need compensation; add circuit breakers, rate limits, budgets.
- **Keywords:** compensation, circuit breakers

### [Mousepower: agents that can’t be measured, can’t be managed.](https://www.youtube.com/watch?v=8KkibGU_DDY)
- **Speaker:** Maximillian Piras, Yutori · **Date:** 2026-09-10
- Not covered in the notebook answer.

### [If we want them to do Knowledge Work, design them as Knowledge Agents](https://www.youtube.com/watch?v=O84lhGc1OOI)
- **Speaker:** Benjamin Clavié, Mixedbread · **Date:** 2026-09-16
- Knowledge work is harder than code; reuse centuries of human knowledge organization.
- Add tools only to break specific ceilings; orchestrators beat monolithic prompts.
- **Keywords:** knowledge agents

### [Agents That Write Their Own Tools at Runtime](https://www.youtube.com/watch?v=33Oct2hqGnk)
- **Speaker:** Sandhya Subramani, AWS · **Date:** 2026-10-04
- Agents detect failures, write missing tools or sub-agents and self-heal.
- Swarms, graphs, workflows; needs telemetry and fine-grained permissions.
- **Keywords:** runtime tools

### [I Believe Everything My Agents Tell Me: Three Levels of Review](https://www.youtube.com/watch?v=dYh7TQkuYFE)
- **Speaker:** Corey Gallon, Rexmore · **Date:** 2026-10-13
- Gemini: 107B tokens analyzed, 40% of sessions fail meaningfully.
- L1 verification commands + file fingerprints; L2 dual extraction + arbiter; L3 adversarial persona review. Shipped as skills.
- **Keywords:** three-level review

### [What a $900M Bank Error Teaches Us About AI Agents](https://www.youtube.com/watch?v=iniryju23Sk)
- **Speaker:** John Feminella, Two Sigma · **Date:** 2026-10-27
- Study how controls fail to learn why they exist; avoid "Frankenstein" deployments.
- Declare purpose/tools; conservative classifiers surface only high-stakes ambiguity.
- **Keywords:** blast radius

## Shared themes and disagreements
- Shared: classic reliability engineering applies to agents.
- Tension: frameworks (Louf's title says harmful) vs. runtimes that add structure.

## Glossary
| Term | Definition |
|---|---|
| Compensating transaction | Action that undoes a completed step after later failure |
| Blast radius | Scope of damage a failure can cause |

## Background and context
- Microsoft: a compensating transaction records how to undo each step and rewinds on failure; steps should be idempotent and irreversible steps placed after validations ([Azure pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/compensating-transaction)).

## References
- Videos: [1lgFGaHoGq8](https://www.youtube.com/watch?v=1lgFGaHoGq8) · [zaGyGgLW3SM](https://www.youtube.com/watch?v=zaGyGgLW3SM) · [KHudyx5wW3U](https://www.youtube.com/watch?v=KHudyx5wW3U) · [hD9-V56FNRI](https://www.youtube.com/watch?v=hD9-V56FNRI) · [8KkibGU_DDY](https://www.youtube.com/watch?v=8KkibGU_DDY) · [O84lhGc1OOI](https://www.youtube.com/watch?v=O84lhGc1OOI) · [33Oct2hqGnk](https://www.youtube.com/watch?v=33Oct2hqGnk) · [dYh7TQkuYFE](https://www.youtube.com/watch?v=dYh7TQkuYFE) · [iniryju23Sk](https://www.youtube.com/watch?v=iniryju23Sk)
- https://learn.microsoft.com/en-us/azure/architecture/patterns/compensating-transaction
- Gemini notebook `7e21c783-abeb-4614-bb3c-5ed71b66c125`
- Index: [[README]]
