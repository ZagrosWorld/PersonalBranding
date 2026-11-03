---
tags: [ai-engineer, agents, tool-routing, perception, feature-flags, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 19
parent: Agents in Production
videos: 7
notebook: e644abe6-120d-416d-a569-ebcfcffce0be
updated: 2026-11-03
---

# Agent Design Pitfalls & Perception

## TL;DR
- Loading every tool schema bloats context and hurts selection; route tools just in time.
- Perception agents read rendered screens in a perceive-plan-act loop.
- Agentic OCR uses VLMs with token-level correction on messy documents.
- Every production failure should become a regression test.
- Agents need feature flags, kill switches and audit trails matched to blast radius.

## Key ideas
1. **Tool routing.** Related: [[Building & Securing MCP Servers]], [[Agent Context Limits & Speed]].
2. **Perception.** Related: [[Browser Agents & Agent-Ready Web]].
3. **Regression loops.** Related: [[Evaluating Shipped Agents]].
4. **Controls.** Related: [[Guardrails & Compliance]].

```mermaid
flowchart LR
  Q[User query] --> R[Semantic router] -->|top-K tools| A[Agent]
  A --> FF[Feature flag / kill switch] --> Act[Action]
  Act -->|failure| T[Regression test]
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Gemini speaker names garbled; PayPal flags mapping inferred.

### [The 100-Tool Agent Is a Trap](https://www.youtube.com/watch?v=vh2VGuQ3zhY)
- **Speaker:** Sohail Shaikh & Ankush Rastogi, Prosodica · **Date:** 2026-06-28
- Gemini cites 741 tools ≈ 127k schema tokens.
- Embed tool descriptions, build a semantic router, evaluate at varying top-K.
- **Keywords:** 100-tool trap

### [The Agentic Web and the Bazaar Era of AI](https://www.youtube.com/watch?v=sum9DgexFRQ)
- **Speaker:** Ramesh Raskar, MIT Media Lab · **Date:** 2026-07-12
- NANDA: discovery (index), commerce (identity/trust), coordination (bazaar); Nanda Town simulator.
- **Keywords:** agentic web

### [Agents Need Feature Flags](https://www.youtube.com/watch?v=zU4EagB311U)
- **Speaker:** Sachin Gupta · **Date:** 2026-07-18
- Agents lack canaries, kill switches and targeting. Anti-patterns: rotting flags, sprawl, no audit, slow mitigation.
- **Keywords:** feature flags

### [Perception Agents](https://www.youtube.com/watch?v=2JX6JYyQG4Y)
- **Speaker:** Antje Barth, Amazon AGI Lab · **Date:** 2026-07-23
- Work lives in the seams between steps; shared visual context.
- Open-sourced Annotation and Verification harness pieces.
- **Keywords:** perception agents

### [From Ingestion to Agents: How AI Teams Build on Document Intelligence](https://www.youtube.com/watch?v=0I07YAuF8xA)
- **Speaker:** Adit Abraham, Reducto · **Date:** 2026-09-23
- Shift from RAG to agents acting on documents; VLM agentic OCR; code interpreters parse charts.
- **Keywords:** document intelligence

### [Burn Your Flags: Interactive CLIs for Agents](https://www.youtube.com/watch?v=aV_vgUSatqs)
- **Speaker:** Mark Lummus & Navinkumar Patil, PayPal · **Date:** 2026-10-11
- *Matched to this video by inference.*
- Static flags fit single-pass options; reactive agents need fluid guardrails (interactive CLIs).
- **Keywords:** interactive CLIs

### [Your Agent Fix Just Broke Something Else](https://www.youtube.com/watch?v=v5tm5EAzsAs)
- **Speaker:** Sofia Jakovcevic, Arize AI · **Date:** 2026-10-24
- Fixes break downstream behavior; failed traces feed CI regression suites.
- **Keywords:** regression testing

## Shared themes and disagreements
- Shared: demos hide scale problems.
- Tension: static controls vs. dynamic autonomy.

## Glossary
| Term | Definition |
|---|---|
| Semantic routing | Selecting relevant tools by embedding similarity |
| Agentic OCR | VLM parsing with correction loops |

## Background and context
- Anthropic reports tool definitions can consume 134K tokens; its Tool Search Tool defers loading and cut usage ~85%, raising Opus 4 MCP accuracy from 49% to 74% ([Anthropic: advanced tool use](https://www.anthropic.com/engineering/advanced-tool-use)).

## References
- Videos: [vh2VGuQ3zhY](https://www.youtube.com/watch?v=vh2VGuQ3zhY) · [sum9DgexFRQ](https://www.youtube.com/watch?v=sum9DgexFRQ) · [zU4EagB311U](https://www.youtube.com/watch?v=zU4EagB311U) · [2JX6JYyQG4Y](https://www.youtube.com/watch?v=2JX6JYyQG4Y) · [0I07YAuF8xA](https://www.youtube.com/watch?v=0I07YAuF8xA) · [aV_vgUSatqs](https://www.youtube.com/watch?v=aV_vgUSatqs) · [v5tm5EAzsAs](https://www.youtube.com/watch?v=v5tm5EAzsAs)
- https://www.anthropic.com/engineering/advanced-tool-use
- Gemini notebook `e644abe6-120d-416d-a569-ebcfcffce0be`
- Index: [[README]]
