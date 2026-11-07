---
title: "Agents That Write Their Own Tools at Runtime"
speaker: ["Sandhya Subramani"]
company: AWS
date: 2026-10-04
url: https://www.youtube.com/watch?v=33Oct2hqGnk
batch: "Agent Runtimes & Architecture"
format: talk (~20 min) with live coding demos, no Q&A in captions
tags: [meta-tooling, strands-agents, runtime-tool-creation, meta-agents, multi-agent-patterns, evals, guardrails, self-healing]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Runtimes & Architecture]]

# Agents That Write Their Own Tools at Runtime — Sandhya Subramani (AWS)

Captions: "my name is Sandy and I work at AWS" ([5:12](https://youtu.be/33Oct2hqGnk?t=312)); full name per metadata. Caption issues: Strand(s) Agents ([5:09](https://youtu.be/33Oct2hqGnk?t=309)); "matter tooling" = meta tooling; "MCP AA" ≈ MCP, A2A; "hotel" ([18:25](https://youtu.be/33Oct2hqGnk?t=1105)) = OTel; "sub aent" = sub-agent. Framework history claims (internal three "years ago", TypeScript version written by the Python version, [19:35](https://youtu.be/33Oct2hqGnk?t=1175)–[19:53](https://youtu.be/33Oct2hqGnk?t=1193)) are hers, unverified. **Coverage:** all 507 available caption segments (0:01–20:19) read; caption-free 0:01–0:12 (intro), cause unknown, audio not checked. Screen not seen. No Q&A captioned (ends with "30 seconds to go", [20:19](https://youtu.be/33Oct2hqGnk?t=1219)).

## TL;DR
- Coding editors can write tools, but can agents "fix code at runtime" ([0:42](https://youtu.be/33Oct2hqGnk?t=42)) in production without restart?
- Demo 1: `agents.py` ([1:42](https://youtu.be/33Oct2hqGnk?t=102)) with only a system prompt and "three tools" ([1:54](https://youtu.be/33Oct2hqGnk?t=114)), empty tools folder. Asked for math, it creates a "math calculator" tool ([2:52](https://youtu.be/33Oct2hqGnk?t=172)) and uses it at runtime; asked to count characters, it writes a "character counter" ([4:13](https://youtu.be/33Oct2hqGnk?t=253)) — answered "28" for a random string ([4:32](https://youtu.be/33Oct2hqGnk?t=272)), then tested on three letters.
- Strands: open-source harness from AWS ([5:16](https://youtu.be/33Oct2hqGnk?t=316)); swap models without rewriting prompts/architecture; supports MCP, A2A; a few "lines of code" ([6:49](https://youtu.be/33Oct2hqGnk?t=409)) with a shell tool.
- Meta tooling recipe: system prompt describing a good tool (the `@tool` "decorator", [7:54](https://youtu.be/33Oct2hqGnk?t=474)), template, spec, storage location, and rule to "check if it" exists first ([9:06](https://youtu.be/33Oct2hqGnk?t=546)); three tools — editor, "the shell, and the load tool" ([5:51](https://youtu.be/33Oct2hqGnk?t=351)); `load_tools_from_directory=True` ([8:12](https://youtu.be/33Oct2hqGnk?t=492)) enables hot-loading. Use case: a domestic flight agent asked "India to Hong Kong" ([10:16](https://youtu.be/33Oct2hqGnk?t=616)) instead of a "two weeks" engineering turnaround ([10:34](https://youtu.be/33Oct2hqGnk?t=634)).
- Multi-agent patterns: "swarm" ([11:08](https://youtu.be/33Oct2hqGnk?t=668)), "graph" ([11:19](https://youtu.be/33Oct2hqGnk?t=679)) handoffs, workflows combining both. Demo 2 meta-agent: break into "two to four" sub-agents ([12:11](https://youtu.be/33Oct2hqGnk?t=731)); "Hawaii" itinerary ([12:47](https://youtu.be/33Oct2hqGnk?t=767)) → flight, activities, itinerary agents created via the editor and called. No "real-time information" tool yet ([13:39](https://youtu.be/33Oct2hqGnk?t=819)).
- "self-healing" ([14:29](https://youtu.be/33Oct2hqGnk?t=869)): in longer sessions it errors (needs a "max token" limit, [14:51](https://youtu.be/33Oct2hqGnk?t=891)), recognizes the error and fixes its tool/agent.
- "great responsibility" ([15:23](https://youtu.be/33Oct2hqGnk?t=923)): Strands has "eight" built-in evals ([15:33](https://youtu.be/33Oct2hqGnk?t=933)) — session goal achievement, trace helpfulness and faithfulness ("500 bucks" balance example, [15:55](https://youtu.be/33Oct2hqGnk?t=955)), tool choice and "right parameter" ([16:16](https://youtu.be/33Oct2hqGnk?t=976)), "inter agent" dependency, ordering and messages ([16:32](https://youtu.be/33Oct2hqGnk?t=992)–[16:53](https://youtu.be/33Oct2hqGnk?t=1013)).
- "Four different types of guard" rails ([17:27](https://youtu.be/33Oct2hqGnk?t=1047)): sandbox the code-execution environment (recent Strands feature, [17:56](https://youtu.be/33Oct2hqGnk?t=1076)), constrain tools/permissions, constrain who can ask what, observability (evals, OTel, telemetry, [18:25](https://youtu.be/33Oct2hqGnk?t=1105)).
- Arc: tools → agents → updating its own source code; the Python Strands "wrote by itself the TypeScript version" ([19:50](https://youtu.be/33Oct2hqGnk?t=1190)).

## Architecture
```mermaid
flowchart LR
  U[User request] --> A[Meta agent with system prompt template]
  A --> C{Tool exists}
  C -->|yes| USE[Use tool]
  C -->|no| ED[Editor writes tool or subagent file]
  ED --> LD[Load tool hot reload from directory]
  LD --> USE
  USE --> EV[Eight evals and traces]
  SB[Sandboxed code execution, permissions] --> ED
```

## Evidence
- Live demos with toy tools; no reliability metrics for generated tools.

## Lessons
- Runtime tool generation needs existence checks, sandboxed execution and tool-level evals before production.

## Quotes
- "great responsibility" ([15:23](https://youtu.be/33Oct2hqGnk?t=923)) — partial

## Q&A
None in captions.

## Our analysis: layered context for Mahdi
- Reliable AI: self-modifying agents sharpen the governance questions raised by the Jurassic Park and Docker runtime talks in this batch — generated tools widen the attack and error surface.
- Software factories: runtime tool forging is a factory that builds its own jigs; needs inspection stations.

## Key concepts
[[Meta tooling]] · [[Runtime tool generation]] · [[Meta agents]] · [[Strands Agents]] · [[Self-healing agents]] · [[Multi-agent patterns]] · [[Agent evals]]

## Open questions
- How are generated tools reviewed or versioned before reuse across sessions?

## References
- Talk: https://www.youtube.com/watch?v=33Oct2hqGnk
