---
tags: [ai-engineer, agents, pull-requests, adr, review-debt, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 21
parent: Agents in Production
videos: 11
notebook: e2060c6f-2e11-41fa-b13b-65b7219d1a06
updated: 2026-11-03
---

# Pull Requests & Decision Records

## TL;DR
- Review debt grows when agents out-produce reviewers.
- Capture decisions (ADRs) so humans and agents remember why.
- Memory is a write path with promotion rules, unlike RAG.

## Key ideas
1. **Review.** Related: [[AI Code Review]].
2. **Memory.** Related: [[Agent Memory Systems]].
3. **Adoption.** Related: [[AI-Native Engineering Teams]].

```mermaid
flowchart LR
  A[Agent PRs] --> R{Reviewed?}
  R -->|no| D[Review debt]
  R -->|yes| ADR[Decision record] --> M[Shared memory]
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Several Gemini names garbled (e.g. "Voytech Pluto", "Ayal Blam"); metadata used.

### [Vibe Engineering Effect Apps](https://www.youtube.com/watch?v=Wmp2Tku2PrI)
- **Speaker:** Michael Arnaldi, Effectful · **Date:** 2026-05-07
- Vibe engineering: developers move to library-level architecture instead of hand-writing code.
- Long-running AI processes need durable orchestration (Effect clusters).
- **Keywords:** vibe engineering

### [BDD, ADR, PRD, WTF: Capturing Decisions for Humans and AI Alike](https://www.youtube.com/watch?v=504PvfXou5Y)
- **Speaker:** Michal Cichra, Safe Intelligence · **Date:** 2026-06-03
- Humans and LLMs both forget why decisions were made.
- ADRs record the why, enforced with import linting and plain-language rules.
- **Keywords:** ADRs

### [Self Driving Products: Product Signals to Pull Requests](https://www.youtube.com/watch?v=zMiSRliEzv4)
- **Speaker:** Joshua Snyder, PostHog · **Date:** 2026-06-10
- Not covered in the notebook answer.

### [ReviewDebt: a practical framework for scoring every pull request](https://www.youtube.com/watch?v=TJPInBjhE4Q)
- **Speaker:** Sachin Gupta, Ebay · **Date:** 2026-07-12
- Review debt: the gap between agent-produced code and what humans have reviewed and understood.
- Commit volume rising while review comments fall leads to fatigue.
- **Keywords:** review debt

### [Content Is Code](https://www.youtube.com/watch?v=yv6xovSsB1U)
- **Speaker:** Matt Palmer, Conductor · **Date:** 2026-07-18
- Code is cheap and becomes a communication medium for videos, slides and assets.
- Success depends on meticulousness and care more than raw skill.
- **Keywords:** content as code

### [LLM Knowledge Bases: a practical guide](https://www.youtube.com/watch?v=I3bpdgFJCUY)
- **Speaker:** Ben Holmes, Warp · **Date:** 2026-08-12
- Agent skills enrich messy note vaults into structured wikis of people, places and topics.
- **Keywords:** knowledge bases

### [How to Get Your Org to Adopt Coding Agents (Without Shipping Garbage)](https://www.youtube.com/watch?v=5Bn0xro2ol8)
- **Speaker:** Eyal Blum, Figma · **Date:** 2026-08-28
- Figma's staged path to AI-first engineering while holding code-quality standards.
- **Keywords:** org adoption

### [Building ambitious software](https://www.youtube.com/watch?v=H7vFrcNWXzs)
- **Speaker:** Jonathan Kelley, Dioxus Labs & Cognition · **Date:** 2026-09-11
- High release bar for large open-source frameworks; agents help search huge knowledge bases.
- **Keywords:** open source quality

### [Why AI Didn't Actually Make You Ship Faster](https://www.youtube.com/watch?v=HLTa7Vcs4X0)
- **Speaker:** Gabriel Spencer-Harper, Meticulous · **Date:** 2026-10-02
- Not covered in the notebook answer.

### [Tokens Are the Cheap Part](https://www.youtube.com/watch?v=U7ZYBCcdJPg)
- **Speaker:** Steve Jamison, Jellyfish · **Date:** 2026-10-13
- Not covered in the notebook answer.

### [How to Decide What Your AI Agent Should Remember](https://www.youtube.com/watch?v=qq2Hm4XNRgI)
- **Speaker:** Wojciech Pluta, Oracle · **Date:** 2026-10-30
- RAG is the read path; memory is the write path.
- Memory promotion pipelines decide whether candidates are added, merged or dropped.
- **Keywords:** agent memory

## Shared themes and disagreements
- Shared: understanding and recorded intent are the bottleneck.

## Glossary
| Term | Definition |
|---|---|
| ADR | Architectural Decision Record |
| Review debt | Unreviewed agent output |

## Background and context
- An Architectural Decision Record captures a single architectural decision and its rationale; a project's ADRs form its decision log ([adr.github.io](https://adr.github.io/)).

## References
- Videos: [Wmp2Tku2PrI](https://www.youtube.com/watch?v=Wmp2Tku2PrI) · [504PvfXou5Y](https://www.youtube.com/watch?v=504PvfXou5Y) · [zMiSRliEzv4](https://www.youtube.com/watch?v=zMiSRliEzv4) · [TJPInBjhE4Q](https://www.youtube.com/watch?v=TJPInBjhE4Q) · [yv6xovSsB1U](https://www.youtube.com/watch?v=yv6xovSsB1U) · [I3bpdgFJCUY](https://www.youtube.com/watch?v=I3bpdgFJCUY) · [5Bn0xro2ol8](https://www.youtube.com/watch?v=5Bn0xro2ol8) · [H7vFrcNWXzs](https://www.youtube.com/watch?v=H7vFrcNWXzs) · [HLTa7Vcs4X0](https://www.youtube.com/watch?v=HLTa7Vcs4X0) · [U7ZYBCcdJPg](https://www.youtube.com/watch?v=U7ZYBCcdJPg) · [qq2Hm4XNRgI](https://www.youtube.com/watch?v=qq2Hm4XNRgI)
- https://adr.github.io/
- Gemini notebook `e2060c6f-2e11-41fa-b13b-65b7219d1a06`
- Index: [[README]]
