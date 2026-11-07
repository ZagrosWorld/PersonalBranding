---
title: "Agents Are Where Microservices Were in 2015"
speaker: ["Roberto Milev", "Uday Kanagala"]
company: Navan
date: 2026-08-29
url: https://www.youtube.com/watch?v=32nrHU6zHU8
batch: "Agent Context Management & Simulation"
format: "two-speaker talk (~19 min, slides, no Q&A)"
tags: [reference-architecture, agent-runtime, memory, skills, observability, authorization, aws-agentcore]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Context Management & Simulation]]

# Agents Are Where Microservices Were in 2015 — Roberto Milev & Uday Kanagala (Navan)

He introduces himself as "Roberto Milev", the "chief architect at Navan" ([0:16](https://youtu.be/32nrHU6zHU8?t=16), [0:19](https://youtu.be/32nrHU6zHU8?t=19)), with Uday from the architecture team; Uday's surname comes from metadata.
- **Hand-over contradiction:** at the hand-over the second speaker says "Thanks, Rudra" ([6:44](https://youtu.be/32nrHU6zHU8?t=404)), and later hand-overs say "As Uday said" or "over to you, Uday". Who said which sections is partly unclear.
- **Caption renderings:** Nvono or Nvone for Navan, "auto traces" and "Hotel" for OTel, "Woody" (an earlier speaker; unclear).
- **Coverage:** all 490 available caption segments read (0:01–19:27). Caption-free stretches: 0:01–0:13 and 19:09–19:27 (music and applause in the surrounding captions); cause unknown, not audio-checked. No Q&A.

## TL;DR
- Navan is a "travel and expense" company ([0:25](https://youtu.be/32nrHU6zHU8?t=25)). Microservices analogy: the "bandwagon" ([0:47](https://youtu.be/32nrHU6zHU8?t=47)) and the monolith quote ([1:21](https://youtu.be/32nrHU6zHU8?t=81)); a "reference architecture is emerging" ([1:41](https://youtu.be/32nrHU6zHU8?t=101)).
- **Runtime:** agents are "stateful" ([2:42](https://youtu.be/32nrHU6zHU8?t=162)). On AWS they use "agent core runtime" ([3:29](https://youtu.be/32nrHU6zHU8?t=209)), plus their own session persistence and "rehydration" ([3:36](https://youtu.be/32nrHU6zHU8?t=216)). Runtimes are "framework agnostic" ([3:50](https://youtu.be/32nrHU6zHU8?t=230)). A cloud comparison is behind a "QR code" ([3:13](https://youtu.be/32nrHU6zHU8?t=193)).
- **Memory:** from "rag" ([4:04](https://youtu.be/32nrHU6zHU8?t=244)) to managed pipelines ("ingestion" [4:28](https://youtu.be/32nrHU6zHU8?t=268), extraction, consolidation, retrieval); short-term, long-term and "episodic" ([4:50](https://youtu.be/32nrHU6zHU8?t=290)) memory on AgentCore Memory.
- **Context:** skills as a "unit" of context ([5:35](https://youtu.be/32nrHU6zHU8?t=335)), instructions plus tools, "pluggable" and testable ([6:06](https://youtu.be/32nrHU6zHU8?t=366)), using "progressive disclosure" ([6:25](https://youtu.be/32nrHU6zHU8?t=385)).
- **Observability:** agent logs are "too much to consume" ([7:20](https://youtu.be/32nrHU6zHU8?t=440)). Use Claude-style "hooks" ([7:34](https://youtu.be/32nrHU6zHU8?t=454)) at "pre-tool and post-tool" ([7:45](https://youtu.be/32nrHU6zHU8?t=465)) to emit "auto traces" ([8:04](https://youtu.be/32nrHU6zHU8?t=484)) carrying goal, reasons, "belief" state ([8:54](https://youtu.be/32nrHU6zHU8?t=534)) and a "confidence score" ([9:07](https://youtu.be/32nrHU6zHU8?t=547)). An "inferred" answer ([9:16](https://youtu.be/32nrHU6zHU8?t=556)) flags it for human review.
- **Testing:** who is "100%" confident ([9:36](https://youtu.be/32nrHU6zHU8?t=576))? Agents are "non-deterministic" ([9:51](https://youtu.be/32nrHU6zHU8?t=591)). Trajectory evaluation from "research papers" ([10:33](https://youtu.be/32nrHU6zHU8?t=633)) measures how far along the "trajectory" toward the goal the agent got ([11:05](https://youtu.be/32nrHU6zHU8?t=665)).
- **Guardrails and authz:** a "governance" layer ([12:36](https://youtu.be/32nrHU6zHU8?t=756)). Agents act "on behalf" of users ([12:58](https://youtu.be/32nrHU6zHU8?t=778)), e.g. "book me a flight whenever it's cheaper than $200" ([13:05](https://youtu.be/32nrHU6zHU8?t=785)), which requires "fine-grained" authorization ([13:27](https://youtu.be/32nrHU6zHU8?t=807)) checked at pre/post tool.
- **Orchestration:** the "orchestration wars" ([13:58](https://youtu.be/32nrHU6zHU8?t=838)). Navan uses a "single master" agent ([14:22](https://youtu.be/32nrHU6zHU8?t=862)) with progressively loaded skills and sub-agents, and "A2A" ([15:06](https://youtu.be/32nrHU6zHU8?t=906)) across team boundaries.
- **Maturity map:**
  - Solved: runtime ("brute-force" scaling [15:49](https://youtu.be/32nrHU6zHU8?t=949)), memory, MCP as "de facto" ([16:10](https://youtu.be/32nrHU6zHU8?t=970)).
  - In progress: "OTEL" for agents ([16:43](https://youtu.be/32nrHU6zHU8?t=1003)), testing, orchestration (don't "over-engineer" [17:30](https://youtu.be/32nrHU6zHU8?t=1050)).
  - Unsolved: "cost" ([17:55](https://youtu.be/32nrHU6zHU8?t=1075)), with vendors seen as wanting more token spend; replay and debugging ("Woody" [18:20](https://youtu.be/32nrHU6zHU8?t=1100)); standards ("Hotel" [18:49](https://youtu.be/32nrHU6zHU8?t=1129), A2A young).

## Architecture
```mermaid
flowchart TD
  U[User request] --> M[Single master agent]
  M --> SK[Skills units of context progressive]
  M --> SUB[Subagents]
  M --> RT[AgentCore runtime sessions rehydration]
  M --> MEM[Memory short long episodic]
  M --> HK[Pre and post tool hooks]
  HK --> GR[Guardrails fine grained authz]
  HK --> OT[OTel traces goal belief confidence]
  M --> A2A[A2A to other team agents]
```

## Evidence
- Architecture survey. No metrics despite "a lot of tokens per day".

## Lessons
- Perfect one loop before multi-agent. Put authorization and telemetry at tool hooks. Treat skills as testable context units.

## Quotes
- "agents are stateful by nature" ([2:42](https://youtu.be/32nrHU6zHU8?t=162))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Software factories:** a useful layered checklist (runtime, memory, context, ops, orchestration) that maps well onto factory infrastructure. Its maturity claims are opinion.
- **Reliable AI:** "on behalf of" authorization is the underexplored problem here.

## Key concepts (prospective pages)
[[Agent reference architecture]] · [[Agent runtime]] · [[Skills as context units]] · [[Delegated authorization]] · [[Trajectory evaluation]] · [[Tool hooks]]

## Open questions
- How is the "confidence score" computed?

## References
- Talk: https://www.youtube.com/watch?v=32nrHU6zHU8
