---
title: "What Does Done Even Mean? Agents and Paperclip's Liveness Model"
speaker: ["Dotta"]
company: Paperclip
date: 2026-07-11
url: https://www.youtube.com/watch?v=7P0elyLIxXo
batch: "Agent UX & Missing Layers"
format: short talk (~7 min, no Q&A)
tags: [definition-of-done, verification, liveness, control-plane, watchdogs, agent-orchestration, paperclip]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent UX & Missing Layers]]

# What Does Done Even Mean? Agents and Paperclip's Liveness Model — Dotta (Paperclip)

Self-identified as "Dota", creator of Paperclip ([0:21](https://youtu.be/7P0elyLIxXo?t=21)); name spelling per metadata. Caption issues: "item potent" = idempotent ([3:41](https://youtu.be/7P0elyLIxXo?t=221)); "OpenGL" ([5:05](https://youtu.be/7P0elyLIxXo?t=305)) in a list of harnesses is likely a mis-caption (perhaps OpenCode) — unverified; "liveliness" = liveness. "Programming is solved" ([0:30](https://youtu.be/7P0elyLIxXo?t=30)) is the speaker's assertion. **Coverage:** all 205 available caption segments (0:00–7:09) read; no caption-free stretches ≥10 s; slides not seen.

## TL;DR
- Most agent systems flatten done "to a single green check mark" ([0:19](https://youtu.be/7P0elyLIxXo?t=19)). Agents can now create more work than humans can verify. Done is "a bundle of claims" ([0:56](https://youtu.be/7P0elyLIxXo?t=56)): artifact, evidence, rubric, next owner, next step.
- Levels of done: producer claim → reviewer finds no obvious issues → evidence meets a standard → authorized approver → someone stands behind it → outcome survives "real-world conditions" ([1:42](https://youtu.be/7P0elyLIxXo?t=102)). Humans "verifying all the tasks" ([1:56](https://youtu.be/7P0elyLIxXo?t=116)) at volume becomes verification "theater" ([2:03](https://youtu.be/7P0elyLIxXo?t=123)).
- Need a protocol and "control plane" ([2:15](https://youtu.be/7P0elyLIxXo?t=135)) tying execution to contracts. Tension: verification (human review stops the task) vs liveness — "Liveliness means that the" work continues with no blockers ([2:47](https://youtu.be/7P0elyLIxXo?t=167)). All liveness, no approval = "classic AI slop" ([2:59](https://youtu.be/7P0elyLIxXo?t=179)); all review = unbounded queue. A naive for-loop breaks with dependency trees, blockers, multiple agents, idempotent checkout locks ([3:41](https://youtu.be/7P0elyLIxXo?t=221)).
- "three invariants" ([3:55](https://youtu.be/7P0elyLIxXo?t=235)): productive work continues; only real blockers stop work; "infinite loops are bounded" ([4:09](https://youtu.be/7P0elyLIxXo?t=249)).
- Paperclip mechanisms: explicit state transitions; "first-class blockers" enforced by the control plane ([4:23](https://youtu.be/7P0elyLIxXo?t=263)–[4:25](https://youtu.be/7P0elyLIxXo?t=265)); interactive human approvals with an "audit trail" ([4:32](https://youtu.be/7P0elyLIxXo?t=272)); explicit reviewers/approvers; "watchdogs" ([4:41](https://youtu.be/7P0elyLIxXo?t=281)) — a "maximizer mode" ([4:43](https://youtu.be/7P0elyLIxXo?t=283)) agent that drives others until a goal is met; watchdog is "harness" agnostic ([5:00](https://youtu.be/7P0elyLIxXo?t=300)).
- Advice: stop treating done as a "Boolean" ([5:18](https://youtu.be/7P0elyLIxXo?t=318)), treat it as an object (artifact, scope, rubric, evidence, verifier, authority, residual risk, next action). Checklist to get "100 times more" work done ([5:56](https://youtu.be/7P0elyLIxXo?t=356)): define done per task; separate the "verifier from the author" ([6:06](https://youtu.be/7P0elyLIxXo?t=366)), e.g. Claude codes, "Codex verify" ([6:12](https://youtu.be/7P0elyLIxXo?t=372)); require evidence and give tools (browser harness, "screenshots", [6:25](https://youtu.be/7P0elyLIxXo?t=385)); clear "chain of" custody ([6:39](https://youtu.be/7P0elyLIxXo?t=399)); don't just "vibe with" a one-line instruction ([6:50](https://youtu.be/7P0elyLIxXo?t=410)).

## Architecture
```mermaid
flowchart LR
  T[Task with done object] --> A[Author agent]
  A --> E[Evidence, screenshots, tests]
  E --> V[Verifier agent, different model]
  V --> AP[Authorized approver, audit trail]
  AP --> N[Next owner via chain of custody]
  W[Watchdog maximizer] --> A
  CP[Control plane, blockers, transitions] --> A
```

## Evidence
- Conceptual talk; no metrics. "100 times" is rhetorical.

## Lessons
- Decompose done into explicit claims; separate author and verifier; bound loops.

## Quotes
- "a bundle of claims" ([0:56](https://youtu.be/7P0elyLIxXo?t=56))
- "infinite loops are bounded" ([4:09](https://youtu.be/7P0elyLIxXo?t=249))

## Q&A
None.

## Our analysis: layered context for Mahdi
- Software factories: liveness-vs-verification is the central factory control problem; the done-object is directly adoptable as a ticket template.
- Librarian lens: chain of custody and authority-to-approve mirror provenance and accession sign-off.

## Key concepts
[[Definition of done]] · [[Liveness]] · [[Verification]] · [[Control plane]] · [[Watchdog agents]] · [[Author verifier separation]] · [[Chain of custody]]

## Open questions
- How are watchdog loops bounded in practice (budgets, timeouts)?

## References
- Talk: https://www.youtube.com/watch?v=7P0elyLIxXo
