---
tags: [ai-engineer, agent-memory, durable-execution, agentic-commerce, local-ai, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 37
parent: RAG, Search & Memory
videos: 12
notebook: c8e1cdb5-2499-42ec-ac47-1c6c344bb0ed
updated: 2026-11-03
---

# Agent Memory Systems

## TL;DR
- Models are "stateless geniuses" that forget everything when a session ends; value compounds only with a durable memory layer.
- Memory = durable context that guides future runs. That excludes traces and logs. It splits into semantic, episodic and procedural memory, plus working vs. long-term memory.
- Video needs its own memory: treat video as a spatial-temporal volume, not a bag of frames (TwelveLabs).
- Treat the human as an async API: use Temporal signals and wait conditions, not blocking calls.
- Commerce is moving from search to intent to delegation, and catalogs built for keyword search aren't ready for agents (PayPal).
- Local ownership: "memory is the disk", so don't rent it (Qdrant).

## Key ideas

### 1. The memory flywheel
Memory informs the run, the run produces evidence, the evidence is filtered into signal, and memory is updated. Related: [[Retrieval Signals & Agent Graphs]].

### 2. A cognitive taxonomy
- **Semantic memory:** facts and preferences.
- **Episodic memory:** past experiences.
- **Procedural memory:** instructions and skills.
- **Working memory:** the scratchpad for the current run.
- **Long-term memory:** injected through prompts, tools or runtimes.

### 3. Durable execution
Split the system into workers, workflows (state and agent loops, incl. ADK) and activities (tool and model calls). Human approval pauses on a signal with a timeout, and the workflow survives crashes. Related: [[Parallel & Long-Running Agents]].

### 4. Video memory principles
- Ingest once, reason many times.
- Store primitives, not answers.
- Ground every claim in timestamps.
- Let intent shape memory.
- Keep it composable via APIs.

### 5. Ownership
Model = CPU, context = RAM, memory = disk (attributed to Karpathy). Open-weights models now run on hardware under $2,500, and a local vector store keeps memory private and portable.

```mermaid
flowchart LR
  Run[Agent run] --> Ev[Evidence: traces, outcomes]
  Ev --> Sig[Filter to signal]
  Sig --> Mem[(Long-term memory)]
  Mem --> Sem[Semantic: facts]
  Mem --> Epi[Episodic: experiences]
  Mem --> Pro[Procedural: skills]
  Sem & Epi & Pro --> Run
  Run -->|needs approval| HITL[Temporal signal / wait condition]
  HITL --> Run
  Mem -.local-first.-> Disk[Local vector store]
```

## Shared themes and disagreements
- **Shared:** statelessness is the core limit. Harness and infrastructure (workflows, vector stores, context stores) matter more than the raw model.
- **Disagreement: cloud/API-first vs. local sovereignty.** TwelveLabs and PayPal build on cloud APIs and merchant integrations. Qdrant argues memory should start local and syncing should be opt-in.

## Per-video notes
> Gemini covered only 5 of the 12 videos. Speakers and dates come from metadata. Where Gemini garbled a name, the metadata spelling is used.

### [Viktor: AI Coworker That Lives in Slack](https://www.youtube.com/watch?v=ohKt066uFhg)
- **Speaker:** Fryderyk Wiatrowski · **Date:** 2026-05-11
- Not covered in Gemini's answer (title only).

### [Context Graphs for Explainable, Decision-Aware AI Agents](https://www.youtube.com/watch?v=abvQEhvRI_c)
- **Speakers:** Andreas Kollegger & Zaid Zaim (Neo4j) · **Date:** 2026-05-28
- Not covered in Gemini's answer (title only).

### [Video Has No Memory. Here's How We Built One.](https://www.youtube.com/watch?v=mOf-PP4mVjA)
- **Speaker:** James Le (TwelveLabs) · **Date:** 2026-07-22
- Video is a spatial-temporal volume, not a pile of frames or a transcript.
- Five challenges: temporal dependency, multimodality, density, ambiguity, cost.
- Pipeline: semantic chunks, then multimodal embeddings (Marengo; Gemini wrote "Morango"), then a spatial-temporal context store, then Pegasus.
- Five design principles (see Key ideas).
- Video workers need planning, multi-step retrieval, expert tools and explicit operating envelopes.
- **Keywords:** video memory, spatial-temporal, Marengo, Pegasus

### [Lessons from Studying Every Memory System](https://www.youtube.com/watch?v=5ZGyKWjQDr0)
- **Speaker:** Shlok Khemani (Independent) · **Date:** 2026-08-12
- Not covered in Gemini's answer (title only).

### [Memory Harnesses for Long-Running Research Agents](https://www.youtube.com/watch?v=R3-anFK1YM8)
- **Speaker:** Stefania Druga (Sakana.ai) · **Date:** 2026-08-12
- Not covered in Gemini's answer (title only).

### [No Memory, No Harness: Why the Database Is the Last Line of Defense](https://www.youtube.com/watch?v=jA_x7F8caHI)
- **Speaker:** Kay Malcolm (Oracle) · **Date:** 2026-09-14
- Not covered in Gemini's answer (title only).

### [Stop Renting Your AI's Memory](https://www.youtube.com/watch?v=apyrzaWj0Z4)
- **Speaker:** Dylan Couzon (Qdrant) · **Date:** 2026-10-02
- Renting compute, models and memory exposes you to throttling, restrictions, model retirement and privacy loss.
- Open-weights models run locally on hardware under $2,500.
- Model = CPU, context = RAM, memory = disk (Karpathy).
- Local vector search on folders or edge devices; syncing to a cloud or team "hive mind" is opt-in.
- **Keywords:** local-first, Qdrant, memory ownership

### [Keyword Search Is Dying. Is Your Catalog Ready for AI Agents?](https://www.youtube.com/watch?v=YXb2Wx1r_Pk)
- **Speaker:** PayPal (Gemini: Nixon Djain, Director of Product, Agentic Commerce) · **Date:** 2026-10-04
- Search era, then intent era, then delegation era.
- Cites Bain: 15–25% of commerce executed by agents by 2030. Merchants report up to 4x conversion via AI-first channels.
- Catalogs built for keyword search aren't agent-readable.
- Black-box models and non-deterministic retrieval mean merchants must experiment with enriching their data.
- **Keywords:** agentic commerce, intent era, catalog enrichment

### [The Human Is an Async API](https://www.youtube.com/watch?v=jc3kbZkuHTo)
- **Speaker:** Melanie Warrick (Temporal) · **Date:** 2026-10-04
- The agent loop (reason, act, observe) needs a durable harness.
- Workers, workflows (incl. ADK agent loops) and activities.
- Don't make human-in-the-loop a blocking call that loses state on a crash.
- Wait conditions plus signals: safe pauses and timeouts, millions of workflows, crash recovery.
- **Keywords:** Temporal, durable execution, HITL, ADK

### [Giving AI Agents Memory That Learns](https://www.youtube.com/watch?v=KGFyOtl5ktI)
- **Speaker:** Jake Broekhuizen (LangChain) · **Date:** 2026-10-08
- Match inferred (Gemini: "Agent Memory: From Observations to Adaptive Learning").
- Observing agents report what happened; adaptive agents change future runs.
- Memory is durable context, not traces or logs.
- Semantic, episodic and procedural memory; working vs. long-term memory.
- Flywheel: run, evidence, signal, update.
- **Keywords:** adaptive agents, procedural memory, memory flywheel

### [Every Building Is a Balance Sheet: Spatial Memory for Real-World Assets](https://www.youtube.com/watch?v=Fe4aSMXsOZ4)
- **Speaker:** Jordi Spranger (Spranic) · **Date:** 2026-10-13
- Not covered in Gemini's answer (title only).

### [Make Your AI Agents Predictable With Graph Engineering](https://www.youtube.com/watch?v=g_NgCLTibiM)
- **Speaker:** Zachary Blumenfeld (Neo4j) · **Date:** 2026-11-03
- Not covered in Gemini's answer (title only).

## Glossary
| Term | Definition |
|---|---|
| Spatial-temporal volume | Video as continuous space × time × modalities |
| Durable execution | Workflow state persisted so code survives crashes and can pause or resume |
| Signal (Temporal) | Asynchronous write message to a running workflow |
| Intent era | Shoppers state goals in natural language instead of keywords |
| Semantic / episodic / procedural | Facts / experiences / how-to (skills, rules) |
| Working memory | Short-term, in-run context |

## Background and context
- **Temporal messages:** Temporal docs say workflows "can be thought of as stateful web services that can receive messages". Signals are "asynchronous write requests" (no response awaited), Updates are synchronous tracked writes, and Queries are reads ([Temporal docs](https://docs.temporal.io/encyclopedia/workflow-message-passing)).
- **Memory taxonomy:** the CoALA paper draws on cognitive science and symbolic AI to describe language agents with "modular memory components" and a structured action space. This is the lineage of the semantic/episodic/procedural split ([arXiv 2309.02427](https://arxiv.org/abs/2309.02427)).

## References
- Videos: [ohKt066uFhg](https://www.youtube.com/watch?v=ohKt066uFhg) · [abvQEhvRI_c](https://www.youtube.com/watch?v=abvQEhvRI_c) · [mOf-PP4mVjA](https://www.youtube.com/watch?v=mOf-PP4mVjA) · [5ZGyKWjQDr0](https://www.youtube.com/watch?v=5ZGyKWjQDr0) · [R3-anFK1YM8](https://www.youtube.com/watch?v=R3-anFK1YM8) · [jA_x7F8caHI](https://www.youtube.com/watch?v=jA_x7F8caHI) · [apyrzaWj0Z4](https://www.youtube.com/watch?v=apyrzaWj0Z4) · [YXb2Wx1r_Pk](https://www.youtube.com/watch?v=YXb2Wx1r_Pk) · [jc3kbZkuHTo](https://www.youtube.com/watch?v=jc3kbZkuHTo) · [KGFyOtl5ktI](https://www.youtube.com/watch?v=KGFyOtl5ktI) · [Fe4aSMXsOZ4](https://www.youtube.com/watch?v=Fe4aSMXsOZ4) · [g_NgCLTibiM](https://www.youtube.com/watch?v=g_NgCLTibiM)
- https://docs.temporal.io/encyclopedia/workflow-message-passing
- https://arxiv.org/abs/2309.02427
- Gemini notebook `c8e1cdb5-2499-42ec-ac47-1c6c344bb0ed` (Nabat account)
- Index: [[README]]
