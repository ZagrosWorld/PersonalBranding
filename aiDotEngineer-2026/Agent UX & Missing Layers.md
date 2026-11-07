---
tags: [ai-engineer, agents, agent-ux, ontologies, rendering, context, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 11
parent: Agents in Production
videos: 11
notebook: 6ef6e5c3-ff72-4cfa-a808-2e8467437aad
updated: 2026-11-07
---

# Agent UX & Missing Layers

## TL;DR
- Raw model output is not UX; a rendering layer (server-driven UI / BFF) is missing.
- Design taste must be engineered in to avoid "AI slop".
- Ontologies (RDFS/OWL) give agents shared meaning.
- Knowledge bases can grow from agent failures (demand-driven context).
- Bound agents with budgets and reversible writes, not just tokens.

## Talk notes

| Date | Talk |
|---|---|
| 2026-05-05 | [[Demand-Driven Context - A Methodology for Coherent Knowledge Bases Through Agent Failure]] |
| 2026-05-24 | [[Let's Talk About FOMAT - Fear of Missing Agent Time — Michael Richman, Cmd+Ctrl]] |
| 2026-07-11 | [[What Does Done Even Mean? Agents and Paperclip's Liveness Model - Dotta, Paperclip]] |
| 2026-07-19 | [[Agent Output Is Not UX - Rendering Layer Your LLM Pipeline Is Missing - Bala Ramdoss, Amazon Lens]] |
| 2026-07-22 | [[Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley]] |
| 2026-08-14 | [[The Rise of CaaS - Context-as-a-Service for Agentic AI — Omer Primor, Bright Data]] |
| 2026-08-21 | [[The Missing Layer - Design Taste in AI Agents — Hassan El Mghari, Together AI]] |
| 2026-08-22 | [[Give the Agent a Budget, Not a Token — Sachin Malhotra, Anthropic]] |
| 2026-08-26 | [[The Missing Layer in Agentic AI — Giedrius Šteimantas, Oxylabs]] |
| 2026-09-14 | [[Tokens Should Have Jobs — Katelyn Lesse & Angela Jiang, Anthropic]] |
| 2026-10-06 | [[The 6 Pillars of an Agentic Harness for Production — Varun Krovvidi, Resolve AI]] |

## Key ideas
1. **Rendering layer.** Related: [[MCP Apps & Generative UI]].
2. **Ontologies.** Related: [[Context Graphs & Structured Retrieval]].
3. **Budgets and reversibility.** Related: [[Auth, Pricing & Securing OpenClaw]].
4. **Harness pillars.** Related: [[Harness Engineering & Agent Surfaces]].

```mermaid
flowchart TB
  M[Model output] --> R[Rendering layer / BFF]
  R --> U[User UI]
  F[Agent failures] --> K[Knowledge base]
  O[Ontology] --> K
  K --> M
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Gemini wrote "FOMO / Bit.ly" for the FOMAT talk; metadata used. One web-context section matched either Bright Data or Oxylabs.

### [Demand-Driven Context: A Methodology for Coherent Knowledge Bases Through Agent Failure](https://www.youtube.com/watch?v=_QAVExf_1uw)
- **Speaker:** not named in metadata · **Date:** 2026-05-05
- Use agent failures to decide which knowledge to add, building coherent knowledge bases on demand.
- **Keywords:** demand-driven context

### [Let's Talk About FOMAT: Fear of Missing Agent Time](https://www.youtube.com/watch?v=W-SX_srBa3Y)
- **Speaker:** Michael Richman, Cmd+Ctrl · **Date:** 2026-05-24
- FOMAT: anxiety about idle agent time drives over-parallelization.
- **Keywords:** FOMAT

### [What Does Done Even Mean? Agents and Paperclip's Liveness Model](https://www.youtube.com/watch?v=7P0elyLIxXo)
- **Speaker:** Dotta, Paperclip · **Date:** 2026-07-11
- Not covered in the notebook answer.

### [Agent Output Is Not UX: Rendering Layer Your LLM Pipeline Is Missing](https://www.youtube.com/watch?v=maTp79FD9gI)
- **Speaker:** Bala Ramdoss, Amazon Lens · **Date:** 2026-07-19
- *Matched to this video by inference.*
- Server-driven UI and backend-for-frontend turn LLM output into consistent UX.
- **Keywords:** server-driven UI

### [Why Agentic Systems Need Ontologies](https://www.youtube.com/watch?v=Sir59K8ZDPU)
- **Speaker:** Frank Coyle, UC Berkeley · **Date:** 2026-07-22
- RDFS/OWL ontologies give agents explicit, checkable meaning.
- **Keywords:** ontology, OWL

### [The Rise of CaaS: Context-as-a-Service for Agentic AI](https://www.youtube.com/watch?v=Ot4OPrPH4xY)
- **Speaker:** Omer Primor, Bright Data · **Date:** 2026-08-14
- *Matched to this video by inference.*
- Web context decays; context-as-a-service keeps it fresh. (Could instead be the Oxylabs talk.)
- **Keywords:** CaaS, data decay

### [The Missing Layer: Design Taste in AI Agents](https://www.youtube.com/watch?v=7GMKdpLsxwU)
- **Speaker:** Hassan El Mghari, Together AI · **Date:** 2026-08-21
- Design taste is a missing layer; avoid generic "AI slop" output.
- **Keywords:** design taste

### [Give the Agent a Budget, Not a Token](https://www.youtube.com/watch?v=rbjWzZK2LU0)
- **Speaker:** Sachin Malhotra, Anthropic · **Date:** 2026-08-22
- *Matched to this video by inference.*
- Give agents budgets and prefer reversible writes; apply the "undo test".
- **Keywords:** budgets, reversibility

### [The Missing Layer in Agentic AI](https://www.youtube.com/watch?v=XsvUhpnHepE)
- **Speaker:** Giedrius Šteimantas, Oxylabs · **Date:** 2026-08-26
- Not covered in the notebook answer.

### [Tokens Should Have Jobs](https://www.youtube.com/watch?v=PXj0p_mW9nI)
- **Speaker:** Katelyn Lesse & Angela Jiang, Anthropic · **Date:** 2026-09-14
- Not covered in the notebook answer.

### [The 6 Pillars of an Agentic Harness for Production](https://www.youtube.com/watch?v=eXA2tjRZIbY)
- **Speaker:** Varun Krovvidi, Resolve AI · **Date:** 2026-10-06
- Six pillars of a production agentic harness.
- **Keywords:** harness pillars

## Shared themes and disagreements
- Shared: the model is not the product; surrounding layers are.

## Glossary
| Term | Definition |
|---|---|
| BFF | Backend-for-frontend |
| OWL | W3C Web Ontology Language |
| FOMAT | Fear of missing agent time |

## Background and context
- OWL is a W3C Semantic Web language for rich knowledge about things and relations; OWL 2 was published 2009 (2nd ed. 2012) and sits with RDF, RDFS and SPARQL ([W3C OWL](https://www.w3.org/OWL/)).

## References
- Videos: [_QAVExf_1uw](https://www.youtube.com/watch?v=_QAVExf_1uw) · [W-SX_srBa3Y](https://www.youtube.com/watch?v=W-SX_srBa3Y) · [7P0elyLIxXo](https://www.youtube.com/watch?v=7P0elyLIxXo) · [maTp79FD9gI](https://www.youtube.com/watch?v=maTp79FD9gI) · [Sir59K8ZDPU](https://www.youtube.com/watch?v=Sir59K8ZDPU) · [Ot4OPrPH4xY](https://www.youtube.com/watch?v=Ot4OPrPH4xY) · [7GMKdpLsxwU](https://www.youtube.com/watch?v=7GMKdpLsxwU) · [rbjWzZK2LU0](https://www.youtube.com/watch?v=rbjWzZK2LU0) · [XsvUhpnHepE](https://www.youtube.com/watch?v=XsvUhpnHepE) · [PXj0p_mW9nI](https://www.youtube.com/watch?v=PXj0p_mW9nI) · [eXA2tjRZIbY](https://www.youtube.com/watch?v=eXA2tjRZIbY)
- https://www.w3.org/OWL/
- Gemini notebook `6ef6e5c3-ff72-4cfa-a808-2e8467437aad`
- Index: [[README]]
