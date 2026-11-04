---
tags: [ai-native-teams, engineering-org, velocity, design-engineering, ai-engineer, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 77
parent: Product, Leadership & Careers
videos: 12
notebook: ca88c161-4633-44cf-a617-a23acb39a93c
updated: 2026-11-04
---

# AI-Native Engineering Teams

## TL;DR
- **Frontier development (AWS):** median 4.5× to 10×+ productivity. Developers write 1–2% of code by hand while parallel agents run for hours. Restructure job descriptions, context and MCP servers, and pilot before going broad.
- **Velocity sickness:** floods of PRs, merge conflicts, lost code ownership. Keep architecture decisions collaborative and anchored in shared specs (Tailscale). Lock-in exists at the model, toolchain and agent layers.
- **Design can't be one-shot.** Steer with adjectives such as bolder, quieter, distill, polish (Impeccable).
- **Distressed credit:** models disagree on restructuring odds; edge stays human (Axim).
- **Content factories:** iterate around 14 times, then human polish. Judge output as true, useful, beautiful and helpful.
- 5 of 12 talks covered (1 inferred), 7 skipped.

## Key ideas

### 1. Implementation to orchestration
Related: [[Coding Agents in Practice]].

### 2. Governed velocity
Ungoverned output becomes slop. Related: [[AI Code Review]].

### 3. Context is king
Related: [[Agent Context Management & Simulation]].

### 4. Human edge in verticals
Related: [[Evaluating Vertical & Media AI]].

```mermaid
flowchart LR
  CTX[Context, MCP servers, error messages] --> AG[Parallel agents, hours-long]
  AG --> PR[PR flood]
  PR -->|velocity sickness| GOV[Shared specs, review norms]
  GOV --> SHIP[Ship]
  H[Human: design, review, judgment] -.-> GOV
```

## Shared themes and disagreements
- **Shared:**
  - Shift from implementation to orchestration.
  - Ungoverned output is dangerous.
  - Context is king.
- **Disagreement: trust in autonomy.** Hands-off parallel agents vs. keeping decisions human.
- **Disagreement: AI in complex reasoning.** Productivity gains vs. models diverging on probabilistic predictions.

## Per-video notes
> Speakers and dates come from the metadata. Gemini spellings: "Claire Logori" = Clare Liguori, "Hernit/Axom" = Harneet Kaur/Axim, "Zach Proser" = Zack Proser, "Remy" = Remy Guercio, "Kirao" = Kiro.

### How Building with AI Can Double the Throughput of Your Engineering Team ([video](https://www.youtube.com/watch?v=4_VQBbs2iQA))
- **Speaker:** Brian Scanlan, Intercom · **Date:** 2026-05-15
- Not covered in Gemini's answer (title only).

### 6 Things to Know about AIE World's Fair 2026 ([video](https://www.youtube.com/watch?v=0S8xe9ftGTM))
- **Speaker:** not named in the metadata · **Date:** 2026-06-20
- Not covered in Gemini's answer (title only).

### Velocity Sickness: What Happens When Your Whole Team Gets 10x Faster ([video](https://www.youtube.com/watch?v=Kz4QJmNrVXU))
- **Speaker:** Matt Dailey, Ref. · **Date:** 2026-08-09
- Not covered in Gemini's answer (title only).

### [From AI-Assisted to AI-Native: Building a Frontier Development Team](https://www.youtube.com/watch?v=pqlWNihgdjI)
- **Speaker:** Clare Liguori, AWS · **Date:** 2026-08-28
- From completion to frontier development: 4.5× to 10×+.
- 1–2% hand-written code; hours-long parallel agents.
- Update job descriptions; invest in context, errors, MCP.
- Risk: too broad, too fast; re-norm PR review.
- **Keywords:** frontier development

### [Design at the Speed of Adjectives](https://www.youtube.com/watch?v=v42opQpCy60)
- **Speaker:** Paul Bakaus, Renaissance Geek, Inc. · **Date:** 2026-09-10
- Match inferred (Gemini §2).
- The PM → design → engineering waterfall collapses.
- No one-shot design; multi-shot with context.
- Impeccable commands (bolder, quieter, distill, polish, harden, overdrive).
- Craft still matters versus slop.
- **Keywords:** Impeccable, design engineering

### The State of AI in Software Development: Data from 400+ Orgs ([video](https://www.youtube.com/watch?v=Se8jHLliLXE))
- **Speaker:** Justin Reock, DX · **Date:** 2026-09-30
- Not covered in Gemini's answer (title only).

### From Raw Documents to AI-Ready Data ([video](https://www.youtube.com/watch?v=wzWNYDY7toc))
- **Speakers:** Leo Platzer & Jeff Koss · **Date:** 2026-10-05
- Not covered in Gemini's answer (title only).

### [An AI Future Without the Lock-In](https://www.youtube.com/watch?v=s-glGHAa1a4)
- **Speaker:** Remy Guercio, Tailscale · **Date:** 2026-10-11
- Token maxing with 1M windows.
- Lock-in at model, toolchain and agent layers.
- Velocity sickness: PR floods, conflicts, ownership loss.
- Keep architecture collaborative with shared specs.
- **Keywords:** lock-in, velocity sickness

### The Investor's Edge Lives in Their Head ([video](https://www.youtube.com/watch?v=UHbODjuviAU))
- **Speaker:** Anekha Sokhal, Moshi · **Date:** 2026-10-20
- Not covered in Gemini's answer (title only).

### Better AI Models Won't Fix Your Engineering Team ([video](https://www.youtube.com/watch?v=Ve2bAarPA2I))
- **Speaker:** Nicholas Arcolano, Jellyfish · **Date:** 2026-10-22
- Not covered in Gemini's answer (title only).

### [Can AI Understand a Distressed Credit?](https://www.youtube.com/watch?v=WOszaC1WWbQ)
- **Speaker:** Harneet Kaur, Axim Intelligence · **Date:** 2026-10-24
- Edge means knowing first, blind spots, sizing.
- Models disagree on outcomes (iHeartMedia).
- Layers: extraction, metrics (EBITDA → leverage), judgment.
- Connectors replicate; human expertise doesn't.
- **Keywords:** distressed credit, edge

### [I Don't Fear AI Slop. I Fear Untold Stories](https://www.youtube.com/watch?v=1et3Lb_KLQo)
- **Speaker:** Zack Proser, WorkOS · **Date:** 2026-11-02
- Content factories counter slop anxiety.
- Around 14 LLM iterations, then polish.
- Rubric: true, useful, beautiful, helpful.
- Turn expertise into reusable skills.
- **Keywords:** content factory

## Glossary
| Term | Definition |
|---|---|
| Frontier development | Agent-first engineering at 4.5–10× |
| Velocity sickness | Org strain from sudden output increases |
| Token maxing | Exploiting huge context windows |
| Edge | Investor's informational advantage |
| AI slop | Generic unguided output |

## Background and context
- Prompt engineering structures natural-language inputs to get specified outputs; context engineering manages the non-prompt and prompt contexts supplied to the model ([source](https://en.wikipedia.org/wiki/Prompt_engineering)).

## References
- Videos linked above (12).
- https://en.wikipedia.org/wiki/Prompt_engineering
- Gemini notebook `ca88c161-4633-44cf-a617-a23acb39a93c` (Nabat account)
- Index: [[README]]
