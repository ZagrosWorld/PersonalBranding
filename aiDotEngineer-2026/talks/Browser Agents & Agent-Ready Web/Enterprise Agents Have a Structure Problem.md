---
title: "Enterprise Agents Have a Structure Problem"
speaker: ["Ishita Daga"]
company: Tesla
date: 2026-07-19
url: https://www.youtube.com/watch?v=B8l81jhvHbI
batch: "Browser Agents & Agent-Ready Web"
format: talk (~12 min, solo, slides; framework, no live demo)
tags: [data-agents, semantic-layer, source-of-truth-hierarchy, context-lifecycle, evaluation, user-preference, agent-memory]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Browser Agents & Agent-Ready Web]]

# Enterprise Agents Have a Structure Problem — Ishita Daga (Tesla)

She is a machine learning engineer at Tesla building enterprise agents ([0:01](https://youtu.be/B8l81jhvHbI?t=1)–[0:10](https://youtu.be/B8l81jhvHbI?t=10)). The name and role are stated in the captions. She calls the talk "Structural Problem" aloud; the title here is from the metadata.

Coverage: all 295 caption segments, 0:01–12:05, read end to end. No source gaps. This is a framework talk about **enterprise data agents** (agents that answer with queries over tables and KPIs). It gives no Tesla-specific numbers or demos.

## TL;DR
- The reflex fix of a bigger, newer, longer-context model, or more .md files, docs, MCP servers and plugins, is "not the answer" ([0:33](https://youtu.be/B8l81jhvHbI?t=33)–[0:58](https://youtu.be/B8l81jhvHbI?t=58)).
- There are three root problems: **ambiguity** ([1:10](https://youtu.be/B8l81jhvHbI?t=70)), **staleness** ([1:40](https://youtu.be/B8l81jhvHbI?t=100)) and **preference** ([2:08](https://youtu.be/B8l81jhvHbI?t=128)).
- **Ambiguity → a source-of-truth hierarchy** ([3:08](https://youtu.be/B8l81jhvHbI?t=188)): answer from the cleanest, least flexible source down to the messiest, most flexible.
  1. **Semantic layer** ([3:32](https://youtu.be/B8l81jhvHbI?t=212)): curated queries, KPI definitions, how each metric is calculated, business definitions. The agent finds the closest KPI.
  2. **Canonical tables / parametric queries** ([4:08](https://youtu.be/B8l81jhvHbI?t=248)): more flexibility to write its own filters.
  3. **Database graph** ([4:42](https://youtu.be/B8l81jhvHbI?t=282)): tables ↔ columns ↔ metrics. It is the most flexible, but tricky to build and maintain.
  Start with layers 1–2, which "solve I think 80% of the problems", and leave the remaining 20% to the graph ([5:30](https://youtu.be/B8l81jhvHbI?t=330)–[5:38](https://youtu.be/B8l81jhvHbI?t=338)).
- **Staleness → a context lifecycle** ([6:13](https://youtu.be/B8l81jhvHbI?t=373)):
  - **Live sources** ([6:18](https://youtu.be/B8l81jhvHbI?t=378)) that are always updated and curated: GitHub, CRM tools, Tableau, dbt, semantic layers.
  - **A feedback loop** ([6:57](https://youtu.be/B8l81jhvHbI?t=417)): log every correction event (a wrong table, an updated definition, a new metric calculation or required filter). Then evaluate, with a human-annotated suite or by automatically comparing recent questions' new answers to their actual answers ([7:38](https://youtu.be/B8l81jhvHbI?t=458)–[8:00](https://youtu.be/B8l81jhvHbI?t=480)), and update the context.
  - Many teams "do not focus on evaluation that much", and that is why agents fail ([8:11](https://youtu.be/B8l81jhvHbI?t=491)).
- **Preference** is still open ([9:00](https://youtu.be/B8l81jhvHbI?t=540)–[11:30](https://youtu.be/B8l81jhvHbI?t=690)).
  - Example ([9:12](https://youtu.be/B8l81jhvHbI?t=552)–[9:50](https://youtu.be/B8l81jhvHbI?t=590)): two teams compute "average milestone time" differently (end of the previous milestone → completion of the current one, vs start of the current → start of the next). Both are correct and give very different answers.
  - A semantic layer of variants (what she is trying) still needs prompting and re-creates ambiguity.
  - Agent memory (Mem0, captioned "mem zero", or a memory.md) stores a preference but can't tell metrics apart ([10:42](https://youtu.be/B8l81jhvHbI?t=642)).
  - What's needed is routing to the right metric by team or individual, "like creating a hive mind" ([11:59](https://youtu.be/B8l81jhvHbI?t=719)).

## Architecture
```mermaid
flowchart TD
  Q[User question] --> S1[1 Semantic layer: KPIs and definitions]
  S1 -->|no match| S2[2 Canonical parametric queries]
  S2 -->|no match| S3[3 Database graph: tables, columns, metrics]
  S1 --> A[Answer]
  S2 --> A
  S3 --> A
  LIVE[Live sources: GitHub, CRM, Tableau, dbt] --> S1
  A --> EV[Log correction events]
  EV --> EVAL[Evaluate: human suite or automated replay]
  EVAL --> UPD[Update context] --> S1
  PREF[Open problem: team or individual preference routing] -.-> S1
```

## Evidence
This is the speaker's framework and opinion. The 80/20 split is her estimate, and there are no measurements.

## Lessons
- Rank your knowledge sources; don't weight all of them equally.
- Treat context as a lifecycle, with logging, evaluation and updates, rather than static .md files.
- Preference is a distinct problem from memory.

## Quotes
- "Different teams will calculate the same metric differently" ([8:51](https://youtu.be/B8l81jhvHbI?t=531))
- "I feel the industry still does not have a correct answer" ([9:56](https://youtu.be/B8l81jhvHbI?t=596))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Beginner:** before you ask an AI about company data, tell it which sources to trust first.
- **Practitioner:** semantic-layer-first routing with fallback is a concrete retrieval-ordering design, and the correction-event log becomes the eval set.
- **Reliable AI / software factory:** the log → evaluate → update loop is the same closed loop as verification in coding factories.
- **Librarian lens:** a source-of-truth hierarchy is authority control and controlled vocabulary for agents.
- **Batch fit:** this isn't a browser talk; it's here through the category clustering.

## Key concepts
[[Semantic layer]] · [[Source-of-truth hierarchy]] · [[Context lifecycle]] · [[Data agent evaluation]] · [[Agent memory]]

## Open questions
- How is the preference routing identified per user? She gives no mechanism.

## References
- Talk: https://www.youtube.com/watch?v=B8l81jhvHbI
