---
title: "Mousepower: agents that can't be measured, can't be managed."
speaker: ["Maximillian Piras"]
company: Yutori
date: 2026-09-10
url: https://www.youtube.com/watch?v=8KkibGU_DDY
batch: "Agent Runtimes & Architecture"
format: talk (~20 min, slides, no Q&A in captions)
tags: [measurement, roi, token-costs, verification, computer-use, task-selection, information-theory]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Runtimes & Architecture]]

# Mousepower: agents that can't be measured, can't be managed — Maximillian Piras (Yutori)

Captions: "Maximilian Piros"; spelling per metadata. Company name is mis-captioned as Cyrillic "території" ([2:39](https://youtu.be/8KkibGU_DDY?t=159)) — Yutori per metadata. Role: "founding designer" ([2:39](https://youtu.be/8KkibGU_DDY?t=159)) at a "computer use" model company ([2:40](https://youtu.be/8KkibGU_DDY?t=160)). Cited sources (Ramp blog's "doom loop", Coinbase CEO chart, Noah Hein post) are as he describes, unverified. **Coverage:** all 616 available caption segments (0:01–20:34) read; caption-free 0:01–0:12 (intro), cause unknown, audio not checked. Slides not seen. No Q&A captioned.

## TL;DR
- He background[s] them ([0:44](https://youtu.be/8KkibGU_DDY?t=44)) — parallel agents exploring slide designs — fun "until you get the bill" ([2:10](https://youtu.be/8KkibGU_DDY?t=130)); were you "token maxing" ([2:20](https://youtu.be/8KkibGU_DDY?t=140))? Customers feel they're "scratching the" surface ([3:45](https://youtu.be/8KkibGU_DDY?t=225)). Thesis: "agents have a measurement problem" ([4:10](https://youtu.be/8KkibGU_DDY?t=250)).
- Early adopters are biased (Upton Sinclair quote, [4:45](https://youtu.be/8KkibGU_DDY?t=285)); many still "copy and pasting into ChatGPT" ([5:18](https://youtu.be/8KkibGU_DDY?t=318)).
- History: "James Watt" ([6:01](https://youtu.be/8KkibGU_DDY?t=361)) sold steam engines to replace a "horse gin" ([6:09](https://youtu.be/8KkibGU_DDY?t=369)) by inventing "horsepower" ([7:32](https://youtu.be/8KkibGU_DDY?t=452)) — not accurate, but it communicated value against the familiar mental model; horses have "great vibes" ([8:33](https://youtu.be/8KkibGU_DDY?t=513)); need tangible "ROI" ([8:52](https://youtu.be/8KkibGU_DDY?t=532)).
- Tech's own ROI failures: annual token budgets blown "in a quarter" ([9:27](https://youtu.be/8KkibGU_DDY?t=567)), token "leaderboards" ([9:30](https://youtu.be/8KkibGU_DDY?t=570)); a "doom loop" of overspend/underuse, term from "Ramp" ([9:52](https://youtu.be/8KkibGU_DDY?t=592)–[9:56](https://youtu.be/8KkibGU_DDY?t=596)). Coinbase CEO chart: defaulting to cheaper models decoupled spend from tokens ([10:24](https://youtu.be/8KkibGU_DDY?t=624)). Still too token-focused — trace tokens to an "outcome" ([10:59](https://youtu.be/8KkibGU_DDY?t=659)) (bugs squashed, tickets closed).
- "dying by a thousand pull" requests ([11:52](https://youtu.be/8KkibGU_DDY?t=712)): code generation outpaces review; bottleneck shifts to verification. Code review feels solvable because of shared assumptions (Noah Hein, [12:49](https://youtu.be/8KkibGU_DDY?t=769)) — go from execution to "measurement at the speed of computer" ([13:54](https://youtu.be/8KkibGU_DDY?t=834)–[13:56](https://youtu.be/8KkibGU_DDY?t=836)).
- "mouse power" ([14:29](https://youtu.be/8KkibGU_DDY?t=869)) as a horsepower analogue — a joke-measurement of cursor movement is "a fool's errand" ([15:33](https://youtu.be/8KkibGU_DDY?t=933)); the idea: ship agents with a rubric for verifying value.
- Matrix from "Claude Shannon's" entropy ([16:16](https://youtu.be/8KkibGU_DDY?t=976)): x = uncertainty in task steps ("booking a flight" low vs "masterpiece" high, [17:05](https://youtu.be/8KkibGU_DDY?t=1025)–[17:28](https://youtu.be/8KkibGU_DDY?t=1048)); y = uncertainty in "acceptance criteria" ([17:43](https://youtu.be/8KkibGU_DDY?t=1063)). Low step uncertainty → "write a script" ([18:30](https://youtu.be/8KkibGU_DDY?t=1110)); very high → "out of distribution" with sparse RL rewards ([18:43](https://youtu.be/8KkibGU_DDY?t=1123)); high acceptance uncertainty → verification "indistinguishable" from execution ([19:14](https://youtu.be/8KkibGU_DDY?t=1154)). Sweet spot: "NP-style" tasks, easier to verify than execute ([19:58](https://youtu.be/8KkibGU_DDY?t=1198)) — then build the agent "that verifies the work of the agent" ([20:15](https://youtu.be/8KkibGU_DDY?t=1215)).

## Architecture
```mermaid
flowchart TB
  T[Candidate task] --> X{Step uncertainty}
  X -->|low| SC[Write a script]
  X -->|very high| OOD[Out of distribution avoid]
  X -->|medium| Y{Acceptance uncertainty}
  Y -->|high| WASTE[Verification equals redoing work]
  Y -->|low| NP[NP-style sweet spot agent plus verifier agent]
  NP --> ROI[Outcome-linked ROI metric]
```

## Evidence
- Conceptual; cited third-party anecdotes. Self-described "thought starter".

## Lessons
- Pick agent tasks where verification is cheap; measure outcomes, not tokens.

## Quotes
- "agents have a measurement problem." ([4:10](https://youtu.be/8KkibGU_DDY?t=250))

## Q&A
None in captions.

## Our analysis: layered context for Mahdi
- Reliable AI: the verify-cheaper-than-execute criterion is a crisp, quotable selection rule for reliable agent deployments.
- Software factories: verification throughput, not generation, is the factory bottleneck.

## Key concepts
[[Mousepower]] · [[Agent ROI]] · [[Token maxing]] · [[Verification bottleneck]] · [[Task uncertainty matrix]] · [[Computer-use agents]] · [[Verifier agents]]

## Open questions
- Can outcome-based metrics be standardized across domains?

## References
- Talk: https://www.youtube.com/watch?v=8KkibGU_DDY
