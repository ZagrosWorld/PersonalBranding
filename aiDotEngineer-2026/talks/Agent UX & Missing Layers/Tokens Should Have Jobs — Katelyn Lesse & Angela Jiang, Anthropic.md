---
title: "Tokens Should Have Jobs"
speaker: ["Katelyn Lesse", "Angela Jiang"]
company: Anthropic
date: 2026-09-14
url: https://www.youtube.com/watch?v=PXj0p_mW9nI
batch: "Agent UX & Missing Layers"
format: two-speaker talk with experiment results (~13 min, no Q&A)
tags: [token-budgets, multi-agent-strategies, advisor, grader, dreaming, fixed-budget-evaluation, managed-agents, anthropic]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent UX & Missing Layers]]

# Tokens Should Have Jobs — Katelyn Lesse & Angela Jiang (Anthropic)

Self-introduced: "Caitlyn" leads platform engineering at Anthropic ([0:25](https://youtu.be/PXj0p_mW9nI?t=25)); "Angela" leads platform product ([0:28](https://youtu.be/PXj0p_mW9nI?t=28)); spellings per metadata. Caption issues: fungeable/fungeible = fungible; "Drain" ([5:34](https://youtu.be/PXj0p_mW9nI?t=334)) = Dream; "cloud managed agents" ([11:05](https://youtu.be/PXj0p_mW9nI?t=665)) = Claude Managed Agents; "Kayla" = Katelyn; "fable is back online" ([11:53](https://youtu.be/PXj0p_mW9nI?t=713)) is as captioned — possibly a model/agent name, unclear; "greater" = grader. Speaker turns within the captions are not always marked; attribution of individual segments is approximate. Experiment numbers are their internal results, unverified. **Coverage:** all 382 available caption segments (0:19–12:59) read; no caption-free stretches ≥10 s; charts on slides not seen.

## TL;DR
- Thesis: "tokens should have jobs" ([0:39](https://youtu.be/PXj0p_mW9nI?t=39)). The usual lever is more budget, assuming every token is "fungeable" ([1:09](https://youtu.be/PXj0p_mW9nI?t=69)).
- Strategies (executor + another job): advising ([2:17](https://youtu.be/PXj0p_mW9nI?t=137)) — executor calls an adviser (e.g. "sales agent", [2:36](https://youtu.be/PXj0p_mW9nI?t=156)); grading against a "rubric" ([2:56](https://youtu.be/PXj0p_mW9nI?t=176)) with iteration (e.g. customer-service "refund" criteria, [3:26](https://youtu.be/PXj0p_mW9nI?t=206)–[3:36](https://youtu.be/PXj0p_mW9nI?t=216)); "dreaming" ([3:50](https://youtu.be/PXj0p_mW9nI?t=230)) — dreamer inspects transcripts and writes memory for the next run (e.g. "recruiting agent", [4:10](https://youtu.be/PXj0p_mW9nI?t=250)).
- Experiment: bench of financial analysis tasks ([4:35](https://youtu.be/PXj0p_mW9nI?t=275)) replicating an expert analyst.
  - One-shot, self-chosen budget: execute "15%" accuracy ([5:11](https://youtu.be/PXj0p_mW9nI?t=311)) with "only 39,000" tokens ([5:24](https://youtu.be/PXj0p_mW9nI?t=324)); Dream did best but used "600,000 tokens" ([5:38](https://youtu.be/PXj0p_mW9nI?t=338)).
  - "hold the" budget constant ([5:45](https://youtu.be/PXj0p_mW9nI?t=345)) at ~600k: execute "went from 0.15 to 76" ([6:04](https://youtu.be/PXj0p_mW9nI?t=364)); advise/grade 60s → near 90s; at equal budget execute 76 vs advise "is at 89" ([6:37](https://youtu.be/PXj0p_mW9nI?t=397)) — an "alpha".
  - Expert lens: a "P&L" ([7:07](https://youtu.be/PXj0p_mW9nI?t=427)) must be "100% accurate" ([7:25](https://youtu.be/PXj0p_mW9nI?t=445)) to be useful, so score pass only on perfect runs: execute "42%" ([8:12](https://youtu.be/PXj0p_mW9nI?t=492)), complex strategies "up to 75%" ([8:14](https://youtu.be/PXj0p_mW9nI?t=494)).
  - True cost to a perfect answer: execute ≈ "three times" × 600k ([9:11](https://youtu.be/PXj0p_mW9nI?t=551)) = "1.8 million" tokens ([9:15](https://youtu.be/PXj0p_mW9nI?t=555)); advise and grade most "token efficient" ([9:44](https://youtu.be/PXj0p_mW9nI?t=584)); grade/dream for maximum reliability.
- Takeaway: "tokens are not fungeible" ([10:31](https://youtu.be/PXj0p_mW9nI?t=631)).
- Building it: Claude Managed Agents harness ([11:05](https://youtu.be/PXj0p_mW9nI?t=665)) plus a "meta harness" layer ([11:14](https://youtu.be/PXj0p_mW9nI?t=674)) for multi-agent orchestration; dreaming and outcomes provided out of the box. Compose advisor → grader loop → dreaming; invent new jobs. Goal: models/platform "dynamically constructing" strategies ([12:42](https://youtu.be/PXj0p_mW9nI?t=762)).

## Architecture
```mermaid
flowchart LR
  T[Task, fixed token budget] --> EX[Executor]
  EX <--> AD[Adviser]
  EX --> GR[Grader with rubric]
  GR -->|fail| EX
  GR -->|pass| DR[Dreamer writes memory]
  DR --> MEM[Memory]
  MEM --> EX
```

## Evidence
- Internal financial-analysis bench; numbers as spoken (some read as fractions, some as percents). Bench size and task details not given in captions.

## Lessons
- Compare agent strategies at fixed budget and on cost-to-acceptable-answer, not raw accuracy.

## Quotes
- "tokens are not fungeible" ([10:31](https://youtu.be/PXj0p_mW9nI?t=631)) (as captioned)

## Q&A
None.

## Our analysis: layered context for Mahdi
- Reliable AI: cost to a perfect answer is an excellent metric for high-stakes domains.
- Software factories: advisor/grader/dreamer are reusable factory roles.

## Key concepts
[[Token budgets]] · [[Advisor strategy]] · [[Grader agents]] · [[Dreaming]] · [[Agent memory]] · [[Fixed budget evaluation]] · [[Claude Managed Agents]] · [[Meta harness]]

## Open questions
- Bench size and variance across runs?

## References
- Talk: https://www.youtube.com/watch?v=PXj0p_mW9nI
