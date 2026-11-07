---
title: "Thinner Agents on a Smarter Substrate: The Ontology-based Semantic Layer"
speaker: ["Emil Eifrem"]
company: Neo4j
date: 2026-07-22
url: https://www.youtube.com/watch?v=VGN22pPpb-8
batch: "Claude Agent SDK & Production Agents"
format: short keynote (~11 min, no Q&A)
tags: [ontology, semantic-layer, knowledge-graph, enterprise-data, execution-traces, vendor-talk]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Claude Agent SDK & Production Agents]]

# Thinner Agents on a Smarter Substrate — Emil Eifrem (Neo4j)

The speaker's name comes from metadata; the captions do not name him. This is a vendor keynote that ends with a startup-program pitch. **Coverage:** all 287 available caption segments read (0:01–10:45). The only caption-free stretch is 0:01–0:12 (music); cause unknown, not audio-checked. No Q&A.

## TL;DR
- Problem seen over "6 to 9 months" ([0:25](https://youtu.be/VGN22pPpb-8?t=25)). An agent has "business logic" ([0:59](https://youtu.be/VGN22pPpb-8?t=59)) plus wired data sources; the example is bank account opening using the "DMV" registry and passport verification ([1:41](https://youtu.be/VGN22pPpb-8?t=101)).
- Problems:
  1. Rediscovering data across a "hundred databases" ([2:26](https://youtu.be/VGN22pPpb-8?t=146)) (Snowflake, Databricks, S3) every time.
  2. Trust, versions and access for duplicated data.
  3. Violating "DRY" ([2:52](https://youtu.be/VGN22pPpb-8?t=172)), so changes cascade.
  4. No learning: the agent is "not smarter than it was today" ([3:14](https://youtu.be/VGN22pPpb-8?t=194)), and there is no cross-agent learning.
- "Markdown files, skills" ([3:28](https://youtu.be/VGN22pPpb-8?t=208)) are part of the solution but not all of it. He invokes "Swyx" ([3:49](https://youtu.be/VGN22pPpb-8?t=229)) on the Latent Space podcast: you cannot vibe code with just markdown. The captions read "I said", so who said it is ambiguous.
- Claimed customers: a "Fortune 20" bank ([4:07](https://youtu.be/VGN22pPpb-8?t=247)), a Bay Area tech platform, a fintech.
- Pattern: "thin agents" ([4:21](https://youtu.be/VGN22pPpb-8?t=261)) on a shared substrate with three pillars:
  1. A "business-facing" ontology ([4:34](https://youtu.be/VGN22pPpb-8?t=274)) in human terms. The hype is credited to "Palantir" ([4:46](https://youtu.be/VGN22pPpb-8?t=286)).
  2. A "technical ontology" ([5:27](https://youtu.be/VGN22pPpb-8?t=327)) of data-asset metadata, e.g. "14 Oracle" databases ([5:34](https://youtu.be/VGN22pPpb-8?t=334)), with a mapping from a customer's first name to a column "F_name" ([6:06](https://youtu.be/VGN22pPpb-8?t=366)).
  3. Runtime "execution traces" ([6:23](https://youtu.be/VGN22pPpb-8?t=383)) scored for outcomes.
- The example "process guided" agent ([6:42](https://youtu.be/VGN22pPpb-8?t=402)): the compliance check needs a "government issued" ID ([7:24](https://youtu.be/VGN22pPpb-8?t=444)) resolvable via DMV or passport. Success scores bias the next choice.
- Trust is known "top-down" ([8:16](https://youtu.be/VGN22pPpb-8?t=496)) from curation and "bottom-up" ([8:22](https://youtu.be/VGN22pPpb-8?t=502)) from traces. The plug: booth "P3" ([9:30](https://youtu.be/VGN22pPpb-8?t=570)), the graph track in room "2005" ([9:55](https://youtu.be/VGN22pPpb-8?t=595)), and the "startup program" ([10:41](https://youtu.be/VGN22pPpb-8?t=641)).

## Architecture
```mermaid
flowchart TD
  A1[Thin agent A] --> SL[Ontology based semantic layer]
  A2[Thin agent B] --> SL
  SL --> BO[Business ontology]
  SL --> TO[Technical ontology data asset metadata]
  BO --> MAP[Concept to column mapping]
  TO --> MAP
  MAP --> DS[Oracle Snowflake S3 DMV passport]
  A1 --> TR[Execution traces with scores]
  TR --> SL
```

## Evidence
- Customer names are anonymized and there are no metrics. The three ways of building the technical ontology were explicitly skipped.

## Lessons
- Centralize data-source knowledge once instead of in every agent's prompt. Feed outcome traces back to rank sources.

## Quotes
- "Thin agents on a smarter shared substrate." ([4:21](https://youtu.be/VGN22pPpb-8?t=261))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Library angle:** this is essentially controlled vocabularies plus crosswalks plus usage statistics, core librarianship reframed for agents. A strong bridge topic for Mahdi.
- **Critical view:** trace-score reinforcement can lock in popular but wrong sources unless curated. Vendor framing.

## Key concepts (prospective pages)
[[Ontology-based semantic layer]] · [[Business ontology]] · [[Technical ontology]] · [[Thin agents]] · [[Execution trace feedback]] · [[Knowledge graph]]

## Open questions
- How is the technical ontology built and kept fresh?

## References
- Talk: https://www.youtube.com/watch?v=VGN22pPpb-8
