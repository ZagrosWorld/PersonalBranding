---
title: "Note: Spec-driven development"
source: "[[sources/spec-driven-development]]"
video: https://www.youtube.com/watch?v=mViFYTwWvcM
channel: IBM Technology
category: "[[book/chapters/10-agentic-coding-and-specs]]"
pillars: [evals-and-reliability, leading-an-ai-team]
tags: [spec-driven-development, vibe-coding, sdlc, requirements, spec-kit, tdd]
---

# Spec-driven development: make the spec the main artifact, not the prompt

#specdrivendevelopment #vibecoding #sdlc #requirements #speckit #tdd

**Chapter:** [[book/chapters/10-agentic-coding-and-specs]] · **Pillars:** evals and reliability, leading an ai team
**Related:** [[notes/agentic-coding]] · [[notes/loop-engineering]] · [[notes/mattpocock-skills-workflow]] · [[research/spec-driven-development]] · [[posts/spec-driven-development]]

## Summary
Vibe coding means prompting for an implementation and iterating until it looks right. It's great for prototypes, but results vary run to run and it skips the software lifecycle. Spec-driven development prompts for behavior and constraints instead. The spec becomes a contract that produces requirements; once approved, those become a design document with to-dos, and only then does the agent implement. It flips the order from code-then-docs, and goes further than test-driven development. Example: a /login feature spec with a POST endpoint, user and pass fields, a failure code, and test cases such as valid credentials returning 200.

## Key ideas
- **Vibe coding:** prompt → code → re-prompt until it looks right. Fast, but non-deterministic and hard to explain.
- **SDD:** prompt for behavior and constraints → requirements → design + to-dos → implement → test.
- **Approval gates** before any code is written; editing a spec is cheap.
- **Order:** traditional = code then docs; TDD = tests then code; SDD = spec → design → code.
- **Less ambiguity for coding agents;** the spec drives implementation, tests and docs.

## Diagrams
```mermaid
flowchart LR
  P[Prompt: behavior + constraints] --> R[Requirements] -->|approve| D[Design + to-dos] -->|approve| I[Agent implements] --> T[Tests from spec]
  R -->|edit| P
```

```mermaid
flowchart LR
  subgraph Vibe
    V1[Prompt] --> V2[Code] --> V3[Re-prompt] --> V2
  end
```

## Notable quotes
- "We might get a different result every time" [▶ 2:18](https://www.youtube.com/watch?v=mViFYTwWvcM&t=138s)
- "less ambiguity for our coding agents" [▶ 8:22](https://www.youtube.com/watch?v=mViFYTwWvcM&t=502s)

## Mahdi's angle (needs [FILL])
- What's the smallest spec your team would accept before agent coding starts? [FILL]

Source: [[sources/spec-driven-development]] · Back to [[book/outline]]
