---
title: "Document Context Layer for AI Agents"
speaker: Jerry Liu
company: LlamaIndex
date: 2026-09-23
url: https://www.youtube.com/watch?v=RQi7x-navxU
batch: "Agents at Scale (Google & Edge)"
format: talk (~22 min)
tags: [documents, ocr, parsing, liteparse, llamaparse, parsebench, extraction, retrieval]
transcript: youtube-transcript-api (635 segments)
---
Up: [[Agents at Scale (Google & Edge)]]

# Document Context Layer for AI Agents — Jerry Liu (LlamaIndex)

## TL;DR
"Context really is everything. In the end, you could have a infinitely smart agents", but the value depends on giving them organizational context. Much of that context sits in "over 10 trillion plus pages of human native knowledge locked up within PDFs, PowerPoints, Word documents, and Excel sheets".

Retrieval complexity used to live in **naive RAG** (chunk → embed → top-k, from January 2023). Agent harnesses such as Claude Code, Codex and OpenClaw now absorb it. What they need from below is a **document context layer** with three tiers:
1. **Parsing.** LlamaParse is a hybrid pipeline plus VLM for accuracy. **LiteParse** is a free, Rust-based open-source parser, "the fastest open-source parser out there", for in-loop scanning.
2. **Semantic/storage.** Extraction with "granular citations all the way back to the source document" and confidence scores. Search via "BM25, grep, vector search, reading, and scrolling".
3. **Repeatable workflows** for invoices, KYC and claims, where institutions "need like 99 to almost 100% accuracy".

LlamaIndex published **ParseBench**, with "2,000 human-verified pages", to measure parsing for agents.

## The problem
- Agents generate and consume more and more documents. Legacy formats are built for print, not for tokens.
- Generic OCR is "not up for the task" on tables, charts and reading order ([13:45](https://youtu.be/RQi7x-navxU?t=825)).
- Running heavy VLM parsing on every page is too slow and costly inside an agent loop.
- High-stakes extraction: "the downside of an incorrect extraction is you completely mess up your financial model" ([15:17](https://youtu.be/RQi7x-navxU?t=917)).

## Solution architecture
```mermaid
flowchart TB
  Src[(SharePoint · Box · Dropbox · S3<br/>PDF · PPT · DOCX · XLSX)] --> L1
  subgraph L1[1 · Parsing layer]
    LP[LiteParse - Rust, fast, OSS] -->|hard page: table/chart| VLM[LlamaParse / VLM tool]
  end
  L1 --> L2
  subgraph L2[2 · Semantic & storage]
    Ex[Structured extraction<br/>citations + confidence]
    Se[BM25 · grep · vector · read · scroll]
  end
  L2 --> L3[3 · Repeatable workflows<br/>invoices · KYC · claims]
  L2 --> Agent[Agent harness<br/>Claude Code · Codex · OpenClaw]
```

## Implementation details
- **Retrieval moved into the agent.** With "Claude Code, Claude Code Work, Open Claw, Codex … the retrieval complexity has started to get baked into the agent layer" ([2:38](https://youtu.be/RQi7x-navxU?t=158)).
- **Layer purpose.** "digitalizing … the vast troves of PDFs, PowerPoints, and Word documents into kind of accurate token efficient context … markdown, metadata" ([7:01](https://youtu.be/RQi7x-navxU?t=421)).
- **Two-speed parsing in the loop.** "they'll do like a fast pass over all the documents first … scan through all the context extremely efficiently, um, and then if actually needs to dive" deeper they call a VLM parser "as a tool" ([17:48](https://youtu.be/RQi7x-navxU?t=1068)).
- **LiteParse.** "Rust-based. It is the fastest open-source parser out there. It is completely free … MIT or Apache license" ([17:15](https://youtu.be/RQi7x-navxU?t=1035)).
- **ParseBench.** "2,000 human-verified pages. It measures tables, charts, content faithfulness, semantic formatting", and it is optimized for how agents understand documents "instead of like syntactic correctness". It is public at parsebench.ai and on Hugging Face and Kaggle ([13:54](https://youtu.be/RQi7x-navxU?t=834)).
- **Workflows vs. agents.** "If there is a repeatable workflow, like invoice processing, KYC, or claims, instead of always offloading it to a generalized agent, how do you actually develop some sort of specialized workflow" ([7:48](https://youtu.be/RQi7x-navxU?t=468)).

## Numbers
| Metric | Value | Source |
|---|---|---|
| Pages in documents worldwide | 10T+ | 6:35 |
| ParseBench size | 2,000 human-verified pages | 13:54 |
| Regulated accuracy need | 99–~100% | 15:17 |
| Scale example | "a million invoices" | 19:06 |

## What failed first
- Naive RAG from 2023, with fixed chunks and top-k, was too rigid for agents.
- VLM-only parsing was too slow and expensive for the agent loop, which led to the LiteParse fast pass.

## Lessons
1. Parse fast first, then escalate only the hard pages.
2. Give agents **several retrieval tools** (grep and BM25 plus vectors), not just embeddings.
3. Require citations and confidence for every extracted field.
4. Hard-code repeatable high-volume flows as workflows.

## Verified quotes
> "you could have a infinitely smart agents, but your ability to actually get value out of this infinitely AI agent" — 5:38

> "It is the fastest open-source parser out there. It is completely free" — 17:16

## Tools
LlamaIndex, LlamaParse, LiteParse, ParseBench (parsebench.ai), BM25, grep, vector search, Claude Code, Codex, OpenClaw, SharePoint, Box, S3, Snowflake, Databricks.

## Related
[[Agentic Sites]] · [[Agent Speedrun]] · [[Event-Sourced Agent Harness Using Stream Processors]]
