---
tags: [ai-engineer, agents, claude-agent-sdk, long-running, replay, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 16
parent: Agents in Production
videos: 9
notebook: 4a81fc46-7ac0-4914-9ca0-c997f5f76f7b
updated: 2026-11-07
---

# Claude Agent SDK & Production Agents

## TL;DR
- Give agents a computer (bash, files, search) and read transcripts to debug.
- Long runs (12h+) use agent teams and a generator/evaluator split.
- Record I/O at node boundaries for deterministic replay.
- Thin agents on a shared ontology-based semantic layer scale better than thick hand-wired agents.

## Talk notes

| Date | Talk |
|---|---|
| 2026-01-05 | [[Claude Agent SDK [Full Workshop] — Thariq Shihipar, Anthropic]] |
| 2026-05-18 | [[Anthropic Workshop - Build Agents That Run for Hours — Ash Prabaker & Andrew Wilson]] |
| 2026-06-26 | [[Agents in Production - How OpenGov Built and Scaled OG Assist - Gabe De Mesa, OpenGov]] |
| 2026-06-28 | [[Your Agent Failed in Prod. Good Luck Reproducing It. - Tisha Chawla & Susheem Koul, Microsoft]] |
| 2026-07-22 | [[Local Agentic Theory For Mobile Games — Shafik Quoraishee & Joanne Song, The New York Times]] |
| 2026-07-22 | [[Thinner Agents on a Smarter Substrate - The Ontology-based Semantic Layer — Emil Eifrem, Neo4j]] |
| 2026-09-10 | [[The Spatial Harness - Bringing Agents to the Canvas — Max Drake, tldraw]] |
| 2026-10-04 | [[We Built an AI Support Agent That Resolves 80% of Tickets — AssemblyAI]] |
| 2026-10-19 | [[Is the Agent Harness Dead? — Jediah Katz, SpaceXAI]] |

## Key ideas
1. **SDK primitives.** Related: [[Harness Engineering & Agent Surfaces]].
2. **Long-running.** Related: [[Parallel & Long-Running Agents]].
3. **Replay.** Related: [[Agent Observability]].
4. **Semantic layer.** Related: [[Context Graphs & Structured Retrieval]].

```mermaid
flowchart LR
  G[Generator agent] --> App[App build]
  App --> E[Evaluator agent, Playwright]
  E -->|feedback| G
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Speakers "unattributed" in Gemini; harness-future and loops sections mapped by inference.

### [Claude Agent SDK [Full Workshop]](https://www.youtube.com/watch?v=TqC1qOfiVcQ)
- **Speaker:** Thariq Shihipar, Anthropic · **Date:** 2026-01-05
- *Matched to this video by inference.*
- Read transcripts line by line; give agents computer tools; parallel sub-agents protect context; place verification deliberately.
- **Keywords:** agent loop

### [Anthropic Workshop: Build Agents That Run for Hours](https://www.youtube.com/watch?v=mR-WAvEPRwE)
- **Speaker:** Ash Prabaker & Andrew Wilson · **Date:** 2026-05-18
- From 20-min to 12h+ runs; agent teams; GAN-style generator/evaluator harness.
- **Keywords:** long-running agents

### [Agents in Production: How OpenGov Built and Scaled OG Assist](https://www.youtube.com/watch?v=4uFVSLgD2Q4)
- **Speaker:** Gabe De Mesa, OpenGov · **Date:** 2026-06-26
- Not covered in the notebook answer.

### [Your Agent Failed in Prod. Good Luck Reproducing It.](https://www.youtube.com/watch?v=Lc8zRh9muoY)
- **Speaker:** Tisha Chawla & Susheem Koul, Microsoft · **Date:** 2026-06-28
- Record envelopes at node boundaries; deterministic replay in CI turns failures into tests.
- **Keywords:** replay

### [Local Agentic Theory For Mobile Games](https://www.youtube.com/watch?v=418t26CVz-w)
- **Speaker:** Shafik Quoraishee & Joanne Song, The New York Times · **Date:** 2026-07-22
- On-device models: speed, privacy, offline; WCAG 2.2 for accessibility.
- **Keywords:** on-device

### [Thinner Agents on a Smarter Substrate: The Ontology-based Semantic Layer](https://www.youtube.com/watch?v=VGN22pPpb-8)
- **Speaker:** Emil Eifrem, Neo4j · **Date:** 2026-07-22
- Business + technical ontologies form a governed semantic layer under thin agents.
- **Keywords:** semantic layer

### [The Spatial Harness: Bringing Agents to the Canvas](https://www.youtube.com/watch?v=XWcXwnysmpY)
- **Speaker:** Max Drake, tldraw · **Date:** 2026-09-10
- Not covered in the notebook answer.

### [We Built an AI Support Agent That Resolves 80% of Tickets](https://www.youtube.com/watch?v=pyvRID_CZZU)
- **Speaker:** AssemblyAI · **Date:** 2026-10-04
- "Joey" support agent on the Agent SDK handles ~1,000 daily signups.
- **Keywords:** support agent

### [Is the Agent Harness Dead?](https://www.youtube.com/watch?v=7Y4sbZgBdnc)
- **Speaker:** Jediah Katz, SpaceXAI · **Date:** 2026-10-19
- *Matched to this video by inference.*
- Software factory: triage, cloud runs, before/after videos, auto PRs; predicts most work runs locally soon.
- **Keywords:** harness evolution

## Shared themes and disagreements
- Shared: harness quality and verification decide production success.

## Glossary
| Term | Definition |
|---|---|
| Agent SDK | Library exposing Claude Code's loop, tools and context management |

## Background and context
- The Claude Agent SDK provides Claude Code's tools, agent loop and context management in Python/TypeScript, with hooks, subagents, MCP, permissions and sessions ([Agent SDK overview](https://docs.claude.com/en/docs/agent-sdk/overview)).

## References
- Videos: [TqC1qOfiVcQ](https://www.youtube.com/watch?v=TqC1qOfiVcQ) · [mR-WAvEPRwE](https://www.youtube.com/watch?v=mR-WAvEPRwE) · [4uFVSLgD2Q4](https://www.youtube.com/watch?v=4uFVSLgD2Q4) · [Lc8zRh9muoY](https://www.youtube.com/watch?v=Lc8zRh9muoY) · [418t26CVz-w](https://www.youtube.com/watch?v=418t26CVz-w) · [VGN22pPpb-8](https://www.youtube.com/watch?v=VGN22pPpb-8) · [XWcXwnysmpY](https://www.youtube.com/watch?v=XWcXwnysmpY) · [pyvRID_CZZU](https://www.youtube.com/watch?v=pyvRID_CZZU) · [7Y4sbZgBdnc](https://www.youtube.com/watch?v=7Y4sbZgBdnc)
- https://docs.claude.com/en/docs/agent-sdk/overview
- Gemini notebook `4a81fc46-7ac0-4914-9ca0-c997f5f76f7b`
- Index: [[README]]
