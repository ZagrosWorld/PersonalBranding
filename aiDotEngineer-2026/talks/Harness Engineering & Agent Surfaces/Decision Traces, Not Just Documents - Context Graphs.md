---
title: "Why your agents need decision traces, not just documents"
speaker: [Zach Blumenfeld]
company: Neo4j
date: 2026-05-29
url: https://www.youtube.com/watch?v=B9h9ovW5H9U
batch: "Harness Engineering & Agent Surfaces"
format: talk + demo + short Q&A (~20 min)
tags: [context-graphs, decision-traces, precedents, graph-embeddings, agent-memory, neo4j, entity-extraction, create-context-graph]
transcript: youtube-transcript-api (timestamped; several garbled or dropped caption segments around 2:16–6:53)
---
Up: [[Harness Engineering & Agent Surfaces]]

# Decision Traces, Not Just Documents — Zach Blumenfeld (Neo4j)

Coverage (audit 2026-11-07): all 471 caption segments, 0:14–19:57, read end to end from the saved JSON.

## TL;DR
- A knowledge base helps an agent **answer questions correctly**. A **context graph** holds what it needs to **make better decisions**: past decision traces, precedents, causal chains and the reasons behind them. He credits Foundation Capital with popularizing the idea "back in December" ([1:16](https://youtu.be/B9h9ovW5H9U?t=76)).
- Demo, a financial-analyst agent on a credit-increase request: without traces it gives a risk score and a recommended review; with traces it gives a reject or accept decision and the reasons, found through **find precedents**.
- Precedent search is hybrid: a vector index on semantics plus **graph embeddings** (Neo4j GDS), so structurally similar decision traces can be found by vector similarity.
- `uvx create-context-graph` scaffolds a full-stack app (backend, frontend, graph, demo data). It has 22 built-in domains plus custom domains with a generated ontology, supports many agent frameworks (Pydantic AI, OpenAI, LangGraph, CrewAI, Strands, Google ADK) and connectors (GitHub, Notion, Jira, Slack), and generates an MCP server.
- It is built on the **neo4j-agent-memory** package: short-term (conversation), long-term (resolved entities) and reasoning (traces) memory. Extraction is staged: spaCy → GLiNER → LLM fallback, then merge, dedupe and enrich.

## The problem
Systems of record capture "facts, entities, current state", but not the precedents and causal reasoning that subject-matter experts rely on ([2:48](https://youtu.be/B9h9ovW5H9U?t=168)). Past decisions buried in tickets "might be very very hard to pull out if you just had it inside of documents" ([7:55](https://youtu.be/B9h9ovW5H9U?t=475)).

## Solution architecture
```mermaid
flowchart LR
  SRC[CRM, support, GitHub,<br/>Notion, Jira, Slack] --> EX[Extraction<br/>spaCy → GLiNER → LLM fallback<br/>merge, dedupe, enrich]
  EX --> G[(Neo4j context graph)]
  subgraph G
    E[Entities: customers, accounts]
    EV[Events: decisions, transactions, approvals]
    C[Context: policies, reasoning traces<br/>linked by caused / next]
  end
  Q[Agent question<br/>e.g. credit increase] --> AG[Agent runtime: Claude<br/>tools via Cypher / MCP]
  AG --> G
  G --> PS[find precedents<br/>vector index + graph embeddings GDS]
  PS --> AG
  AG --> D[Decision: reject/accept + why]
```

## Additional source detail (audit)
- **Speaker** ([0:14](https://youtu.be/B9h9ovW5H9U?t=14)–[0:40](https://youtu.be/B9h9ovW5H9U?t=40)): Zach at Neo4j. He recently moved from technical marketing to a research engineering role.
- **Real caption gaps (source, not view)**: the saved captions have silent stretches at about 5:07–5:28, 5:36–6:14 and 6:39–6:53. The model-description passage around 3:30–4:05 is also fragmentary (audio problems; "Can you hear me now?" at [11:00](https://youtu.be/B9h9ovW5H9U?t=660)). Parts of the context-graph data model and the first demo walkthrough are only partly recoverable. A 34 s gap at about 18:40–19:16 hides the final question, which is inferred from his answer about writing traces.
- **Demo specifics** ([6:03](https://youtu.be/B9h9ovW5H9U?t=363)–[7:00](https://youtu.be/B9h9ovW5H9U?t=420)): the credit-request customer is "Jessica". Context retrieval pulls her profile, then decision traces, then hybrid precedent search.
- **Scaffolder** ([8:20](https://youtu.be/B9h9ovW5H9U?t=500)–[10:00](https://youtu.be/B9h9ovW5H9U?t=600)): described as "just recently created a little month ago", analogous to create-react-app or create-next-app. The example command specifies app name, domain, framework (Pydantic AI) and demo data (fixture JSON). Setup "takes a few minutes".
- **Healthcare domain run** ([11:00](https://youtu.be/B9h9ovW5H9U?t=660)–[11:30](https://youtu.be/B9h9ovW5H9U?t=690)): a question about prescription medications returned results, a schema visualization and browsable traces. FinServ is another built-in domain.
- **Maturity** ([12:56](https://youtu.be/B9h9ovW5H9U?t=776)–[13:05](https://youtu.be/B9h9ovW5H9U?t=785), [18:10](https://youtu.be/B9h9ovW5H9U?t=1090)–[18:30](https://youtu.be/B9h9ovW5H9U?t=1110)): "just getting started", open source, "a little bit rougher on the edges".
- **Temporal follow-up** ([16:30](https://youtu.be/B9h9ovW5H9U?t=990)–[16:50](https://youtu.be/B9h9ovW5H9U?t=1010)): on a follow-up about automatic time-aware handling, "I don't know if it does that quite yet".

## Numbers
- "22 built-in domain[s]" in create-context-graph ([12:04](https://youtu.be/B9h9ovW5H9U?t=724)).
- About half the room had heard of context graphs; about half had coded with a graph.
- No accuracy metrics.

## What failed / tried first
- Plain RAG knowledge bases answer questions but don't support decisions.
- Writing new traces automatically isn't solved: the demo stores decisions only "unless I prompt it to"; they're "still working on how you would write um new decision traces" ([19:15](https://youtu.be/B9h9ovW5H9U?t=1155)).
- Live demo issues: venue Wi-Fi blocked the site, and parts were shown from a recording.

## Lessons
- Model decisions as first-class events linked to entities and policies, with causal edges.
- Retrieve precedents by structure, not just by text similarity.
- Use staged, cheap-first entity extraction with an LLM only as fallback.
- Time ordering can be modeled with timestamps and caused/next relations (from Q&A).

## Quotes
- "What a context graph does in the evolution of this is really the information required to not only answer questions correctly, but make better decisions." ([1:46](https://youtu.be/B9h9ovW5H9U?t=106))
- "A graph embedding is the same concept except those green nodes that I was showing you before everything was connected." ([7:23](https://youtu.be/B9h9ovW5H9U?t=443))
- "context graphs really need all three of these things" (short-term, long-term, reasoning) ([13:10](https://youtu.be/B9h9ovW5H9U?t=790))

## Tools and companies
Neo4j, Graph Data Science (GDS), Cypher, neo4j-agent-memory, create-context-graph (built by William Lyon, Neo4j PM), Claude, OpenAI embeddings, Next.js, Pydantic AI, LangGraph, CrewAI, Strands, Google ADK, Microsoft Agent Framework, spaCy, GLiNER, and Foundation Capital (the context-graph framing). The POLE-style ontology is "pole-e" in the captions.

## Q&A
- **Temporal ordering?** Timestamps plus caused/next links.
- **Ontology prepared beforehand?** Yes; built-in domains use a POLE-like predefined schema.
- **Automating the front end and ontology from your own data?** Describe the ontology and use a custom domain; structured CSVs map straight to Cypher.
- **Writing new traces?** Still being worked out; perhaps quality or sentiment scores on decisions.

## Our analysis: layered context for Mahdi
- **Reliable AI:** decision traces add an explanation layer, but the rough edges ("new project") and the unsolved trace-writing make this early.
- **Software factory:** record agent decisions with causal links. This is close to the decision log in [[Agents Need More Than a Chat - Legora]] and to [[The Log Is the Agent - Omnara]]. See also [[Context Graphs & Structured Retrieval]].
- **Personal brand:** answering vs deciding is a crisp distinction.
- **Founder:** precedent retrieval could help a support agent reuse past resolutions.
- **Caveat:** caption gaps in the demo section mean some demo details were not captured.

## Key concepts
[[Context graph]] · [[Decision traces]] · [[Precedent search]] · [[Graph embeddings]] · [[Agent memory]] · [[Entity resolution]]

## Open questions
- How do traces get written reliably without prompting? (open)
- How much does structural precedent search improve decisions? (not measured)

## References
- Talk: https://www.youtube.com/watch?v=B9h9ovW5H9U
- create-context-graph and neo4j-agent-memory (GitHub; links were on slides)
