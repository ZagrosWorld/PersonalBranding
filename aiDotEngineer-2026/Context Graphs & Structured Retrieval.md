---
tags: [ai-engineer, context-graphs, graphrag, structured-retrieval, event-sourcing, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 39
parent: RAG, Search & Memory
videos: 10
notebook: b65ac959-3187-46cf-8e2c-36722c8e5175
updated: 2026-11-03
---

# Context Graphs & Structured Retrieval

## TL;DR
- Pure vector RAG fails on structural questions, multi-hop questions (3+ hops) and questions about organizational history.
- Fixes covered:
  - Parse messy documents properly (Docling).
  - Add a knowledge graph to the retrieval path (GraphRAG).
  - Unify scattered org artifacts in a context engine or context graph.
  - Translate natural language to structured queries.
- Provenance (the "why" behind each decision) is the common requirement for compliance, debugging and audit.
- Yohei Nakajima's Active Graph (BabyAGI 4) proposes event-sourced, log-centric agent runtimes in place of `while not done` loops.
- **Fine-tune or retrieve?** Decide by rate of change. Stable patterns go into weights; changing facts stay in memory.

## Key ideas

### 1. Vector RAG is half the job
Similarity search handles lookups. Aggregations, time scopes, filters and multi-hop relations need structured queries or graph traversal. Related: [[Is RAG Dead? Retrieval Basics]].

### 2. Context graphs as company brain
A context graph combines:
- third-party structured data
- documents
- agent memories
- processes (skills)
- decision provenance

Tools are actions, not context (Merge). Related: [[Retrieval Signals & Agent Graphs]].

### 3. Slow and fast engines
Unblocked's context engine follows Complementary Learning Systems and Lambda Architecture:
- A slow path builds durable profiles.
- A fast path computes live signals.

### 4. The log is the agent
In Active Graph:
- An append-only event log is the source of truth.
- Behaviors react to state changes asynchronously, in the style of Kafka or a blackboard.
- Policies gate edits, so replay, rollback and self-forking come built in.

### 5. Rate of change decides the layer
- Prompt for what changes per request.
- Memory or retrieval for facts that change.
- Weights for stable reflexes such as billing codes or moderation.

```mermaid
flowchart TB
  Raw[PDFs, Slack, PRs, tickets] --> Parse[Docling: parse, tables, PII strip, VLM captions]
  Parse --> V[(Vector index)]
  Parse --> KG[(Knowledge / context graph)]
  Q[Question] --> R{Type?}
  R -->|similarity| V
  R -->|multi-hop / relational| KG
  R -->|aggregate / time / filter| SQL[NL → structured query]
  V & KG & SQL --> Ctx[Context + provenance]
  Ctx --> Agent
  Agent --> Log[(Event log: Active Graph)]
  Log --> Agent
```

## Shared themes and disagreements
- **Shared:**
  - Vector-only RAG has limits.
  - Provenance and auditability matter.
  - Unstructured data has to be turned into structured representations.
- **Disagreement: LLM-centric loops vs. log-centric runtimes.** Nakajima argues LLMs should never talk directly to each other and should coordinate only through a shared state log.
- **Disagreement: graph infrastructure vs. unified context APIs.** Neo4j pushes native graph databases, algorithms (FastRP, Louvain) and Cypher. Merge and Unblocked favor higher-level context layers that don't require graph DB syntax.

## Per-video notes
> Speakers and dates come from the metadata. Gemini's spellings ("Ny Mlin", "Stephen Chen") are corrected.

### [Connecting the Dots with Context Graphs](https://www.youtube.com/watch?v=eW_vxrjvERk)
- **Speaker:** Stephen Chin (Neo4j) · **Date:** 2026-05-16
- Enterprise silos (Slack, tickets, docs) lead to poor automated decisions.
- Context graphs capture decision provenance, giving hooks for compliance and debugging.
- Neo4j's open-source agent memory package combines short-term, long-term and reasoning memory with fast multi-hop lookups.
- **Keywords:** context graph, provenance, Neo4j

### [When All Context Matters: Extended Cache Augmented Generation](https://www.youtube.com/watch?v=XovaGv4f39A)
- **Speaker:** Luis Romero-Sevilla (Orbis) · **Date:** 2026-06-28
- Not covered in Gemini's answer (title only).

### [Structuring the Unstructured](https://www.youtube.com/watch?v=-x5GEVnkuRw)
- **Speaker:** Cedric Clyburn (Red Hat) · **Date:** 2026-06-28
- Match inferred (Gemini left the speaker unattributed).
- Bad parsing causes hallucinations, e.g. a model inventing terms from merged PDF columns.
- Docling runs locally: tables and images, PII stripping, Markdown/JSON output.
- VLMs such as Granite (run via Ollama) caption diagrams.
- Plugs into hybrid chunkers, vector stores and agents.
- **Keywords:** Docling, document parsing, chunking

### [From Systems of Record to Systems of Context](https://www.youtube.com/watch?v=Btk8wDUVs74)
- **Speakers:** Omri Bruchim & Tomer Ast (monday.com) · **Date:** 2026-07-22
- Not covered in Gemini's answer (title only).

### [Active Graph Agent Runtime (BabyAGI 4)](https://www.youtube.com/watch?v=khVX_BUnEwU)
- **Speaker:** Yohei Nakajima (Untapped Capital) · **Date:** 2026-07-22
- `while not done` agent loops break and lack accountability.
- Event-sourced graph runtime where the log is the source of truth.
- Deterministic or LLM behaviors watch state changes and emit events (Kafka/blackboard style).
- Policies (e.g. human approval for prompt changes) enable replay, rollback and self-forking.
- **Keywords:** Active Graph, event sourcing, BabyAGI

### [Stop Fine-Tuning to Fix Retrieval Problems](https://www.youtube.com/watch?v=qflLT3SoVbw)
- **Speaker:** Anant Srivastava · **Date:** 2026-10-04
- Match inferred (Gemini: "When to Retrain vs. When to Fix Retrieval and Memory").
- Each decision bakes behavior into a layer: prompts, memory or weights.
- The deciding axis is rate of change.
- Fine-tune only stable patterns, such as medical billing codes or moderation.
- **Keywords:** fine-tuning, retrieval, rate of change

### [Why Your Company Needs a Context Graph (and How to Build It)](https://www.youtube.com/watch?v=cSz7aL2nl2U)
- **Speaker:** Gil Feig (Merge) · **Date:** 2026-10-09
- A few MCP servers aren't enough: tools are actions, not context.
- The company graph unifies third-party data, documents, agent memories and processes (skills).
- Pull fresh data on demand, with traceability for every decision.
- **Keywords:** company brain, context graph, Merge

### [Beyond RAG: A Relational Context Engine That Cuts Token Burn](https://www.youtube.com/watch?v=ORVh4GivEU0)
- **Speaker:** Unblocked · **Date:** 2026-10-10
- Not separately covered. Gemini's single Unblocked section may draw on this talk and the Werry workshop together.

### [RAG Needs a Map: Using GraphRAG to Retrieve Connected Context](https://www.youtube.com/watch?v=LJ2a9nX3vlo)
- **Speaker:** Nyah Macklin (Neo4j) · **Date:** 2026-10-11
- Vector RAG is good at similarity but fails at structural and multi-hop (3+) queries.
- Knowledge graphs make entities and relationships explicit.
- GraphRAG traverses the graph during retrieval, which matters in finance, law and medicine.
- Resources: GraphAcademy and Neo4j memory packages.
- **Keywords:** GraphRAG, knowledge graph, multi-hop

### [Beyond RAG: Build a Relational Context Engine from Scratch](https://www.youtube.com/watch?v=spxoDAfh5ig)
- **Speaker:** Peter Werry (Unblocked) · **Date:** 2026-10-11
- Engineering context is spread across PR comments, Linear/Jira, Notion/Confluence and Slack.
- The other half of RAG: turning natural language into DB queries (aggregations, time scopes, filters).
- Slow engine (durable profiles) plus fast engine (live daily signals), based on CLS and Lambda Architecture.
- **Keywords:** context engine, NL-to-SQL, Lambda Architecture

## Glossary
| Term | Definition |
|---|---|
| Context graph | Graph of an organization's entities, relationships, tool calls and decision provenance |
| GraphRAG | Retrieval that traverses a knowledge graph, not only text chunks |
| Event sourcing | Storing every state change as an event in a log |
| Complementary Learning Systems | Fast episodic capture (hippocampus) plus slow consolidation (neocortex) |
| Lambda Architecture | Batch and real-time views combined |
| Provenance | Record of why and where from a decision or fact came |

## Background and context
- **Event sourcing:** Martin Fowler defines it as ensuring that "all changes to application state are stored as a sequence of events", so the log can be queried and used "to reconstruct past states". This is the pattern behind Active Graph ([martinfowler.com](https://martinfowler.com/eaaDev/EventSourcing.html)).
- **Docling:** its README describes parsing of PDF, DOCX, PPTX, HTML and more, with layout, reading-order and table understanding. It exports Markdown or lossless JSON, runs locally "for sensitive data and air-gapped environments" and supports VLMs such as GraniteDocling ([github.com/docling-project/docling](https://github.com/docling-project/docling)).

## References
- Videos: [eW_vxrjvERk](https://www.youtube.com/watch?v=eW_vxrjvERk) · [XovaGv4f39A](https://www.youtube.com/watch?v=XovaGv4f39A) · [-x5GEVnkuRw](https://www.youtube.com/watch?v=-x5GEVnkuRw) · [Btk8wDUVs74](https://www.youtube.com/watch?v=Btk8wDUVs74) · [khVX_BUnEwU](https://www.youtube.com/watch?v=khVX_BUnEwU) · [qflLT3SoVbw](https://www.youtube.com/watch?v=qflLT3SoVbw) · [cSz7aL2nl2U](https://www.youtube.com/watch?v=cSz7aL2nl2U) · [ORVh4GivEU0](https://www.youtube.com/watch?v=ORVh4GivEU0) · [LJ2a9nX3vlo](https://www.youtube.com/watch?v=LJ2a9nX3vlo) · [spxoDAfh5ig](https://www.youtube.com/watch?v=spxoDAfh5ig)
- https://martinfowler.com/eaaDev/EventSourcing.html
- https://github.com/docling-project/docling
- Gemini notebook `b65ac959-3187-46cf-8e2c-36722c8e5175` (Nabat account)
- Index: [[README]]
