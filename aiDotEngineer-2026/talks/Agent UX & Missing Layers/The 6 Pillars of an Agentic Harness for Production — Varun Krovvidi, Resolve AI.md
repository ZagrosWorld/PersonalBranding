---
title: "The 6 Pillars of an Agentic Harness for Production"
speaker: ["Varun Krovvidi"]
company: Resolve AI
date: 2026-10-06
url: https://www.youtube.com/watch?v=eXA2tjRZIbY
batch: "Agent UX & Missing Layers"
format: talk with demo (~21 min, no Q&A)
tags: [agent-harness, sre-agents, incident-response, model-orchestration, causal-reasoning, guardrails, evals, resolve-ai, vendor-talk]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent UX & Missing Layers]]

# The 6 Pillars of an Agentic Harness for Production — Varun Krovvidi (Resolve AI)

Self-introduced, captioned "my name is Vun", part of the team at Resolve AI ([0:19](https://youtu.be/eXA2tjRZIbY?t=19)); name per metadata. Caption issues: "Satya Adela" ([4:37](https://youtu.be/eXA2tjRZIbY?t=277)) = Satya Nadella; "Graphfana" ([16:25](https://youtu.be/eXA2tjRZIbY?t=985)) = Grafana; "pull inmemes" ≈ pull in people. "70% of our time" in production ([2:31](https://youtu.be/eXA2tjRZIbY?t=151)) is his claim. Note: the captions enumerate six pillars at [12:11](https://youtu.be/eXA2tjRZIbY?t=731) onward, but list five named items plus evals (model orchestration, context engineering, causal reasoning, governed actions, learning system, evals). **Coverage:** all 558 available caption segments (0:01–21:02) read; caption-free stretches ≥10 s: 0:01–0:12 and 20:45–21:02 (end, [music]; audio not checked); demo UI not seen.

## TL;DR
- Resolve builds "AI for prod" ([0:24](https://youtu.be/eXA2tjRZIbY?t=24)) — agents to run and fix software. Few can say "90%" of on-call is AI-done ([1:03](https://youtu.be/eXA2tjRZIbY?t=63)).
- Why coding went first: code is "self-documenting" ([1:50](https://youtu.be/eXA2tjRZIbY?t=110)), modular, "single domain" ([2:11](https://youtu.be/eXA2tjRZIbY?t=131)); yet "70% of our time" is running/fixing production ([2:31](https://youtu.be/eXA2tjRZIbY?t=151)). Healthcare analogy: on-call = "Tylenol" ([3:07](https://youtu.be/eXA2tjRZIbY?t=187)); incidents = "surgery" ([3:21](https://youtu.be/eXA2tjRZIbY?t=201)); maintenance = "daily vitamins" ([3:31](https://youtu.be/eXA2tjRZIbY?t=211)).
- Context: AI-generated code issues in production; "the era of bottomless" AI is over ([4:14](https://youtu.be/eXA2tjRZIbY?t=254)); Satya Nadella on architecture above models ([4:37](https://youtu.be/eXA2tjRZIbY?t=277)); single-correct-answer tasks hit the "last mile" ([5:18](https://youtu.be/eXA2tjRZIbY?t=318)); prod is "multiplayer" ([5:32](https://youtu.be/eXA2tjRZIbY?t=332)). Three agent categories: on-call, incident, ambient background ([6:23](https://youtu.be/eXA2tjRZIbY?t=383)).
- Cracks at scale: "anchoring bias" ([7:38](https://youtu.be/eXA2tjRZIbY?t=458)); model "treadmill" ([7:53](https://youtu.be/eXA2tjRZIbY?t=473)) and per-task model fit; too much context → "overexplore" ([9:09](https://youtu.be/eXA2tjRZIbY?t=549)), too little → "underexplore" ([9:18](https://youtu.be/eXA2tjRZIbY?t=558)); "telemetry is literally infinite" ([9:32](https://youtu.be/eXA2tjRZIbY?t=572)); models give "coherent answers, but not causality" ([10:03](https://youtu.be/eXA2tjRZIbY?t=603)), will "agree with you" ([9:58](https://youtu.be/eXA2tjRZIbY?t=598)); guardrails — deleting a file system/DB ([10:38](https://youtu.be/eXA2tjRZIbY?t=638)) needs "guard rails" ([10:55](https://youtu.be/eXA2tjRZIbY?t=655)) and "least privilege" ([11:00](https://youtu.be/eXA2tjRZIbY?t=660)); multiplayer + "temporal" context ([11:28](https://youtu.be/eXA2tjRZIbY?t=688)) so the "100th" investigation remembers prior ones ([11:37](https://youtu.be/eXA2tjRZIbY?t=697)).
- Pillars ([11:51](https://youtu.be/eXA2tjRZIbY?t=711)–[12:11](https://youtu.be/eXA2tjRZIbY?t=731)): (1) "model orchestration" ([12:13](https://youtu.be/eXA2tjRZIbY?t=733)) — treadmill + best model per task (Gemini images, OpenAI deterministic, Claude open-ended, as he characterizes); (2) context engineering — precise context, e.g. "graph rag" to start ([13:10](https://youtu.be/eXA2tjRZIbY?t=790)) plus precise tool calls; (3) "causal reasoning" ([13:34](https://youtu.be/eXA2tjRZIbY?t=814)) — root cause from a "causal chain of evidence" ([13:45](https://youtu.be/eXA2tjRZIbY?t=825)), else "low confidence" ([13:56](https://youtu.be/eXA2tjRZIbY?t=836)); (4) "governed" actions ([14:12](https://youtu.be/eXA2tjRZIbY?t=852)); (5) "learning system" ([14:36](https://youtu.be/eXA2tjRZIbY?t=876)) from user interactions; plus evals in "five" levels ([15:15](https://youtu.be/eXA2tjRZIbY?t=915)): positive, negative, trace path, score vs best engineer, calibration.
- Demo: "Graphfana" alerts in Slack ([16:25](https://youtu.be/eXA2tjRZIbY?t=985)); Resolve spins up "investigators" ([17:21](https://youtu.be/eXA2tjRZIbY?t=1041)) across code, infra, knowledge bases, observability; root cause = stale integrations; ruled out a coincident "GCP outage" ([18:29](https://youtu.be/eXA2tjRZIbY?t=1109)); pushed is this related to GCP outage ([19:06](https://youtu.be/eXA2tjRZIbY?t=1146)) it held to its evidence chain; "least" trust policy ([18:51](https://youtu.be/eXA2tjRZIbY?t=1131)); teammates pulled into a "virtual war room" ([19:59](https://youtu.be/eXA2tjRZIbY?t=1199)). Booth "L28" ([20:38](https://youtu.be/eXA2tjRZIbY?t=1238)).

## Architecture
```mermaid
flowchart LR
  AL[Alert in Slack] --> OR[Model orchestration]
  OR --> INV[Investigator agents]
  CE[Context engineering, graph rag, precise tools] --> INV
  INV --> CR[Causal chain of evidence]
  CR -->|weak chain| LOW[Low confidence, redirect]
  CR --> RC[Root cause and fix proposal]
  GOV[Governed actions, least privilege] --> RC
  RC --> HUM[Multiplayer war room]
  HUM --> LS[Learning system and evals]
  LS --> OR
```

## Evidence
- Product demo; no quantitative results in captions.

## Lessons
- Demand causal evidence chains and calibrated confidence from production agents.

## Quotes
- "coherent answers, but not causality" ([10:03](https://youtu.be/eXA2tjRZIbY?t=603))
- "telemetry is literally infinite" ([9:32](https://youtu.be/eXA2tjRZIbY?t=572))

## Q&A
None.

## Our analysis: layered context for Mahdi
- Reliable AI: resisting user pressure by anchoring to an evidence chain is an anti-sycophancy design pattern.
- Cross-batch: echoes Arize Signal (batch 10) and Unblocked's context engine.

## Key concepts
[[Agent harness]] · [[SRE agents]] · [[Model orchestration]] · [[Context engineering]] · [[Causal reasoning]] · [[Governed actions]] · [[Calibration]] · [[Evals]]

## Open questions
- How is the causal chain verified rather than generated?

## References
- Talk: https://www.youtube.com/watch?v=eXA2tjRZIbY
