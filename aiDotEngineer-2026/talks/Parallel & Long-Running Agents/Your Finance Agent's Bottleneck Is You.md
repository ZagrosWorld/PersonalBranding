---
title: "Your Finance Agent's Bottleneck Is You"
speaker: [Ramana Siddanth Emani]
company: Auditoria AI
date: 2026-07-29
url: https://www.youtube.com/watch?v=z0sh8HyTrDo
batch: "Parallel & Long-Running Agents"
format: talk (~14 min)
tags: [harness-engineering, sub-agents, git-worktrees, skills, mcp, goals-and-loops, finance, sox, human-in-the-loop]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Parallel & Long-Running Agents]]

# Your Finance Agent's Bottleneck Is You — Ramana Siddanth Emani (Auditoria AI)

Coverage (audit 2026-11-07): all 349 caption segments, 0:01–13:43, read end to end from the saved JSON.

## TL;DR
- Demos are easy; production bugs on unseen customer data are the real cost. Waiting for better models, GPUs or frameworks doesn't fix them. **Dev-loop velocity** does.
- Four primitives: **sub-agents in parallel git worktrees**, **skills** ("your organization secret recipes"), **MCP tools**, and a **minimal UX** (one pane of glass).
- In a 9-step bug-to-QA pipeline the human is needed only at steps 1 and 9.
- Then remove yourself further: production failures become input, the agent analyzes its own bottlenecks daily, plus **goals + loops** and background **"dreaming"** over customer sessions.
- In finance (SOX), the human stays "as a verifier, but not the throughput ceiling".

## The problem
"once these demos are promoted to pilots and you start onboarding new customers, the agent has never seen these future data" ([1:03](https://youtu.be/z0sh8HyTrDo?t=63)). With many agents, "What is the bottleneck? It becomes a human attention" ([8:21](https://youtu.be/z0sh8HyTrDo?t=501)). Finance adds accountability: "If something goes wrong in production, you can't say Cloud is doing this" (transcript spelling of Claude).

## Solution architecture: the 9-step bug harness
```mermaid
flowchart LR
  H1([1. Human: QA bug ticket]) --> A[Agent parses requirements, RCA]
  A --> L[Pull traces + logs via MCP]
  L --> W[Own git worktree + sub-agents]
  W --> T[TDD fix + local e2e tests]
  T --> PR[PR -> team review -> merge]
  PR --> D[Docker build -> dev -> stage deploy + tests]
  D --> H9([9. Human: validate on stage])
  H9 -. failures as input .-> S[Agent lists its own bottlenecks daily]
  S -. upgrades .-> A
```
Steps paraphrased from [5:15–6:16](https://youtu.be/z0sh8HyTrDo?t=315). Each Jira ticket gets its own worktree and agent, which can spawn sub-agents; "You don't want to queue up your tasks because the agent is will do that a lot better than you" ([4:42](https://youtu.be/z0sh8HyTrDo?t=282)).

## Additional source detail (audit)
- **Speaker** ([0:01](https://youtu.be/z0sh8HyTrDo?t=1)): a data scientist at Auditoria AI, which builds production finance agents. He frames the talk as sitting between the harness-engineering and AI-for-finance tracks.
- **Fixes he rejects** ([1:40](https://youtu.be/z0sh8HyTrDo?t=100)–[2:30](https://youtu.be/z0sh8HyTrDo?t=150)): a better model ("Fable 5, perhaps?"), faster GPUs, a new framework, or better "RALF loops" (captioned; probably Ralph loops). Models, chips and frameworks all arrive on their own schedule anyway.
- **SOX baseline** ([8:14](https://youtu.be/z0sh8HyTrDo?t=494)–[8:20](https://youtu.be/z0sh8HyTrDo?t=500)): without AI, a human auditor reviews the code and a controller signs off. With agents reviewing agents, the open question is where accountability sits.
- **Goal + loop example** ([10:40](https://youtu.be/z0sh8HyTrDo?t=640)–[11:20](https://youtu.be/z0sh8HyTrDo?t=680)): set a goal like "the source data is not matching with what the agent has generated" for a report discrepancy, start a loop, and close the laptop, steering from a phone if needed. Models named as enabling self-improvement: "Fable 5 and Mythos 5 and GPT 5.6" ([9:16](https://youtu.be/z0sh8HyTrDo?t=556)).

## Numbers
| Claim | Value | Source |
|---|---|---|
| Parallel worktrees on one laptop | "with 48 GB of RAM on your MacBook, you can have 50 active work trees" | [4:10](https://youtu.be/z0sh8HyTrDo?t=250) |
| New model cadence | "If you wait 3 and 1/2 months, we are awarded with a new model" | [2:06](https://youtu.be/z0sh8HyTrDo?t=126) |
| Human touchpoints | steps 1 and 9 of 9 | [6:16](https://youtu.be/z0sh8HyTrDo?t=376) |
| Self-improvement ramp | loop runs "one or two days", solves "five to six bug tickets"; "At the end of one month" a near self-automated loop | [9:54](https://youtu.be/z0sh8HyTrDo?t=594) |
The "10x" in the talk is an aspiration, not a measured result. No production metrics from Auditoria are given.

## What failed / tried first
- Swapping models, GPUs or frameworks as the fix for production bugs: rejected as not the lever ([2:06](https://youtu.be/z0sh8HyTrDo?t=126)).
- Multi-monitor orchestration ("keep rotating your neck"): replaced by one macOS widget showing Kubernetes pods, logs, Jira, GitHub PRs and a Claude Code session ([6:46](https://youtu.be/z0sh8HyTrDo?t=406)). The "neck rotations" graph has no numbers in the transcript.

## Lessons
- Invest daily in automating your own dev loop; that compounds as models improve.
- Isolate parallel work in worktrees so sub-agents don't fight over the same files.
- Ship skills as encoded org workflows.
- Combine goals with loops for unattended work; you can steer from your phone.
- Regulated domains: keep a named human verifier for accountability, but don't make them the throughput limit.

## Quotes
- "The answer is your dev loop velocity." ([2:37](https://youtu.be/z0sh8HyTrDo?t=157))
- "get work trees are your best friend" ([3:07](https://youtu.be/z0sh8HyTrDo?t=187))
- "Always have the human as a verifier, but not the throughput ceiling because human attention is very limited." ([13:04](https://youtu.be/z0sh8HyTrDo?t=784))

## Tools, models, companies
Git worktrees, MCP, Jira, GitHub PRs, Docker, Kubernetes, Claude Code, macOS widget. Model names as heard in the auto-transcript: "Fable 5", "Mythos 5", "GPT 5.6" (spellings unverified). Auditoria AI. SOX compliance.

## Q&A
None in the recording.

## Layered context for Mahdi
- **Reliable AI:** the human-as-verifier rule plus SOX-style controller sign-off is a template for accountability in regulated agents.
- **Software factory:** this is a factory blueprint: ticket -> worktree -> TDD -> PR -> staged deploy -> human gate, with a meta-loop that improves the factory itself. Compare [[Software Factories]] and [[Trust in Software Factories]].
- **Personal brand:** verifier, not throughput ceiling is a quotable thesis for reliable software factories.
- **Founder:** health data is regulated like finance; plan for an accountable human sign-off on clinical-sounding outputs from day one.

## Key concepts
[[Dev loop velocity]] · [[Git worktrees]] · [[Agent skills]] · [[Goals and loops]] · [[Agent dreaming]] · [[Human as verifier]]

## Open questions
- How is "dreaming" over customer sessions kept privacy-safe? (not covered)
- How are sub-agent outputs audited under SOX in practice? (not covered)

## References
- Talk: https://www.youtube.com/watch?v=z0sh8HyTrDo
