---
title: "When Agents Meet Physical Data: The Other Physics of Agent Harnesses"
speaker: ["Dmitry Petrov"]
company: DataChain
date: 2026-07-19
url: https://www.youtube.com/watch?v=bUJgirn4_yc
batch: "Personal Agents & Agent Consistency"
format: talk (~27 min) with terminal demo, no Q&A in captions
tags: [data-harness, unstructured-data, multimodal, pydantic, incremental-processing, data-lineage, knowledge-base, datachain]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Personal Agents & Agent Consistency]]

# When Agents Meet Physical Data — Dmitry Petrov (DataChain)

Speaker does not state his name in captions; says he built "data version control" (DVC, "Git for data", [1:35](https://youtu.be/bUJgirn4_yc?t=95)) and now works on DataChain. Caption issues: "very houses" (~1:05) = warehouses; "by dentic" = Pydantic; "cloud code" = Claude Code; "data set GB" (~26:20) ≈ dataset DB (unclear); "multi-model" = multimodal; he says "unstructured" at ~1:05 and "structured" at ~5:20 where context implies the reverse — flagged as likely slips. Claims about Anthropic's "21%" ([0:49](https://youtu.be/bUJgirn4_yc?t=49)) and OpenAI's "six layers of context" ([1:00](https://youtu.be/bUJgirn4_yc?t=60)) are his citations, unverified. **Coverage:** all 631 available caption segments (0:02–27:30) read; one caption-free stretch 9:04–9:15 (cause unknown, audio not checked; during demo query). Terminal screens not seen. No Q&A captioned.

## TL;DR
- Agents are poor at data: Anthropic reportedly measured "only 21%" accuracy on data projects without harnesses/context ([0:49](https://youtu.be/bUJgirn4_yc?t=49)); OpenAI described "six layers of context" ([1:00](https://youtu.be/bUJgirn4_yc?t=60)). Those cover warehouse data; physical data (video, sensors, robot telemetry) is harder.
- Data harness needs: see the data, execute (legs), touch/verify/test (hands), remember results.
- Seeing: a few thousand files explode into millions of nested objects (clips → frames → objects → class/confidence) — a "neutron star" ([3:31](https://youtu.be/bUJgirn4_yc?t=211)). Usual fixes: "millions of JSONs" on S3 ([4:10](https://youtu.be/bUJgirn4_yc?t=250)), then a separate database with a second language. His answer: "Pydantic" schemas ([4:56](https://youtu.be/bUJgirn4_yc?t=296)) as one language for data, schemas and code, transpiled to SQL.
- Demo: "pip install" ([6:06](https://youtu.be/bUJgirn4_yc?t=366)), install skill, Claude Code, "skipping" permissions for speed ([6:35](https://youtu.be/bUJgirn4_yc?t=395)); "dashcam" motion analysis ([6:58](https://youtu.be/bUJgirn4_yc?t=418)). Harness asks scoping questions: "YOLO" model size ([7:41](https://youtu.be/bUJgirn4_yc?t=461)), velocity method, per-frame granularity, January "91 clip" set ([8:21](https://youtu.be/bUJgirn4_yc?t=501)). Took "24 minutes" ([8:41](https://youtu.be/bUJgirn4_yc?t=521)); then "82 out of 91" clips had people ([9:30](https://youtu.be/bUJgirn4_yc?t=570)) via a local DB query. 90 videos → "100,000" records ([11:02](https://youtu.be/bUJgirn4_yc?t=662)). Generated Pydantic model includes file path, checksums, "e-tag" ([12:36](https://youtu.be/bUJgirn4_yc?t=756)), bounding boxes.
- Execution engine: unlike warehouses, must be reinvented; alternatives "Ray or Spark" ([14:43](https://youtu.be/bUJgirn4_yc?t=883)), he likes the "Dask" model ([14:46](https://youtu.be/bUJgirn4_yc?t=886)). Typed Python functions (mapper/generator) connect storage to warehouse; scale by saying e.g. "40 machines" ([17:19](https://youtu.be/bUJgirn4_yc?t=1039)). "Incremental update" and checkpoints are a must ([18:38](https://youtu.be/bUJgirn4_yc?t=1118)) to avoid recomputing LLM-heavy processing after failures or new files.
- Testing: in data there's "only one current correct answer" (as captioned, [19:58](https://youtu.be/bUJgirn4_yc?t=1198)) — citing Anthropic. Avoid scripts over raw data; build metadata layers using dimensional modeling, "star schema", one big table ([20:44](https://youtu.be/bUJgirn4_yc?t=1244)). Agent checks whether it has suitable datasets; if not, builds a general reusable layer.
- Memory: share computed datasets to avoid paying repeatedly; knowledge base of MD files per dataset — description, session context, storage dependency, preview, schema, stats, and "source code" ([23:20](https://youtu.be/bUJgirn4_yc?t=1400)), "Probably the most important part" ([23:25](https://youtu.be/bUJgirn4_yc?t=1405)). Together they form "data lineage" ([25:09](https://youtu.be/bUJgirn4_yc?t=1509)).
- Conclusion: coding agents' intuition fails because "laws of physics" change ([26:49](https://youtu.be/bUJgirn4_yc?t=1609)); not "stronger models" ([26:55](https://youtu.be/bUJgirn4_yc?t=1615)) but a data harness.

## Architecture
```mermaid
flowchart TB
  OS[Object storage videos sensors] --> CE[Compute engine with LLM and models]
  CE --> DW[Warehouse datasets via Pydantic schemas]
  DW --> SL[Metadata slices star schema]
  SL --> KB[Knowledge base MD files with source code]
  KB --> AG[Coding agent with data harness skill]
  AG --> CE
  CP[Checkpoints incremental updates] --> CE
```

## Evidence
- Single demo: 91 clips, 24 minutes, ~100k records, 82/91 with people. Lab statistics cited secondhand.

## Lessons
- Make the agent ask scoping questions, persist structured metadata, process incrementally, and document datasets with code for reuse.

## Quotes
- "Probably the most important part here is" the source code ([23:25](https://youtu.be/bUJgirn4_yc?t=1405))

## Q&A
None in captions.

## Our analysis: layered context for Mahdi
- Librarian lens: per-dataset MD cards with provenance and lineage are catalogue records for data — strong overlap with metadata practice.
- Software factories: checkpointed, incremental pipelines are factory hygiene; note the demo skipped permissions, which is not a production practice.

## Key concepts
[[Data harness]] · [[Unstructured data]] · [[Pydantic schemas]] · [[Incremental processing]] · [[Data lineage]] · [[Dimensional modeling]] · [[DataChain]]

## Open questions
- How is correctness of LLM-extracted metadata tested at scale?

## References
- Talk: https://www.youtube.com/watch?v=bUJgirn4_yc
