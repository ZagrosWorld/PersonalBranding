---
tags: [ai-engineer, rag, recommendations, semantic-ids, open-models, document-parsing, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 34
parent: RAG, Search & Memory
videos: 10
notebook: b6900cee-4ab1-4fe5-96c2-eca2ec8e8a79
updated: 2026-11-03
---

# Open RAG & Personalization

## TL;DR
- RAG isn't dead; it's becoming a standard pattern. OpenRAG packages Docling + OpenSearch + JVector + Langflow with agentic retrieval.
- Recommenders follow power laws like LLMs: "tokens in, engagement out". Semantic IDs turn catalogs into tokens LLMs can sequence.
- DoorDash and Phaidra distill heavy LLM reasoning offline so online serving stays fast and cheap.
- 500,000 unstandardized sensor names cause "semantic blindness"; a planner LLM + deterministic resolver cut eval tokens from ~116M to ~390K.
- Open weights (Gemma 4 under Apache 2.0) are pitched as sovereignty and lock-in protection.

## Key ideas

### 1. RAG as a solved stack
OpenRAG: Docling parses hierarchy (offline / air-gapped), OpenSearch + JVector index, Langflow runs agentic retrieval instead of top-k dumps. Related: [[Is RAG Dead? Retrieval Basics]].

### 2. LLM-native recommenders
Meta's four paradigms run from two-tower models to fully LLM-native sequence models. The "five-layer cake": Semantic IDs, base model, pre-training bridging English and domain tokens, post-training, surface fine-tuning.

### 3. Distill, don't serve
DoorDash's four primitives (supervision, catalog semantics, semantic personalization, steerable content generation) produce offline labels and semantic IDs; result cited: +4-5% MRR and higher conversion in pet supplies and pantry.

### 4. Deterministic where it counts
Phaidra separates Software 1.0 (deterministic) from 3.0 (prompts): the LLM plans, set operations and pattern generation resolve, giving flat query cost as hardware grows.

### 5. Messy documents at scale
Reducto parses rasterized pages like a human reads; Jmail parsed 3M+ redacted pages from the Epstein files release. Related: [[Context Graphs & Structured Retrieval]].

```mermaid
flowchart LR
  subgraph Offline[Offline: heavy LLM reasoning]
    L[LLM] --> SID[Semantic IDs]
    L --> LAB[Supervision labels / catalog semantics]
    L --> PAT[Sensor-name patterns]
  end
  subgraph Online[Online: cheap & fast]
    SID --> REC[Recommender - Meta, DoorDash]
    LAB --> REC
    PAT --> RES[Deterministic resolver - Phaidra]
    Q[User query] --> AR[Agentic retrieval - OpenRAG]
  end
  D[Docs: Docling / Reducto parsing] --> AR
  REC --> E[Engagement] -->|more tokens / data| L
```

## Shared themes and disagreements
- **Shared:** push heavy reasoning offline (Phaidra, DoorDash, Meta); structured representations (semantic IDs, hierarchical chunks, catalog semantics) over flat text; open source and open weights to avoid license friction and lock-in.
- **Disagreement - agentic loops vs. determinism:** OpenRAG and Meta favor multi-step agentic retrieval; Phaidra rejects open-ended loops for infrastructure queries in favor of a two-step planner + deterministic resolver with flat cost.

## Per-video notes
> Speakers and dates from YouTube metadata. Gemini spelled several names phonetically (e.g. "Fedra", "Reductto"); metadata wins.

### [OpenRAG: An open-source stack for RAG](https://www.youtube.com/watch?v=4TxOBhDRRCM)
- **Speaker:** Phil Nash · **Date:** 2026-04-08
- RAG is becoming a standardized pattern despite huge context windows.
- Stack: Docling, OpenSearch, JVector plugin, Langflow; Next.js + Python.
- Docling preserves hierarchy and works offline / air-gapped.
- Agentic retrieval in Langflow instead of top-k chunk dumps.
- **Keywords:** OpenRAG, Docling, OpenSearch, Langflow, agentic retrieval

### [Personalization in the Era of LLMs](https://www.youtube.com/watch?v=5YSJEP0HWzM)
- **Speaker:** Shivam Verma (Spotify) · **Date:** 2026-05-19
- Not covered in Gemini's answer (title only).

### [Sovereign Escape Velocity: Ownership w Open Models](https://www.youtube.com/watch?v=SS-A8sE7hkw)
- **Speakers:** Gus Martins & Ian Ballantyne (Google DeepMind) · **Date:** 2026-06-10
- Gemma 4 family of open models announced.
- Ownership, data sovereignty and no sudden loss of service.
- Apache 2.0 license to skip long legal procurement.
- Public-sector adaptations: Ukrainian services, Bulgarian and Portuguese fine-tunes.
- **Keywords:** Gemma 4, Apache 2.0, sovereignty

### [Semantic Blindness: 500,000 Sensors Confused an LLM](https://www.youtube.com/watch?v=EUsPvBeIx70)
- **Speakers:** Raahul Singh & Vanč Levstik (Phaidra) · **Date:** 2026-07-12
- LLMs get confused by huge lists of unstandardized equipment names.
- Planner LLM + deterministic resolver (set operations, pattern generation).
- Flat query cost instead of linear growth with hardware.
- Eval tokens cut from ~116M to ~390K.
- **Keywords:** semantic blindness, deterministic resolver, data centers

### [Citation Needed: Provenance for LLM-Built Knowledge Graphs](https://www.youtube.com/watch?v=H7puB0RwJMM)
- **Speaker:** Daniel Chalef (Zep AI) · **Date:** 2026-07-22
- Not covered in Gemini's answer (title only).

### [How We Got LLMs to Recommend Our Open Source Library](https://www.youtube.com/watch?v=V_5bn4q-vAI)
- **Speaker:** Christopher Burns (Inth) · **Date:** 2026-08-26
- Token-efficient tactics so LLMs understand and recommend an OSS tool (cookie-banner library c15t).
- Scaled from early traction to millions of downloads while iterating on developer context.
- **Keywords:** LLM discoverability, docs for LLMs, open source

### [Why LLM Recommenders Will Be AI's Biggest Consumer App](https://www.youtube.com/watch?v=lIgdnF0s0kQ)
- **Speaker:** Devansh Tandon (Meta) · **Date:** 2026-09-25
- Recommenders scale by power laws: "tokens in, engagement out".
- Four paradigms from two-tower to LLM-native sequential models.
- Five-layer cake: Semantic IDs, base model, pre-training, post-training, surface fine-tuning.
- Semantic IDs compress content into discrete tokens.
- **Keywords:** semantic IDs, LLM recommenders, scaling laws

### [Distill the LLM, Don't Serve It: Search & Personalization at DoorDash](https://www.youtube.com/watch?v=ACPEpji5NV4)
- **Speaker:** Raghav Saboo (DoorDash) · **Date:** 2026-09-25
- Discovery as semantic understanding, not just engagement optimization.
- Primitives: supervision, catalog semantics, semantic personalization, steerable content generation.
- Heavy reasoning distilled to offline labels and semantic IDs.
- +4-5% MRR; higher conversion in pet supplies and pantry restock.
- **Keywords:** distillation, MRR, marketplace search

### [Parsing the Epstein Files for JMail](https://www.youtube.com/watch?v=HGfsfKaVuGY)
- **Speakers:** Palak Agarwal & Omar Alhait (Reducto) · **Date:** 2026-10-11
- Agentic OCR / rasterization parsing for complex layouts, rotations and tables.
- Jmail parsed 3M+ messy, redacted government PDF pages.
- Structured schema extraction plus fast product shipping.
- **Keywords:** Reducto, OCR, Jmail, document extraction

### [Your Fridge Is a Valid Payment Device](https://www.youtube.com/watch?v=gonAewBZxfU)
- **Speakers:** Eleonora Drykina & Nina Žižakić (In The Pocket) · **Date:** 2026-10-14
- Not covered in Gemini's answer (title only).

## Glossary
| Term | Definition |
|---|---|
| Semantic ID | Discrete token sequence representing an item so an LLM can sequence and reason over it |
| Semantic blindness | LLM confusion when fed huge lists of unstructured identifiers |
| Agentic retrieval | Agent plans, searches, evaluates and iterates instead of one top-k pass |
| Rasterization parsing | Rendering pages to images so vision models read layout like a human |
| MRR | Mean Reciprocal Rank, a ranking-quality metric |
| Two-tower model | Classic recommender with separate user and item encoders |

## Background and context
- **OpenRAG:** its repo describes it as "a comprehensive Retrieval-Augmented Generation platform" that uses Langflow for ingestion and retrieval workflows, with OpenSearch and Docling ([GitHub langflow-ai/openrag](https://github.com/langflow-ai/openrag)).
- **Docling:** parses PDF, DOCX, PPTX, HTML and more, with layout, reading order and table structure, and supports "local execution capabilities for sensitive data and air-gapped environments" ([GitHub docling-project/docling](https://github.com/docling-project/docling)).

## References
- Videos: [4TxOBhDRRCM](https://www.youtube.com/watch?v=4TxOBhDRRCM) · [5YSJEP0HWzM](https://www.youtube.com/watch?v=5YSJEP0HWzM) · [SS-A8sE7hkw](https://www.youtube.com/watch?v=SS-A8sE7hkw) · [EUsPvBeIx70](https://www.youtube.com/watch?v=EUsPvBeIx70) · [H7puB0RwJMM](https://www.youtube.com/watch?v=H7puB0RwJMM) · [V_5bn4q-vAI](https://www.youtube.com/watch?v=V_5bn4q-vAI) · [lIgdnF0s0kQ](https://www.youtube.com/watch?v=lIgdnF0s0kQ) · [ACPEpji5NV4](https://www.youtube.com/watch?v=ACPEpji5NV4) · [HGfsfKaVuGY](https://www.youtube.com/watch?v=HGfsfKaVuGY) · [gonAewBZxfU](https://www.youtube.com/watch?v=gonAewBZxfU)
- https://github.com/langflow-ai/openrag
- https://github.com/docling-project/docling
- Gemini notebook `b6900cee-4ab1-4fe5-96c2-eca2ec8e8a79` (Nabat account)
- Index: [[README]]
