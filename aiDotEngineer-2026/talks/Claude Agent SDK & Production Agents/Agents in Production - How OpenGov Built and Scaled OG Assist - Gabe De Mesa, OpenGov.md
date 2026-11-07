---
title: "Agents in Production: How OpenGov Built and Scaled OG Assist"
speaker: ["Gabe de Mesa"]
company: OpenGov
date: 2026-06-26
url: https://www.youtube.com/watch?v=4uFVSLgD2Q4
batch: "Claude Agent SDK & Production Agents"
format: recorded talk (~18 min, slides and product screen recordings, no Q&A)
tags: [effect-ts, custom-agent-loop, a2a, human-in-the-loop, sandboxing, rolling-summary, tracing, govtech]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Claude Agent SDK & Production Agents]]

# How OpenGov Built and Scaled OG Assist — Gabe de Mesa (OpenGov)

He introduces himself as "Gabe de Mesa", an engineer at OpenGov on the AI agents team ([0:01](https://youtu.be/4uFVSLgD2Q4?t=1)). Captions also write "OG Assistant" and "Ogie Assist" for OG Assist. **Coverage:** all 469 available caption segments read (0:01–18:26). No caption-free stretches of 10 s or more. It is a solo pre-recorded talk with no Q&A, and no scale numbers (users, traffic, accuracy) are given despite the title.

## TL;DR
- OpenGov sells government "ERP" software ([2:16](https://youtu.be/4uFVSLgD2Q4?t=136)): budgeting, procurement, asset management, permitting. It was founded "14 years ago" ([2:23](https://youtu.be/4uFVSLgD2Q4?t=143)). OG Assist is a button across all products, and each product team contributes tools and skills.
  - Demos: asking about utility-billing "rate codes" ([2:58](https://youtu.be/4uFVSLgD2Q4?t=178)); a front-end capability to read the screen and "highlight" next steps ([4:11](https://youtu.be/4uFVSLgD2Q4?t=251)).
- The "big bet on effect" ([1:14](https://youtu.be/4uFVSLgD2Q4?t=74)), the Effect TypeScript library (schema, errors, logging, tracing). They moved off "LangGraph" ([5:52](https://youtu.be/4uFVSLgD2Q4?t=352)) to their own Effect-native agent loop built on the "Effect AI" package ([6:56](https://youtu.be/4uFVSLgD2Q4?t=416)). Dependency injection lets them hot-swap the language model.
- A2A (Google's protocol) is used as the internal front-end/back-end contract, modelled as an "agent card" ([8:18](https://youtu.be/4uFVSLgD2Q4?t=498)); "A2UI" was mentioned ([9:02](https://youtu.be/4uFVSLgD2Q4?t=542)).
- "Shipping is the start, not the finish" ([9:20](https://youtu.be/4uFVSLgD2Q4?t=560)): "thumbs up" and down feedback ([9:37](https://youtu.be/4uFVSLgD2Q4?t=577)), plus automated evals in "CI" against real completions ([9:58](https://youtu.be/4uFVSLgD2Q4?t=598)), e.g. whether it hit the expected tools.
- The loop is "deterministically" interrupted for tool approvals ([10:35](https://youtu.be/4uFVSLgD2Q4?t=635)), with accept/reject on mutating operations.
- Ephemeral "sandboxes on demand" ([11:33](https://youtu.be/4uFVSLgD2Q4?t=693)) for code and files; demo: a generated "PDF" ([12:04](https://youtu.be/4uFVSLgD2Q4?t=724)).
- Long context: "rolling summarization" ([12:53](https://youtu.be/4uFVSLgD2Q4?t=773)) plus recent messages, with recall over the summary.
- Generative UI: a registered form primitive rendered at runtime ([14:24](https://youtu.be/4uFVSLgD2Q4?t=864)).
- "You can't scale what you can't see" ([14:53](https://youtu.be/4uFVSLgD2Q4?t=893)): Effect functions emit "spans" automatically ([15:15](https://youtu.be/4uFVSLgD2Q4?t=915)) for cross-service traces.
- Tools and toolkits come from the Effect docs "dad jokes" example ([17:01](https://youtu.be/4uFVSLgD2Q4?t=1021)). Internally the team uses Claude and "Cursor" ([17:50](https://youtu.be/4uFVSLgD2Q4?t=1070)).

## Architecture
```mermaid
flowchart LR
  UI[OG Assist button in each product] --> A2A[A2A agent card contract]
  A2A --> LOOP[Effect native agent loop]
  LOOP --> LM[Language model injected]
  LOOP --> TK[Product team toolkits and skills]
  LOOP --> HITL[Approval interrupt for mutations]
  LOOP --> SB[Ephemeral sandbox]
  LOOP --> SUM[Rolling summary memory]
  LOOP --> TR[Effect spans traces]
  FB[Thumbs feedback and CI evals] --> LOOP
```

## Evidence
- Product screen recordings and code from the Effect docs. No metrics, benchmarks or failure stories are given.

## Lessons
- Owning the loop gives control over tracing and concurrency. A typed protocol spec aligns front-end and back-end teams. Make approval gates deterministic, not model-decided.

## Quotes
- "Shipping is the start, not the finish." ([9:20](https://youtu.be/4uFVSLgD2Q4?t=560))
- "You can't scale what you can't see." ([14:53](https://youtu.be/4uFVSLgD2Q4?t=893))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Reliable AI:** the deterministic HITL interrupt and CI evals are solid but generic. The talk is light on evidence, with no eval sizes or results, so treat it as an architecture sketch.
- **Public-sector angle:** accountability for government users makes explicit approval gates more than a UX choice, a useful parallel for library systems.

## Key concepts (prospective pages)
[[Effect TS]] · [[Custom agent loop]] · [[A2A protocol]] · [[Deterministic approval interrupt]] · [[Rolling summarization]] · [[Generative UI]]

## Open questions
- What scale (tenants, requests) does "scaled" refer to? How are product teams' tools governed?

## References
- Talk: https://www.youtube.com/watch?v=4uFVSLgD2Q4
