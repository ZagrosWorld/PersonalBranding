---
tags: [ai-engineer, agents, edge-ai, google, event-sourcing, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 02
parent: Agents in Production
videos: 10
notebook: f68724a2-a944-47f3-8d34-c60c8d476313
updated: 2026-11-03
---

# Agents at Scale (Google & Edge)

## TL;DR
- Engineers move from "traffic controller" (owning every line of control flow) to "dispatcher" (setting goals for agents).
- "Text is the new state": evals replace most unit tests, and systems must recover from failures instead of restarting.
- Edge runtimes such as LiteRT and MediaPipe run small models on-device for latency, privacy and offline use.
- Document context layers (LlamaIndex) and event-sourced harnesses carry state and context at scale.
- Vertical agents (video editing, personalized websites) run in sandboxes with skills, on real data.

## Key ideas

### 1. From traffic controller to dispatcher
Agents define their own execution paths, so engineering moves to goals, verification and recovery. Principles from the talk: trust but verify, don't fight the model, design for recovery, and build to delete. Related: [[Agentic Engineering Practice]], [[Agent Design Pitfalls & Perception]].

### 2. Evals over unit tests
LLMs are non-deterministic, so golden datasets built with subject-matter experts and continuous scoring become the test suite. Related: [[Evaluating Shipped Agents]], [[LLM-as-Judge & Eval Basics]].

### 3. Edge and on-device agents
On-device models bring latency, privacy, offline and cost benefits. System-level GenAI (2-5B parameter models built into the OS) sits alongside app-specific small models. NPUs need ahead-of-time compilation. Related: [[Small & On-Device Models]], [[Gemini Multimodal & On-Device]].

### 4. Event logs as the agent's database
Event streams act as a persistent real-time database. Pauses, heartbeats and scheduled events are just more appended control events. Related: [[Durable Agents & Workflows]], [[GTM & Event-Driven Agents]].

### 5. Document context layer
Repeatable document workflows (invoices, claims, KYC) need tuned pipelines, not free-roaming agents. Related: [[Context Graphs & Structured Retrieval]], [[Open RAG & Personalization]].

```mermaid
flowchart LR
  G[Goal] --> A[Agent loop: LLM + tools + context]
  A --> E[(Event log / stream)]
  E --> A
  A --> C[Document context layer]
  A --> S[Sandbox + skills]
  A --> V[Evals: golden datasets]
  V -->|regressions| A
  subgraph Deployment
    Cloud[Cloud / DeepMind stack]
    Edge[On-device: LiteRT, MediaPipe, Gemma]
  end
  A --> Deployment
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Gemini's section titles and names were loose, so mappings below are by topic.

### [Building Conversational Agents](https://www.youtube.com/watch?v=cVzf49yg0D8)
- **Speakers:** Thor Schaeff & Philipp Schmid (Google DeepMind) · **Date:** 2026-04-30
- The notebook answer had no section for this video. Nothing beyond the metadata is recorded here.
- **Keywords:** conversational agents, Google DeepMind

### [TLMs: Tiny LLMs and Agents on Edge Devices with LiteRT-LM](https://www.youtube.com/watch?v=BKWpYIWvAo4)
- **Speaker:** Cormac Brick (Google) · **Date:** 2026-05-03
- Edge LLMs give low latency (key for live voice translation), privacy, offline use and lower cloud cost.
- LiteRT (formerly TensorFlow Lite) and the MediaPipe LLM runtime power on-device features on Android, iOS, web and IoT.
- System-level GenAI (2-5B models in the OS) sits alongside smaller app-specific models.
- CPU and GPU run natively. NPUs need AOT compilation.
- **Keywords:** LiteRT, MediaPipe, edge AI, Gemma, NPU

### [Make your own event-sourced agent harness using stream processors](https://www.youtube.com/watch?v=vi-2nasppAg)
- **Speaker:** Jonas Templestein (Iterate) · **Date:** 2026-05-14
- The agent event log doubles as a real-time database, which makes debugging and state reconstruction easy.
- Uniform web standards and event payloads, with no hard-coded connector kludges.
- Stream processors run small JS/TS snippets embedded in events (e.g. auto-responders, routing rules).
- Pauses, heartbeats and scheduled future events are all appended control events.
- **Keywords:** event sourcing, stream processing, harness, TypeScript

### [How Google DeepMind Runs Agents at Scale](https://www.youtube.com/watch?v=7gujZrJ9L5I)
- **Speakers:** KP Sawhney & Ian Ballantyne (Google DeepMind) · **Date:** 2026-05-24
- Internal DeepMind agent stacks and developer tooling, including the Antigravity environment.
- Specialized sub-agents work in parallel on different development tracks.
- The human is a "supervisor on a digital assembly line", steering agents and agent-to-agent communication.
- **Keywords:** Antigravity, multi-agent, supervision

### [Why (Senior) Engineers Struggle to Build AI Agents](https://www.youtube.com/watch?v=3_gYbhABcAE)
- **Speaker:** Philipp Schmid (Google DeepMind) · **Date:** 2026-05-30
- Shift from traffic controller to dispatcher.
- "Text is our new state": design error handling and recovery instead of restarting workflows.
- Unit tests aren't enough for non-deterministic systems, so use evals.
- Principles: trust but verify, don't fight the model, design for recovery, build to delete.
- **Keywords:** evals, non-determinism, recovery, agent design

### [Agents Building Agents](https://www.youtube.com/watch?v=aHhB3sjGjkI)
- **Speaker:** Alfonso Graziano (Nearform) · **Date:** 2026-06-28
- An agent is an LLM "brain" plus tools and context in a loop.
- Failure modes: non-determinism, latency, cost, hallucination, poor performance on live data.
- Golden datasets built with SMEs drive systematic evaluation.
- Observability plus eval pipelines let coding agents detect and patch production bugs.
- **Keywords:** golden dataset, coding assistants, spec development, observability

### [Building an Agentic Video Editor for Mass Consumer](https://www.youtube.com/watch?v=pPj_tjlvYjA)
- **Speaker:** Ekaterina Deyneka (Reelful) · **Date:** 2026-08-18
- Automates post-production: cutting pauses, assembling clips, b-roll, captions, music.
- Prompt plus media go to a remote sandbox running an agent with editing skills, mirroring coding-agent infrastructure.
- Edits real footage from a user-approved creative plan instead of generating video from scratch.
- Mobile-first, with templates and a familiar timeline editor.
- **Keywords:** video editing agent, sandbox, skills, mobile-first

### [Agentic Sites: Building Hyper Personalized Websites](https://www.youtube.com/watch?v=jebp4V0vh30)
- **Speaker:** Carlos Sanchez (Adobe) · **Date:** 2026-08-29
- Agentic sites read real-time intent, browsing behavior and goals to personalize pages on the fly.
- Built on Adobe Experience Manager to lift engagement and conversion.
- Multi-model architecture assembles bespoke pages for what the user wants to do or buy.
- **Keywords:** hyperpersonalization, AEM, agentic web

### [Building the Document Context Layer for AI Agents](https://www.youtube.com/watch?v=RQi7x-navxU)
- **Speaker:** Jerry Liu (LlamaIndex) · **Date:** 2026-09-23
- How far agents get tracks how well context is injected.
- RAG in 2026 means agent harnesses plus document context layers.
- Document stores let agents manage, version and operate over large enterprise corpora.
- Invoices, claims and KYC need structured pipelines tuned for cost and accuracy.
- **Keywords:** document context layer, RAG, LlamaIndex, document workflows

### [Agent Speedrun](https://www.youtube.com/watch?v=YXiLj4tJt5A)
- **Speakers:** Elizabeth Fuentes Leone & Sandhya Subramani (AWS) · **Date:** 2026-10-11
- Matched to Gemini's "loops, hooks and steering" workshop section ("Ellie"); the mapping is inferred.
- Core primitives: agent loops, execution hooks, skill injection, model steering.
- Session management and deployment patterns for production agent cores.
- Master the basic loops before adopting advanced eval frameworks.
- **Keywords:** agent loop, hooks, steering, sessions

## Shared themes and disagreements
- **Shared:** goal-driven autonomy over hard-coded logic, evals over unit tests, and context/state management as the main bottleneck.
- **Disagreement:** general long-horizon agents vs. specialized, tuned document pipelines (LlamaIndex). Also OS-level system models vs. app-level edge runtimes.

## Glossary
| Term | Definition |
|---|---|
| Agentic loop | The cycle in which the LLM reasons, calls tools, reads feedback and picks the next step |
| Golden dataset | Curated inputs, expected outputs and test cases built with SMEs |
| LiteRT | Google's on-device inference runtime, formerly TensorFlow Lite |
| Event sourcing | Storing every change as an ordered sequence of events |
| Document context layer | Parsers, stores and retrieval that feed documents to agents |
| Agent skills | Modular domain rules and routines given to an agent |
| System-level GenAI | 2-5B parameter models shipped inside the OS |

## Background and context
- **Event sourcing:** every change to application state is captured as an event object and stored in sequence, so the log can rebuild past states, answer temporal queries and replay events ([Martin Fowler, Event Sourcing](https://martinfowler.com/eaaDev/EventSourcing.html)).
- **Replay and side effects:** replaying events that call external systems is a known hazard. Fowler recommends wrapping external systems in gateways that know whether processing is "for real" or a replay ([Martin Fowler](https://martinfowler.com/eaaDev/EventSourcing.html)). This maps onto agent harnesses that replay logs without re-running tool side effects.
- **Debugging via replay:** an event log lets you replay production events into a test environment to see exactly what happened ([Martin Fowler](https://martinfowler.com/eaaDev/EventSourcing.html)).

## References
- Videos: [cVzf49yg0D8](https://www.youtube.com/watch?v=cVzf49yg0D8) · [BKWpYIWvAo4](https://www.youtube.com/watch?v=BKWpYIWvAo4) · [vi-2nasppAg](https://www.youtube.com/watch?v=vi-2nasppAg) · [7gujZrJ9L5I](https://www.youtube.com/watch?v=7gujZrJ9L5I) · [3_gYbhABcAE](https://www.youtube.com/watch?v=3_gYbhABcAE) · [aHhB3sjGjkI](https://www.youtube.com/watch?v=aHhB3sjGjkI) · [pPj_tjlvYjA](https://www.youtube.com/watch?v=pPj_tjlvYjA) · [jebp4V0vh30](https://www.youtube.com/watch?v=jebp4V0vh30) · [RQi7x-navxU](https://www.youtube.com/watch?v=RQi7x-navxU) · [YXiLj4tJt5A](https://www.youtube.com/watch?v=YXiLj4tJt5A)
- https://martinfowler.com/eaaDev/EventSourcing.html
- Gemini notebook `f68724a2-a944-47f3-8d34-c60c8d476313` (Nabat account)
- Index: [[README]]
