---
title: "Everyone Has the Same AI Models. Here's What Sets Agents Apart"
speaker: ["Richmond Alake"]
company: Oracle
date: 2026-10-31
url: https://www.youtube.com/watch?v=1_lX0m64-aI
batch: "Browser Agents & Agent-Ready Web"
format: sponsor talk (~25.5 min, slides and recorded demos, no Q&A)
tags: [agent-memory, intelligence-plane, control-plane, ontology, semantic-layer, continual-learning, decision-models, software-factory, vendor-talk]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Browser Agents & Agent-Ready Web]]

# Everyone Has the Same AI Models. Here's What Sets Agents Apart — Richmond Alake (Oracle)

The name and company come from the title metadata. No role is stated in the captions.

This is a **vendor talk**: the Oracle product claims and the demo accuracy and token figures come from the speaker. The demos were recorded, not run live ([14:12](https://youtu.be/1_lX0m64-aI?t=852)).

Caption problems, flagged and not corrected:
- "open ways" means open weights.
- The "equine model" ([22:26](https://youtu.be/1_lX0m64-aI?t=1346)) is unclear, possibly Qwen.
- "control plane error" means era.

Coverage: all 731 caption segments, 0:01–25:40, read end to end. No source gaps. The reference architecture and demo screens are on slides only.

## TL;DR
- **Hands-up framing:** fewer hands with each keyword.
  - Agent memory: retain, reuse, recall, refine, "the four Rs" ([1:03](https://youtu.be/1_lX0m64-aI?t=63)). The taxonomy covers short- and long-term memory, and semantic, episodic, procedural and working memory.
  - Control plane: identity, policy and guardrails, orchestration and permissions, and audit.
  - Software factory: he credits the term to Bob Bemer at GE in 1968 ([3:03](https://youtu.be/1_lX0m64-aI?t=183)–[3:06](https://youtu.be/1_lX0m64-aI?t=186)). It's not new.
  - Intelligence plane: "three hands" ([3:58](https://youtu.be/1_lX0m64-aI?t=238)). He claims this puts the audience "6 months ahead" ([4:19](https://youtu.be/1_lX0m64-aI?t=259)).
- **Historical analogy, "AF is Midway"** ([4:37](https://youtu.be/1_lX0m64-aI?t=277)–[7:08](https://youtu.be/1_lX0m64-aI?t=428)): Station Hypo in Pearl Harbor used months of accumulated paper records ("essentially memory") to decode AF. Washington had the same information and more control, but read it wrongly. His point: everyone has the same models, and information "does not equal intelligence" ([9:37](https://youtu.be/1_lX0m64-aI?t=577)). Historical details are as he tells them; we did not verify them.
- **Intelligence plane:** it cuts across the whole agent stack. It covers:
  - what the agent knows (knowledge)
  - what it remembers (memory)
  - what it may see (governance and data access)
  - how it improves (continual learning)

  The timeline runs prompt layer → context layer → control plane (now) → intelligence plane. He relates it to the networking "knowledge plane" proposal ([11:02](https://youtu.be/1_lX0m64-aI?t=662)–[11:21](https://youtu.be/1_lX0m64-aI?t=681)). Equation: agent = "model plus harness" ([11:34](https://youtu.be/1_lX0m64-aI?t=694)), control = governance + security, and intelligence (knowledge, memory and learning) is the multiplier.
- **Reference components** ([12:00](https://youtu.be/1_lX0m64-aI?t=720)–[12:49](https://youtu.be/1_lX0m64-aI?t=769)): agent runtime → memory manager on a data platform → memory traces → "continual learning loop" ([12:36](https://youtu.be/1_lX0m64-aI?t=756)) → updated models back into the runtime. These sit across the data, control and intelligence planes.
- **Why now:** frontier models, open weights a few months behind, and **decision models** ([13:30](https://youtu.be/1_lX0m64-aI?t=810)), meaning small models placed throughout retrieval pipelines.
- **Demo 1** (governed vs naive analyst, finance data):
  - The intelligence-plane agent is right "99% of the time" ([14:54](https://youtu.be/1_lX0m64-aI?t=894)), using 32,000 tokens vs 200 thousand ([14:59](https://youtu.be/1_lX0m64-aI?t=899)).
  - The ontology layer fixes "counterparty" ([15:44](https://youtu.be/1_lX0m64-aI?t=944)), and the semantic layer fixes "concentration" ([16:18](https://youtu.be/1_lX0m64-aI?t=978)).
  - He says the "margin of error is just five" percent ([16:30](https://youtu.be/1_lX0m64-aI?t=990)), but critical in finance. Later: a 100 million fine ([24:36](https://youtu.be/1_lX0m64-aI?t=1476)).
- **Recommendations** ([17:08](https://youtu.be/1_lX0m64-aI?t=1028)–[17:27](https://youtu.be/1_lX0m64-aI?t=1047)): treat memory as data, write down entities and definitions, push entitlements into the data layer, capture traces. Memory is "your moat".
- **Oracle products** (vendor claims):
  - An agent memory Python package that generates context cards ([18:22](https://youtu.be/1_lX0m64-aI?t=1102)–[18:24](https://youtu.be/1_lX0m64-aI?t=1104)).
  - Deep Data Security ([19:13](https://youtu.be/1_lX0m64-aI?t=1153)): the user's identity and row access propagate to the agent.
  - A Private AI Services container for on-prem embedding, LLM inference and re-rankers ([20:17](https://youtu.be/1_lX0m64-aI?t=1217)). OCI-hosted Grok and OpenAI models ([20:38](https://youtu.be/1_lX0m64-aI?t=1238)).
  - Private Agent Factory, a no-code tool ([23:41](https://youtu.be/1_lX0m64-aI?t=1421)).
- **Demo 2:** his open-source "Memories" tool ([21:01](https://youtu.be/1_lX0m64-aI?t=1261)).
  - Memory routing ([21:46](https://youtu.be/1_lX0m64-aI?t=1306)) uses a fine-tuned small decision model. It classifies output into conversation or workflow memory, trained on his own conversation traces ([22:26](https://youtu.be/1_lX0m64-aI?t=1346)).
  - Memory routing, embeddings and re-ranking are the "lowest" hanging fruit ([22:59](https://youtu.be/1_lX0m64-aI?t=1379)).
- **Continual learning** happens in token, weight and latent space ([24:53](https://youtu.be/1_lX0m64-aI?t=1493)). Close: "own our own memory" and engineer trace capture ([25:06](https://youtu.be/1_lX0m64-aI?t=1506)). QR code, Oracle booth.

## Architecture
```mermaid
flowchart LR
  RT[Agent runtime] --> MM[Memory manager]
  MM --> DP[Data platform with ontology and semantic layer]
  RT -->|memory traces| MM
  MM --> CL[Continual learning loop]
  CL -->|updated decision, embedding, reranker models| RT
  ID[User identity and entitlements] --> DP
```

## Evidence
- The demo metrics are self-reported: 99%, 32k vs 200k tokens, about 5% error. No eval set size is given.
- The 1968 Bemer attribution and the Midway story are as told.

## Lessons
- Differentiation comes from owned data, memory and feedback loops, not from the model.
- Start with small fine-tuned decision models at routing, embedding and re-ranking points.

## Quotes
- "does not equal intelligence" ([9:37](https://youtu.be/1_lX0m64-aI?t=577))
- "You need to own" your memory, he says right after calling it "your moat" ([17:27](https://youtu.be/1_lX0m64-aI?t=1047))

## Q&A
None. Over time, he points to the booth.

## Our analysis: layered context for Mahdi
- **Beginner:** an AI gets better for you only if it remembers and learns from your own work.
- **Software factories:** this gives a historical anchor for the "software factory" term (Bemer, 1968, as claimed). That's useful for Mahdi's brand framing, but verify the primary source first.
- **Reliable AI:** the ontology and semantic-layer fixes are a concrete reliability lever for domain terms.

## Key concepts
[[Agent memory]] · [[Intelligence plane]] · [[Control plane]] · [[Software factory]] · [[Ontology]] · [[Semantic layer]] · [[Continual learning]] · [[Decision models]]

## Open questions
- How were the 99% and 5% measured?
- Is Bemer's 1968 "software factory" paper the primary origin?

## References
- Talk: https://www.youtube.com/watch?v=1_lX0m64-aI
- Memories (open source, named), Oracle agent memory package (named)
