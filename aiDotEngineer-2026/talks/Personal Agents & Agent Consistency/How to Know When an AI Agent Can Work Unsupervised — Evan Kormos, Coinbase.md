---
title: "How to Know When an AI Agent Can Work Unsupervised"
speaker: ["Evan Kormos"]
company: Coinbase
date: 2026-10-19
url: https://www.youtube.com/watch?v=_4Ph2dhmUFI
batch: "Personal Agents & Agent Consistency"
format: talk (~17 min, slides, no Q&A in captions)
tags: [policy-driven-workflows, dag, evaluation, trust-ramp, human-in-the-loop, sampling, financial-services]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Personal Agents & Agent Consistency]]

# How to Know When an AI Agent Can Work Unsupervised — Evan Kormos (Coinbase)

Captions: "Evan Cormos", building software "for 20 years", last 15 in enterprise financial services ([0:18](https://youtu.be/_4Ph2dhmUFI?t=18)), "a player coach at Coinbase" ([0:23](https://youtu.be/_4Ph2dhmUFI?t=23)); spelling per metadata. "chaining" (~1:45) = changing. **Coverage:** all 403 available caption segments (0:12–17:25) read; caption-free 4:29–4:39 and 5:41–5:51 (cause unknown, audio not checked; mid-slides). Slides and references not seen. No Q&A captioned.

## TL;DR
- Policy = "the original system prompt" ([1:04](https://youtu.be/_4Ph2dhmUFI?t=64)) of an organization, using "must, may, and" should ([1:13](https://youtu.be/_4Ph2dhmUFI?t=73)). Separate policy (build state) from the running system (run state) ([1:37](https://youtu.be/_4Ph2dhmUFI?t=97)). In "people, process, and technology" ([2:29](https://youtu.be/_4Ph2dhmUFI?t=149)), agents cut across all three; focus: where agents meet process.
- Map workflows: gated flows (change approval, customer verification). Agents make parallel independent reviews affordable while keeping required checks. Represent as a "directed acyclic graph" ([4:05](https://youtu.be/_4Ph2dhmUFI?t=245)) — e.g. "Apache Airflow" ([4:20](https://youtu.be/_4Ph2dhmUFI?t=260)) — for "commercial lending" ([4:47](https://youtu.be/_4Ph2dhmUFI?t=287)), listing "a token" on an exchange ([4:56](https://youtu.be/_4Ph2dhmUFI?t=296)), regulated software delivery.
- Inside a node it's a loop (e.g. code review iterate until good enough) — a "directed cyclic graph or DCG" ([6:38](https://youtu.be/_4Ph2dhmUFI?t=398)), managed with e.g. "LangGraph" ([6:45](https://youtu.be/_4Ph2dhmUFI?t=405)). Outer policy boundary; "exception flows" ([7:27](https://youtu.be/_4Ph2dhmUFI?t=447)) for cancelled or insecure work. "Volume shifts" ([7:42](https://youtu.be/_4Ph2dhmUFI?t=462)) downstream when one stage speeds up, creating "bottlenecks" ([8:21](https://youtu.be/_4Ph2dhmUFI?t=501)); operational visibility matters more than workflow authoring.
- Inputs: trusted context; "inject the DAG state into our agent" ([10:11](https://youtu.be/_4Ph2dhmUFI?t=611)). The check defines good; the loop is "only as trustworthy as the check" ([10:56](https://youtu.be/_4Ph2dhmUFI?t=656)).
- Quality: traditional tests are a confidence mechanism; agents are "probabilistic" ([11:55](https://youtu.be/_4Ph2dhmUFI?t=715)), multiple answers acceptable, so use representative datasets, evals run "in repeated" series statistically ([12:23](https://youtu.be/_4Ph2dhmUFI?t=743)), and "traces" ([12:43](https://youtu.be/_4Ph2dhmUFI?t=763)).
- Where does the agent belong? Lending DAG: KYC, financials "in parallel" ([13:19](https://youtu.be/_4Ph2dhmUFI?t=799)), then credit memo, risk review, docs, decision. Per node: checkable against policy, "a bounded loop" ([13:43](https://youtu.be/_4Ph2dhmUFI?t=823)), traceable, can "fall back to a human" ([13:45](https://youtu.be/_4Ph2dhmUFI?t=825))? The decision node stays human-driven; harder to "hill climb" ([14:25](https://youtu.be/_4Ph2dhmUFI?t=865)).
- Trust ramp: day one "supervised" ([14:37](https://youtu.be/_4Ph2dhmUFI?t=877)) with SMEs defining good; when measured confidence reaches a "policy threshold" ([15:09](https://youtu.be/_4Ph2dhmUFI?t=909)), move to "sampling" ([15:11](https://youtu.be/_4Ph2dhmUFI?t=911)) plus trace-based evals; then humans handle "exceptions" ([15:35](https://youtu.be/_4Ph2dhmUFI?t=935)) while still refining datasets.
- Takeaways: "deterministic on the outside" and "adaptive on the inside" ([16:07](https://youtu.be/_4Ph2dhmUFI?t=967)–[16:09](https://youtu.be/_4Ph2dhmUFI?t=969)); quality through evaluation; "Quality is a team sport" ([16:46](https://youtu.be/_4Ph2dhmUFI?t=1006)).

## Architecture
```mermaid
flowchart LR
  POL[Policy must may should] --> DAG[Deterministic outer DAG]
  DAG --> N1[KYC agent node]
  DAG --> N2[Financials agent node]
  N1 --> CM[Credit memo loop DCG]
  N2 --> CM
  CM --> RR[Risk review]
  RR --> DEC[Human decision against policy]
  EV[Evals and traces] --> TR[Trust ramp supervised then sampling then exceptions]
  TR --> CM
```

## Evidence
- Framework talk; no metrics.

## Lessons
- Graduate autonomy per node by measured confidence against a policy threshold, not by feel.

## Quotes
- "only as trustworthy as the check." ([10:56](https://youtu.be/_4Ph2dhmUFI?t=656))

## Q&A
None in captions.

## Our analysis: layered context for Mahdi
- Reliable AI: one of the clearest trust-ramp models — supervised → sampled → exception-only — directly usable in Mahdi's framing.
- Software factories: deterministic outside, adaptive inside is a compact factory design principle; pairs with Diane Lin's repeated-run evals.

## Key concepts
[[Trust ramp]] · [[Policy as system prompt]] · [[Directed acyclic graph]] · [[Bounded agent loops]] · [[Repeated evaluation]] · [[Sampling review]] · [[Human in the loop]]

## Open questions
- What confidence thresholds were used in practice at Coinbase? Not stated.

## References
- Talk: https://www.youtube.com/watch?v=_4Ph2dhmUFI
