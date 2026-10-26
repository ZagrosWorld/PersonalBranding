---
title: "Note: Agentic coding for modernization"
source: "[[sources/agentic-coding]]"
video: https://www.youtube.com/watch?v=PjrXaC5UsIw
channel: IBM Technology
category: "[[book/chapters/10-agentic-coding-and-specs]]"
pillars: [demo-vs-production, business-first-ai, leading-an-ai-team]
tags: [agentic-coding, legacy-modernization, java, strangler-pattern, shadow-testing, human-approval]
---

# Legacy modernization with agents: the problem is lost understanding, not old code

#agenticcoding #legacymodernization #java #stranglerpattern #shadowtesting #humanapproval

**Chapter:** [[book/chapters/10-agentic-coding-and-specs]] · **Pillars:** demo vs production, business first ai, leading an ai team
**Related:** [[notes/spec-driven-development]] · [[notes/codebase-not-ready-for-ai]] · [[notes/loop-engineering]] · [[research/agentic-coding]] · [[posts/agentic-coding]]

## Summary
A financial services firm with a large Java 8 monolith (accounts, loans, payments, reporting) needs real-time AI risk scoring. The real obstacle is lost understanding: tangled dependencies (two modules secretly sharing a table), framework gaps (Java 8 to 17), and undocumented external connections (credit bureaus, regulators). An AI development partner works in an iterative cycle: 1) analyze the codebase into a model of call paths and data flows, which surfaces an undocumented credit-check / watch-list / compliance order; 2) propose safe boundaries for extracting loan decisioning; 3) generate tests including edge cases; 4) developers review and approve; 5) run old and new side by side and flag any divergence. Safeguards: human approval, full Git history, no autonomous deployment.

## Key ideas
- **Lost understanding is the real legacy problem** (the iceberg below the visible code).
- **Three hard parts:** tangled dependencies, framework gaps, undocumented external connections.
- **Cycle:** analyze → find safe boundaries → generate tests → human review → run old and new in parallel → expand.
- **Tests around real behavior,** not assumed behavior: timeouts, partial failures, mid-process flags.
- **Parallel run:** same input to both services; any output difference is flagged with context.
- **Guardrails for regulated systems:** human approval, everything in Git, no autonomous deployment.
- The '60 to 70% of developer time on understanding' figure is unsourced in the video; the best-known study measured about 58% (see research).

## Diagrams
```mermaid
flowchart LR
  A[Analyze: call paths, data flows] --> B[Safe boundaries] --> T[Generate tests] --> R[Dev review + approve] --> P[Run old + new in parallel]
  P -->|diverges| F[Flag + fix]
  P -->|matches| E[Expand to next slice] --> A
```

## Notable quotes
- "lost understanding" [▶ 2:17](https://www.youtube.com/watch?v=PjrXaC5UsIw&t=137s)
- "no autonomous deployment" [▶ 9:19](https://www.youtube.com/watch?v=PjrXaC5UsIw&t=559s)

## Mahdi's angle (needs [FILL])
- Where is the 'iceberg' knowledge in your systems, and who still holds it? [FILL]
- Have you run old and new side by side in a migration? [FILL]

Source: [[sources/agentic-coding]] · Back to [[book/outline]]
