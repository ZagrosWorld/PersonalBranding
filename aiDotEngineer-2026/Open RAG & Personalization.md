---
tags: [ai-engineer, agents, rag, personalization, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 34
parent: Agents in Production
videos: 10
notebook: b6900cee-4ab1-4fe5-96c2-eca2ec8e8a79
updated: 2026-11-03
---

# Open RAG & Personalization

## TL;DR
- Parsing quality drives RAG.
- Embeddings have blind spots.
- Recsys lessons transfer.

## Key ideas
1. **Retrieval.** Related: [[Is RAG Dead? Retrieval Basics]].

```mermaid
flowchart LR
  N0[OpenRAG] --> N1[Gemma] --> N2[recsys] --> N3[semantic blindness]
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Gemini covered 7 videos; others marked uncovered. (inferred) = inferred mapping.

### [OpenRAG: An open-source stack for RAG — Phil Nash](https://www.youtube.com/watch?v=4TxOBhDRRCM)
- **Speaker:** not named in metadata · **Date:** 2026-04-08
- OpenRAG open stack for retrieval.
- **Keywords:** OpenRAG

### [Personalization in the Era of LLMs](https://www.youtube.com/watch?v=5YSJEP0HWzM)
- **Speaker:** Shivam Verma, Spotify · **Date:** 2026-05-19
- Not covered in the notebook answer.

### [Sovereign Escape Velocity: Ownership w Open Models](https://www.youtube.com/watch?v=SS-A8sE7hkw)
- **Speaker:** Gus Martins, & Ian Ballantyne, Google DeepMind · **Date:** 2026-06-10
- Gemma open models for on-device personalization.
- **Keywords:** Gemma

### [Semantic Blindness: 500,000 Sensors Confused an LLM](https://www.youtube.com/watch?v=EUsPvBeIx70)
- **Speaker:** Raahul Singh & Vanč Levstik, Phaidra · **Date:** 2026-07-12
- Embeddings miss semantics: semantic blindness.
- **Keywords:** semantic blindness

### [Citation Needed: Provenance for LLM-Built Knowledge Graphs](https://www.youtube.com/watch?v=H7puB0RwJMM)
- **Speaker:** Daniel Chalef, Zep AI · **Date:** 2026-07-22
- Not covered in the notebook answer.

### [How We Got LLMs to Recommend Our Open Source Library](https://www.youtube.com/watch?v=V_5bn4q-vAI)
- **Speaker:** Christopher Burns, Inth · **Date:** 2026-08-26
- Building an OSS retrieval library.
- **Keywords:** OSS

### [Why LLM Recommenders Will Be AI's Biggest Consumer App](https://www.youtube.com/watch?v=lIgdnF0s0kQ)
- **Speaker:** Devansh Tandon, Meta · **Date:** 2026-09-25
- Recommender lessons for LLM personalization.
- **Keywords:** recsys

### [Distill the LLM, Don't Serve It: Search & Personalization at DoorDash](https://www.youtube.com/watch?v=ACPEpji5NV4)
- **Speaker:** Raghav Saboo, DoorDash · **Date:** 2026-09-25
- DoorDash personalization at scale.
- **Keywords:** DoorDash

### [Parsing the Epstein Files for JMail](https://www.youtube.com/watch?v=HGfsfKaVuGY)
- **Speaker:** Palak Agarwal & Omar Alhait, Reducto · **Date:** 2026-10-11
- Reducto document parsing demo on JMail.
- **Keywords:** parsing

### [Your Fridge Is a Valid Payment Device](https://www.youtube.com/watch?v=gonAewBZxfU)
- **Speaker:** Eleonora Drykina & Nina Žižakić, In The Pocket · **Date:** 2026-10-14
- Not covered in the notebook answer.

## Shared themes and disagreements
- Shared: Parsing quality drives RAG.

## Glossary
| Term | Definition |
|---|---|
| RAG | Retrieve then generate |

## Background and context
- RAG "enables large language models (LLMs) to retrieve and incorporate new information from external data sources" ([Wikipedia](https://en.wikipedia.org/wiki/Retrieval-augmented_generation)).

## References
- Videos: [4TxOBhDRRCM](https://www.youtube.com/watch?v=4TxOBhDRRCM) · [5YSJEP0HWzM](https://www.youtube.com/watch?v=5YSJEP0HWzM) · [SS-A8sE7hkw](https://www.youtube.com/watch?v=SS-A8sE7hkw) · [EUsPvBeIx70](https://www.youtube.com/watch?v=EUsPvBeIx70) · [H7puB0RwJMM](https://www.youtube.com/watch?v=H7puB0RwJMM) · [V_5bn4q-vAI](https://www.youtube.com/watch?v=V_5bn4q-vAI) · [lIgdnF0s0kQ](https://www.youtube.com/watch?v=lIgdnF0s0kQ) · [ACPEpji5NV4](https://www.youtube.com/watch?v=ACPEpji5NV4) · [HGfsfKaVuGY](https://www.youtube.com/watch?v=HGfsfKaVuGY) · [gonAewBZxfU](https://www.youtube.com/watch?v=gonAewBZxfU)
- https://en.wikipedia.org/wiki/Retrieval-augmented_generation
- Gemini notebook `b6900cee-4ab1-4fe5-96c2-eca2ec8e8a79`
- Index: [[README]]
