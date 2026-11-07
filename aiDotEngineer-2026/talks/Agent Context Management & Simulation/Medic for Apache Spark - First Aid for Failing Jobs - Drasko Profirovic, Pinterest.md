---
title: "Medic for Apache Spark - First Aid for Failing Jobs"
speaker: ["Drasko Profirovic"]
company: Pinterest
date: 2026-07-19
url: https://www.youtube.com/watch?v=0RNNfxpdbQk
batch: "Agent Context Management & Simulation"
format: "recorded talk (~11 min, no Q&A)"
tags: [diagnostics-agent, spark, record-replay-tests, log-classification, metrics-as-images, multi-agent, langgraph]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Context Management & Simulation]]

# Medic for Apache Spark — Drasko Profirovic (Pinterest)

Captions spell the name "Draško Proferović"; metadata has Drasko Profirovic. He is a "staff engineer at Pinterest" ([0:04](https://youtu.be/0RNNfxpdbQk?t=4)). Captions write "React" for ReAct and "Cloud Code" for Claude Code. **Coverage:** all 294 available caption segments read (0:01–11:13). No caption-free stretches of 10 s or more. No Q&A.

## TL;DR
- Motivation: support rotations are a "never-ending" stream ([0:50](https://youtu.be/0RNNfxpdbQk?t=50)). The vision: ask "Why did a job fail" ([1:38](https://youtu.be/0RNNfxpdbQk?t=98)) and get an evidence-backed report with grounded fixes, on Slack and the "Airflow" UI ([2:00](https://youtu.be/0RNNfxpdbQk?t=120)).
- Evolution:
  1. MCP over data resources, which needed careful human prompting.
  2. A single "React" (ReAct) agent ([2:31](https://youtu.be/0RNNfxpdbQk?t=151)). Beta problems: prompt tuning "unsustainable" ([3:00](https://youtu.be/0RNNfxpdbQk?t=180)), inconsistent quality, "context window issues" ([3:21](https://youtu.be/0RNNfxpdbQk?t=201)) from logs, and manual tests that were "anecdotal" ([3:42](https://youtu.be/0RNNfxpdbQk?t=222)).
  3. Observability: OTel to "LangFuse" ([3:59](https://youtu.be/0RNNfxpdbQk?t=239)), with "waterfall" views ([4:03](https://youtu.be/0RNNfxpdbQk?t=243)).
     - E2E harness: "record mode" ([4:38](https://youtu.be/0RNNfxpdbQk?t=278)) captures tool responses as checked-in fixtures; "Playback" mode ([4:49](https://youtu.be/0RNNfxpdbQk?t=289)) runs on them; offline evals grade the report, e.g. a limit of "three suggested" fixes ([5:07](https://youtu.be/0RNNfxpdbQk?t=307)).
  4. Logs: many exceptions are "benign" ([5:41](https://youtu.be/0RNNfxpdbQk?t=341)). "regex" filters ([5:51](https://youtu.be/0RNNfxpdbQk?t=351)) gave way to an exception "classifier" pipeline ([5:59](https://youtu.be/0RNNfxpdbQk?t=359)): exceptions common in successful jobs are "red herrings" ([6:07](https://youtu.be/0RNNfxpdbQk?t=367)). Fingerprint, cluster, rank. Two tools: "top K" truncated exceptions ([6:28](https://youtu.be/0RNNfxpdbQk?t=388)) or full detail.
  5. Metrics: a "quarantine" sub-agent ([7:11](https://youtu.be/0RNNfxpdbQk?t=431)) renders time series as a "Grafana"-like collage ([7:24](https://youtu.be/0RNNfxpdbQk?t=444)) annotated with "min and max" ([7:29](https://youtu.be/0RNNfxpdbQk?t=449)). This gives a fixed token cost per job and spots executors dropping to "zero" ([7:57](https://youtu.be/0RNNfxpdbQk?t=477)).
  6. Multi-agent on LangGraph's "deep agent" library ([8:28](https://youtu.be/0RNNfxpdbQk?t=508)), with a "to-do list" and virtual FS ([8:40](https://youtu.be/0RNNfxpdbQk?t=520)). Adding a prompt extended it to Spark "SQL" optimization ([9:24](https://youtu.be/0RNNfxpdbQk?t=564)).
- The flow:
  1. "intent" classification ([9:32](https://youtu.be/0RNNfxpdbQk?t=572)).
  2. Triage generates failure "hypotheses" ([9:50](https://youtu.be/0RNNfxpdbQk?t=590)).
  3. Research agents test them in "parallel" ([9:54](https://youtu.be/0RNNfxpdbQk?t=594)).
  4. The supervisor picks the top root cause.
  5. A "healer" agent ([10:07](https://youtu.be/0RNNfxpdbQk?t=607)) remediates using "runbooks" in a vector DB ([10:10](https://youtu.be/0RNNfxpdbQk?t=610)).
  6. The supervisor formats the report.
- LangGraph workflows were "brittle" ([10:44](https://youtu.be/0RNNfxpdbQk?t=644)) compared with ReAct. Next: "user feedback" learning ([10:52](https://youtu.be/0RNNfxpdbQk?t=652)), then "Flink" and Trino ([11:03](https://youtu.be/0RNNfxpdbQk?t=663)).

## Architecture
```mermaid
flowchart TD
  Q[User question] --> IC[Intent classifier]
  IC --> TRI[Triage agent]
  TRI --> H[Failure hypotheses]
  H --> RA[Parallel research agents]
  LOG[Exception classifier top K] --> RA
  MET[Metrics subagent image collage] --> RA
  RA --> SUP[Supervisor picks root cause]
  SUP --> HEAL[Healer agent runbooks vector DB]
  HEAL --> REP[Final report]
  FIX[Recorded fixtures playback evals] -.-> TRI
```

## Evidence
- He claims a substantial drop in wrong root causes from the log work, without numbers.

## Lessons
- Filter by what also appears in successful runs. Render metrics as images for a bounded token cost. Record and replay fixtures as regression tests.

## Quotes
- "Prompt tuning became unsustainable." ([3:00](https://youtu.be/0RNNfxpdbQk?t=180))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Reliable AI:** an excellent production case. The record/playback approach matches the Microsoft replay talk in batch 16, and hypothesis-parallel research mirrors scientific method.
- **Library angle:** "red herring" filtering is like a stopword list learned from successful runs.

## Key concepts (prospective pages)
[[Diagnostics agent]] · [[Record and playback fixtures]] · [[Exception classification]] · [[Metrics as images]] · [[Hypothesis-driven agents]] · [[Healer agent]]

## Open questions
- What is the measured root-cause accuracy before and after?

## References
- Talk: https://www.youtube.com/watch?v=0RNNfxpdbQk
