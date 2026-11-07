---
title: "Your Agent Failed in Prod. Good Luck Reproducing It."
speaker: ["Tisha Chawla", "Susheem Koul"]
company: Microsoft
date: 2026-06-28
url: https://www.youtube.com/watch?v=Lc8zRh9muoY
batch: "Claude Agent SDK & Production Agents"
format: recorded talk (~14 min, slides and code demo, no Q&A)
tags: [replayability, nondeterminism, record-replay, stubbing, agent-testing, chronicle]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Claude Agent SDK & Production Agents]]

# Your Agent Failed in Prod. Good Luck Reproducing It. — Tisha Chawla & Susheem Koul (Microsoft)

The first speaker says "I am Tisha. I have Sachin with me" ([0:57](https://youtu.be/Lc8zRh9muoY?t=57)). Metadata names Susheem Koul; "Sachin" is probably a caption error, unverified. **Coverage:** all 378 available caption segments read (0:00–14:07). No caption-free stretches of 10 s or more. No Q&A. Code is at a QR link that was not captioned.

## TL;DR
- Scenario: "sell $1,000" of stock ([1:36](https://youtu.be/Lc8zRh9muoY?t=96)) becomes a quantity of 1,000 shares at "190" a share ([1:56](https://youtu.be/Lc8zRh9muoY?t=116)), a $190,000 error. The API returned OK in "30 milliseconds" ([2:12](https://youtu.be/Lc8zRh9muoY?t=132)), so no alerts fired.
- Turning the "temperature down" to zero ([2:37](https://youtu.be/Lc8zRh9muoY?t=157)) is a misconception: it repeats the same reasoning error and is not truly deterministic anyway (anecdotal "Reddit" and HN threads [3:09](https://youtu.be/Lc8zRh9muoY?t=189); "a thousand times" can return dozens of different responses [3:19](https://youtu.be/Lc8zRh9muoY?t=199)).
- Four first principles:
  - "argmax" sampling ≠ system determinism ([3:49](https://youtu.be/Lc8zRh9muoY?t=229)).
  - Floating point is not "associative" ([3:58](https://youtu.be/Lc8zRh9muoY?t=238)).
  - The culprit is "batch invariance" ([4:23](https://youtu.be/Lc8zRh9muoY?t=263)), not concurrency.
  - MoE expert "capacity" limits reroute tokens depending on the batch ([4:37](https://youtu.be/Lc8zRh9muoY?t=277)).
- Target the "same state transition" ([5:05](https://youtu.be/Lc8zRh9muoY?t=305)), not the same text: "determinism was never the North Star. Debugging was." ([5:30](https://youtu.be/Lc8zRh9muoY?t=330)). Distinguish "bitwise" determinism ([5:36](https://youtu.be/Lc8zRh9muoY?t=336)) from "replayability" ([5:39](https://youtu.be/Lc8zRh9muoY?t=339)).
- Record "at the boundary" ([6:33](https://youtu.be/Lc8zRh9muoY?t=393)), not at the "network layer" ([6:20](https://youtu.be/Lc8zRh9muoY?t=380)). Capture each node's inputs and outputs plus versions.
- "Chronicle" ([7:25](https://youtu.be/Lc8zRh9muoY?t=445)) is a proof of concept with a boundary annotation on methods: tool, LLM or retrieval.
  - Demo: the "Acme" trace ([8:44](https://youtu.be/Lc8zRh9muoY?t=524)) shows the LLM node creating quantity 1,000.
  - Fix with tool "guardrails" ([10:09](https://youtu.be/Lc8zRh9muoY?t=609)).
  - Replay mode can "stub" nodes ([10:27](https://youtu.be/Lc8zRh9muoY?t=627)): the LLM node is stubbed from the trace, the changed tool runs live, and an assertion checks the call is "blocked" ([11:34](https://youtu.be/Lc8zRh9muoY?t=694)).
- Testing has two kinds: deterministic (replay, free, no model calls) and "behavioral" ([12:26](https://youtu.be/Lc8zRh9muoY?t=746)), e.g. tone and trajectory, via LLM-as-"judge" ([13:06](https://youtu.be/Lc8zRh9muoY?t=786)).
- Takeaways: stop chasing bitwise determinism; log session variables (model version, build ID, RAG chunks); capture the "full envelope" ([13:28](https://youtu.be/Lc8zRh9muoY?t=808)); use replays as tests; keep generation variation.

## Architecture
```mermaid
flowchart LR
  REQ[User request] --> P[Plan LLM boundary]
  P --> TOOL[Place order tool boundary]
  TOOL --> FIN[Finalize LLM boundary]
  P --> REC[Trace store inputs outputs versions]
  TOOL --> REC
  FIN --> REC
  REC --> TEST[Replay test stub LLM run changed tool live]
  TEST --> ASSERT[Assert order blocked]
```

## Evidence
- A live code demo of a toy agent. The non-determinism claims cite community threads plus known batch-invariance reasoning; no measurements of their own.

## Lessons
- Make recorded traces your regression tests. Guard tool inputs rather than trying to control the model.

## Quotes
- "determinism was never the North Star. Debugging was." ([5:30](https://youtu.be/Lc8zRh9muoY?t=330))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Reliable AI:** this is a clear statement of record/replay as the reliability primitive, which matches the Arize living-fixtures idea in batch 15. Weakness: Chronicle is a proof of concept, and the deep-replay step is "the part we're working on".
- **Library angle:** a trace with versioned provenance works like an archival record that makes an event re-examinable.

## Key concepts (prospective pages)
[[Replayability]] · [[Batch invariance]] · [[Record at the boundary]] · [[Trace-based stubbing]] · [[Deterministic vs behavioral testing]] · [[Silent agent failures]]

## Open questions
- How are side-effecting tools replayed safely? How is trace PII handled?

## References
- Talk: https://www.youtube.com/watch?v=Lc8zRh9muoY
