---
title: "If we want them to do Knowledge Work, design them as Knowledge Agents"
speaker: ["Benjamin Clavié"]
company: Mixedbread
date: 2026-09-16
url: https://www.youtube.com/watch?v=O84lhGc1OOI
batch: "Agent Runtimes & Architecture"
format: talk (~17 min, slides with benchmark charts; questions invited at end, none captioned)
tags: [knowledge-agents, retrieval, search-tools, bm25, multimodal-search, sub-agents, oracle-gap, library-history]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Runtimes & Architecture]]

# If we want them to do Knowledge Work, design them as Knowledge Agents — Benjamin Clavié (Mixedbread)

Captions: "I'm Ben Clavier. I worked at Mix Bread" ([0:17](https://youtu.be/O84lhGc1OOI?t=17)), French, lives in "Tokyo" ([0:22](https://youtu.be/O84lhGc1OOI?t=22)). Caption issues: "pin case"/"pakis" ([6:13](https://youtu.be/O84lhGc1OOI?t=373), [8:32](https://youtu.be/O84lhGc1OOI?t=512)) = Pinakes (Callimachus's catalogue); "browse comp plus" ([9:26](https://youtu.be/O84lhGc1OOI?t=566)) = BrowseComp-Plus; "MQA" ([12:46](https://youtu.be/O84lhGc1OOI?t=766)) benchmark name as captioned (unverified); "Gina" ([13:39](https://youtu.be/O84lhGc1OOI?t=819)) likely = Jina; "889.8" ([10:29](https://youtu.be/O84lhGc1OOI?t=629)) likely 89.8; "grape queries" ([16:22](https://youtu.be/O84lhGc1OOI?t=982)) = grep queries; "overfeit" ([15:56](https://youtu.be/O84lhGc1OOI?t=956)) = overfit; "PM25" = BM25. BrowseComp-Plus is described as "200,000 documents" ([9:33](https://youtu.be/O84lhGc1OOI?t=573)) then "100,000 documents" ([11:16](https://youtu.be/O84lhGc1OOI?t=676)) — inconsistent as captioned. Vendor-affiliated benchmark results (Mixedbread tools). **Coverage:** all 525 available caption segments (0:01–17:34) read; caption-free 0:01–0:13 (intro), cause unknown, audio not checked. Charts not seen. He offers "two minutes for questions" ([17:29](https://youtu.be/O84lhGc1OOI?t=1049)) but captions end with applause; no Q&A captioned.

## TL;DR
- Eras: early RAG "talk to your PDF" ([0:54](https://youtu.be/O84lhGc1OOI?t=54)) → coding agents → knowledge agents. Knowledge work is "a big supererset" (as captioned, [1:33](https://youtu.be/O84lhGc1OOI?t=93)): legal, finance, medical, code.
- Definitions: work whose "main input is information" ([2:29](https://youtu.be/O84lhGc1OOI?t=149)–[2:31](https://youtu.be/O84lhGc1OOI?t=151)), ambiguous and diffuse, output a judgment or decision; topologically, "if you need search it's a knowledge problem" ([3:09](https://youtu.be/O84lhGc1OOI?t=189)). Most of the "service economy" ([3:19](https://youtu.be/O84lhGc1OOI?t=199)).
- Code is a special case: "not all knowledge is code" ([3:55](https://youtu.be/O84lhGc1OOI?t=235)); code has "very durable cues" ([3:59](https://youtu.be/O84lhGc1OOI?t=239)) (identifiers, paths), is greppable, and coding tasks are tightly scoped. Elsewhere meaning is implicit — "30 days" ([5:16](https://youtu.be/O84lhGc1OOI?t=316)) could be deadline, grace period, retention rule — and "the search starts from an intent" ([5:30](https://youtu.be/O84lhGc1OOI?t=330)).
- History: a tool loop — writing, the Pinakes in "Alexandria" ([6:13](https://youtu.be/O84lhGc1OOI?t=373)), bibliographies, "Dewey" ([6:29](https://youtu.be/O84lhGc1OOI?t=389)), search engines — and an organization loop — "polymath" ([6:42](https://youtu.be/O84lhGc1OOI?t=402)), "monasteries" ([6:51](https://youtu.be/O84lhGc1OOI?t=411)), universities, bureaucracies, specialised firms — actually one self-optimizing loop. Tools are "not neutral" ([8:04](https://youtu.be/O84lhGc1OOI?t=484)): they decide whether a task scales (weeks in Alexandria vs "10 minutes" with a catalogue, [8:45](https://youtu.be/O84lhGc1OOI?t=525)).
- BrowseComp-Plus ([9:26](https://youtu.be/O84lhGc1OOI?t=566)): unoptimized BM25 ~"60%" ([10:11](https://youtu.be/O84lhGc1OOI?t=611)) — "optimize your baselines"; optimized 70–80; best hybrid harness "98" ([10:23](https://youtu.be/O84lhGc1OOI?t=623)); plateau 89.8 → "90.2" is run variance ([10:32](https://youtu.be/O84lhGc1OOI?t=632)); but 90.2 reached with "20% fewer tool calls" ([10:42](https://youtu.be/O84lhGc1OOI?t=642)), ~"5%" of the unoptimized baseline's spend ([10:52](https://youtu.be/O84lhGc1OOI?t=652)); "eight calls" vs 25 makes a workflow viable ([11:03](https://youtu.be/O84lhGc1OOI?t=663)).
- Real knowledge work: client → law-firm "partner" ([11:32](https://youtu.be/O84lhGc1OOI?t=692)) decomposes → assistants research and produce a "memo" ([12:04](https://youtu.be/O84lhGc1OOI?t=724)). Unlike coding, where you already decomposed the ticket.
- Enterprise PDF benchmark ("MQA", Hugging Face + "snowflake", [12:46](https://youtu.be/O84lhGc1OOI?t=766)–[12:52](https://youtu.be/O84lhGc1OOI?t=772)): with BM25 a human and "Gemini 3" hit the same ceiling ([13:12](https://youtu.be/O84lhGc1OOI?t=792)); multimodal search (Jina and Mixedbread) jumps; agent "88.9" vs human "99.4" ([13:59](https://youtu.be/O84lhGc1OOI?t=839)–[14:00](https://youtu.be/O84lhGc1OOI?t=840)); adding the Mixedbread agent with searcher sub-agents writing memos adds "3.5 points" ([14:43](https://youtu.be/O84lhGc1OOI?t=883)); "oracle gap" ([14:47](https://youtu.be/O84lhGc1OOI?t=887)) from ~10 to ~6 points — "a 40% reduction in mistakes" ([15:03](https://youtu.be/O84lhGc1OOI?t=903)).
- Takeaways: borrow centuries of knowledge-work organization ("empires used to have librarians", [15:35](https://youtu.be/O84lhGc1OOI?t=935)); don't "overfeit" on tools ([15:56](https://youtu.be/O84lhGc1OOI?t=956)) — tools overcome ceilings and must be co-designed with agents (agents overuse "grape queries", [16:22](https://youtu.be/O84lhGc1OOI?t=982)); grep, BM25, semantic search are each a "primitive" ([16:42](https://youtu.be/O84lhGc1OOI?t=1002)–[16:46](https://youtu.be/O84lhGc1OOI?t=1006)); context is finite even at 100 "million token" ([17:04](https://youtu.be/O84lhGc1OOI?t=1024)), so orchestrate decomposition.

## Architecture
```mermaid
flowchart LR
  Q[Open-ended client question] --> O[Orchestrator agent like law partner]
  O --> S1[Searcher subagent aspect 1]
  O --> S2[Searcher subagent aspect 2]
  S1 --> T[Search primitives grep, BM25, multimodal semantic]
  S2 --> T
  S1 --> M[Memos]
  S2 --> M
  M --> O
  O --> A[Answer or judgment]
```

## Evidence
- BrowseComp-Plus and an enterprise PDF benchmark; figures as he read them from slides; vendor's own systems on top.

## Lessons
- Optimize baselines and count tool calls as cost; decompose open questions into searcher subagents.

## Quotes
- "not all knowledge is code." ([3:55](https://youtu.be/O84lhGc1OOI?t=235))
- "the search starts from an intent." ([5:30](https://youtu.be/O84lhGc1OOI?t=330))

## Q&A
Questions invited ([17:29](https://youtu.be/O84lhGc1OOI?t=1049)); none captioned.

## Our analysis: layered context for Mahdi
- Librarian lens: the most directly on-brand talk for Mahdi — Pinakes, Dewey, catalogues and reference-interview decomposition framed as agent architecture. Strong anchor for a librarians designed knowledge agents first narrative.
- Reliable AI: the oracle gap is a useful, explainable retrieval-quality metric.

## Key concepts
[[Knowledge agents]] · [[Knowledge work]] · [[Search primitives]] · [[Oracle gap]] · [[Searcher subagents]] · [[BM25]] · [[Multimodal retrieval]] · [[Library catalogues]]

## Open questions
- How do searcher memos preserve citations/provenance back to sources?

## References
- Talk: https://www.youtube.com/watch?v=O84lhGc1OOI
