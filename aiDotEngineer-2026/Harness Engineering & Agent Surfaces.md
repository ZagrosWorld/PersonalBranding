---
tags: [ai-engineer, agents, harness-engineering, acp, agent-ux, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 05
parent: Agents in Production
videos: 11
notebook: 9e782799-a7dc-40be-beab-24674a7c018b
updated: 2026-11-07
---

# Harness Engineering & Agent Surfaces

## TL;DR
- The harness (tools, loop, environment, logs) often matters more than the model. Humans steer and agents execute.
- Code becomes a compiled artifact of prompts and specs. Engineers become "token billionaires" directing massive token spend.
- Agents need surfaces beyond chat: canvases, editors via ACP, HTML-as-video, and agent-experience (AX) design.
- The log is the agent: whoever owns the session log owns the state, which creates lock-in.

## Talk notes
> 11 talks · all 11 transcripts fetched; each talk has a deep note in `talks/Harness Engineering & Agent Surfaces/`.

| Talk | Speaker (from metadata title) | Note |
|---|---|---|
| Harness Engineering: How to Build Software When Humans Steer, Agents Execute | Ryan Lopopolo, OpenAI | [[Harness Engineering - Humans Steer, Agents Execute]] |
| Agents need more than a chat | Jacob Lauritzen, CTO Legora | [[Agents Need More Than a Chat - Legora]] |
| Agents for Everything Else | swyx | [[Agents for Everything Else - swyx]] |
| Agents on the Canvas in tldraw | Steve Ruiz, tldraw | [[Agents on the Canvas in tldraw]] |
| Why your agents need decision traces, not just documents | Zach Blumenfeld, Neo4j | [[Decision Traces, Not Just Documents - Context Graphs]] |
| The Log Is The Agent | Ishaan Sehgal, Omnara | [[The Log Is the Agent - Omnara]] |
| What if the harness mattered more than the model? | Aditya Bhargava, Etsy | [[What If the Harness Mattered More Than the Model - Agency]] |
| Building an ACP-Compatible Agent Live | Bennet Fenner, Zed | [[Building an ACP-Compatible Agent Live - Zed]] |
| Agents Need Receipts, Not More Tool Calls | Armanas Povilionis, Alithea Bio | [[Agents Need Receipts, Not More Tool Calls - Froglet]] |
| Your Agents Need a Save Button | Hamza Tahir, ZenML | [[Your Agents Need a Save Button - Kitaru]] |
| HTML Is All Agents Need | James Russo, HeyGen | [[HTML Is All Agents Need - HyperFrames]] |

## Key ideas
1. **Harness over model.** Related: [[Agent Sandboxes & Harnesses]], [[Agent Runtimes & Architecture]], [[Software Factories]].
2. **Standard editor↔agent protocol (ACP).** Related: [[Coding Agents in Practice]], [[Enterprise Readiness & Agent Costs]].
3. **Beyond chat UX.** Related: [[Agent UX & Missing Layers]], [[MCP Apps & Generative UI]].
4. **Logs, traces and receipts as state.** Related: [[Durable Agents & Workflows]], [[Pull Requests & Decision Records]], [[Agent Observability]].

```mermaid
flowchart LR
  H[Human steers: specs, prompts] --> HR[Harness: tools, loop, env]
  HR --> M[Model]
  HR --> LOG[(Session log = agent state)]
  HR -->|ACP JSON-RPC| ED[Editors: Zed, 40+ clients]
  HR --> SURF[Surfaces: canvas, HTML video, AX]
  LOG --> R[Receipts / decision traces / save points]
```

## Per-video notes
> Speakers and dates come from YouTube metadata. The Gemini answer covered 6 of the 11 videos.

### [Harness Engineering: How to Build Software When Humans Steer, Agents Execute](https://www.youtube.com/watch?v=am_oeAoUhew)
- **Speaker:** Ryan Lopopolo (OpenAI) · **Date:** 2026-04-16
- "Token billionaire" engineers; code as a compiled artifact; humans steer, agents execute.
- **Keywords:** harness engineering, token spend

### [Agents need more than a chat](https://www.youtube.com/watch?v=XNtkiQJ49Ps)
- **Speaker:** Jacob Lauritzen (CTO, Legora) · **Date:** 2026-04-22
- Matched by inference: the "beyond chat / AX" section. Agent experience needs richer, task-specific surfaces.
- **Keywords:** AX, agent UI

### [Agents for Everything Else](https://www.youtube.com/watch?v=zepu8Kk6FBQ)
- **Speaker:** swyx · **Date:** 2026-04-30 · Not covered in the notebook answer.

### [Agents on the Canvas in tldraw](https://www.youtube.com/watch?v=sPUjIBH5Cwg)
- **Speaker:** Steve Ruiz (tldraw) · **Date:** 2026-05-01 · Not covered in the notebook answer.

### [Why your agents need decision traces, not just documents](https://www.youtube.com/watch?v=B9h9ovW5H9U)
- **Speaker:** Zach Blumenfeld (Neo4j) · **Date:** 2026-05-29 · Not covered in the notebook answer.

### [The Log Is The Agent](https://www.youtube.com/watch?v=UPwGaM2MKHY)
- **Speaker:** Ishaan Sehgal (Omnara) · **Date:** 2026-06-25
- The session log is the agent's real state. Owning it means portability; not owning it means lock-in.
- **Keywords:** session log, lock-in

### [What if the harness mattered more than the model?](https://www.youtube.com/watch?v=2e9ANoOEn28)
- **Speaker:** Aditya Bhargava (Etsy) · **Date:** 2026-07-07
- Introduces Agency, a language/DSL for defining agent harnesses. Harness design drives results more than model choice.
- **Keywords:** agency lang, harness

### [Building an ACP-Compatible Agent Live](https://www.youtube.com/watch?v=HsxQICTLF84)
- **Speaker:** Bennet Fenner (Zed) · **Date:** 2026-07-08
- Builds an agent live over the Agent Client Protocol (JSON-RPC); 40+ clients support it (speaker figure).
- **Keywords:** ACP, Zed, JSON-RPC

### [Agents Need Receipts, Not More Tool Calls](https://www.youtube.com/watch?v=Fu45geO3zX8)
- **Speaker:** Armanas Povilionis (Alithea Bio) · **Date:** 2026-07-18 · Not covered in the notebook answer.

### [Your Agents Need a Save Button](https://www.youtube.com/watch?v=bZISsg7H7DA)
- **Speaker:** Hamza Tahir (ZenML) · **Date:** 2026-07-18 · Not covered in the notebook answer.

### [HTML Is All Agents Need](https://www.youtube.com/watch?v=Cz4v1WHVyZc)
- **Speaker:** James Russo (HeyGen) · **Date:** 2026-07-21
- Hyperframes: video authored as HTML. A frozen browser clock gives deterministic frame rendering.
- **Keywords:** HTML video, deterministic rendering

## Shared themes and disagreements
- **Shared:** invest in the harness, logs and surfaces, not just the model.
- **Tension:** open protocols (ACP) vs. vendor-owned logs and sessions (lock-in).

## Glossary
| Term | Definition |
|---|---|
| Harness | Everything around the model: tools, loop, context, environment |
| ACP | Agent Client Protocol, a standard for editor↔agent communication |
| AX | Agent experience, i.e. UX designed for and with agents |
| Token billionaire | An engineer directing very large token spend |

## Background and context
- The Agent Client Protocol standardizes communication between code editors and coding agents, similar to how LSP did for language servers. Local agents run as editor subprocesses using JSON-RPC over stdio, and remote agents use HTTP/WebSocket ([agentclientprotocol.com](https://agentclientprotocol.com)).
- ACP reuses MCP's JSON representations where possible, and uses Markdown as its default user-readable text format ([agentclientprotocol.com](https://agentclientprotocol.com)).

## References
- Videos: [am_oeAoUhew](https://www.youtube.com/watch?v=am_oeAoUhew) · [XNtkiQJ49Ps](https://www.youtube.com/watch?v=XNtkiQJ49Ps) · [zepu8Kk6FBQ](https://www.youtube.com/watch?v=zepu8Kk6FBQ) · [sPUjIBH5Cwg](https://www.youtube.com/watch?v=sPUjIBH5Cwg) · [B9h9ovW5H9U](https://www.youtube.com/watch?v=B9h9ovW5H9U) · [UPwGaM2MKHY](https://www.youtube.com/watch?v=UPwGaM2MKHY) · [2e9ANoOEn28](https://www.youtube.com/watch?v=2e9ANoOEn28) · [HsxQICTLF84](https://www.youtube.com/watch?v=HsxQICTLF84) · [Fu45geO3zX8](https://www.youtube.com/watch?v=Fu45geO3zX8) · [bZISsg7H7DA](https://www.youtube.com/watch?v=bZISsg7H7DA) · [Cz4v1WHVyZc](https://www.youtube.com/watch?v=Cz4v1WHVyZc)
- https://agentclientprotocol.com
- Gemini notebook `9e782799-a7dc-40be-beab-24674a7c018b`
- Index: [[README]]
