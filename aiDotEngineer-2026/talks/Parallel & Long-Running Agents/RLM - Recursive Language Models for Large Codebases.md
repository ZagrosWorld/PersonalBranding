---
title: "RLM: Recursive Language Models for Large Codebases"
speaker: [Shashi]
company: Superagentic AI
date: 2026-07-12
url: https://www.youtube.com/watch?v=8oyalrfwgjw
batch: "Parallel & Long-Running Agents"
format: online-track talk + live demo (~17 min)
tags: [rlm, recursive-language-models, context-management, repl, monorepo, dspy, rlm-code, sandbox, observability]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Parallel & Long-Running Agents]]

# RLM: Recursive Language Models for Large Codebases — Shashi (Superagentic AI)

Coverage (audit 2026-11-07): all 366 caption segments, 0:00–17:28, read end to end from the saved JSON.

## TL;DR
- Coding agents work well on small repos, but "as the context grows the performance degrade", worst on monorepos.
- Existing fixes: grep-style search, semantic/local search, compression/summaries, memory products.
- **RLM thesis:** "externalize the context management into programmable execution environment". The repo is data; the model writes REPL code to inspect, slice and compute; it recursively calls `llm_query` on sub-questions; only bounded observations enter the main context.
- Superagentic's open-source **RLM Code** is a reference harness (Docker sandbox, local or cloud models, JSONL traces, TUI "research lab").
- Speaker's (unverified) claim: managed agents and Codex-style harnesses already use RLM-like patterns.

## The problem
Context rot on large codebases. A codebase "is not only just um the text, it is a structured data": directories, tests, imports, dependencies, configs ([5:16](https://youtu.be/8oyalrfwgjw?t=316)).

## Solution architecture
```mermaid
flowchart TD
  Q[User question] --> M[Root model]
  M -->|writes code| R[Python REPL in Docker sandbox<br/>repo loaded as data]
  R -->|bounded observation| M
  M -->|llm_query sub-question| S[Sub-model call<br/>recursion]
  S -->|answer| M
  M -->|budget: max steps, recursion depth| B{Done?}
  B -- no --> R
  B -- yes --> F[Final answer]
  R -. JSONL trace .-> O[Any observability platform]
```
Analogy ([3:10](https://youtu.be/8oyalrfwgjw?t=190)): a lead engineer on a new monorepo doesn't read line by line; they inspect, keep notes (the REPL is "kind of a notebook"), write scripts to search, and ask a specialist when stuck (that's `llm_query`, the recursion), then return "the clean note synthesis".

## Implementation details (demo)
- RLM Code runs an "RLM mode" that uses the paper's ideas as-is: recursive calls plus REPL execution ([7:50](https://youtu.be/8oyalrfwgjw?t=470)).
- Pluggable: local or cloud models, any observability framework, other frameworks ("padenti" in the transcript, likely PydanticAI, and Google ADK) (inferred spelling).
- CLI demo with Gemini: Docker container starts; model writes REPL code, builds evidence, calls `llm_query`, returns the answer; the run shows "two tool calls" and token use ([11:37](https://youtu.be/8oyalrfwgjw?t=697)).
- TUI: `connect` (provider + model), `doctor` health check, a per-run budget, max steps and recursion depth; the research lab shows rewards, the trajectory and start/end events ([12:29](https://youtu.be/8oyalrfwgjw?t=749)).
- Traces export as JSONL ([14:35](https://youtu.be/8oyalrfwgjw?t=875)).

## Additional source detail (audit)
- **Demo target** ([9:23](https://youtu.be/8oyalrfwgjw?t=563)–[10:40](https://youtu.be/8oyalrfwgjw?t=640)): the demo repo uses RLM Code's own source as the large codebase, with a README for running it against local models or Gemini.
- **Doctor warning** ([12:34](https://youtu.be/8oyalrfwgjw?t=754)): `doctor` showed warnings about other integrations (deep agents, ADK) that the speaker said weren't relevant to the demo.
- **Memory angle** ([2:58](https://youtu.be/8oyalrfwgjw?t=178)): he says externalized context "could be also be used as a memory layer" for coding agents.
- **Where RLM-like patterns show up** ([15:32](https://youtu.be/8oyalrfwgjw?t=932)–[17:10](https://youtu.be/8oyalrfwgjw?t=1030); speaker's claims, based partly on posts on X): Codex writing Python in a REPL to curate context (which he says he saw himself), Claude and Gemini managed agents, and dynamic workflows that spawn agents in separate sandboxes. He also says "some of the cloud code engineers from anthropic has accepted on X" that they used RLM concepts. None of this was shown or sourced in the talk.

## Numbers
Not stated beyond the demo's "two tool calls". No benchmark results are given in the talk. See the paper for those.

## What failed / tried first
The alternatives (grep, semantic search, compression, memory) are presented as the status quo that degrades on large contexts ([1:01](https://youtu.be/8oyalrfwgjw?t=61)). No failures of RLM itself are discussed.

## Lessons
- Treat RLM as a pattern, not a library: "RLM is a pattern and you can implement in your own ways" ([7:20](https://youtu.be/8oyalrfwgjw?t=440)).
- Good fits: root-cause analysis, onboarding to unfamiliar repos ([15:06](https://youtu.be/8oyalrfwgjw?t=906)).
- Your harness should capture the whole trajectory: planning, code, observation, sub-calls, budget, final output.
- Always set a budget (steps, depth) before a run.

## Quotes
- "you need to externalize the context management into programmable execution environment" ([2:05](https://youtu.be/8oyalrfwgjw?t=125))
- "rather than putting everything into the model's context create a separate dedicated environment" ([2:37](https://youtu.be/8oyalrfwgjw?t=157))
- "A lot of software factories concepts are probably using the RLMs but we are not sure yet." ([16:38](https://youtu.be/8oyalrfwgjw?t=998))

## Tools, papers, people
RLM paper (MIT and collaborators); author Omar (also author of DSPy), with official `rlm` and `rlm-minimal` repos and a DSPy RLM implementation; RLM Code (Superagentic AI, open source); Gemini; Docker; Codex; Claude and Gemini managed agents; Google ADK.

## Q&A
None (online track).

## Background
- Recursive Language Models paper: Zhang, Kraska, Khattab, "Recursive Language Models", arXiv:2512.24601 (MIT CSAIL). (Reference from my knowledge, not fetched this run; verify before citing.)

## Layered context for Mahdi
- **Reliable AI:** bounded observations + explicit budgets + full JSONL trajectories = auditable context handling.
- **Software factory:** RLM is a context subsystem for factory stages that touch big repos (RCA, migration planning). Pairs with [[Parallel & Long-Running Agents]] and [[Agent Context Management & Simulation]].
- **Personal brand:** a crisp explainer: the repo is data, and the model programs its own context.
- **Founder:** for the health app's research corpus (papers, transcripts), an RLM-style REPL over the archive beats stuffing summaries into one prompt.

## Key concepts
[[Recursive Language Models]] · [[Context rot]] · [[REPL as context]] · [[llm_query]] · [[Agent trajectory]]

## Open questions
- Cost and latency vs. grep-based harnesses on a real monorepo? (not covered)
- How to stop runaway recursion besides fixed depth? (not covered)

## References
- Talk: https://www.youtube.com/watch?v=8oyalrfwgjw
