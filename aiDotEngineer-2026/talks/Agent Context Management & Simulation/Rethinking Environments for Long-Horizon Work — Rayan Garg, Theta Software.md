---
title: "Rethinking Environments for Long-Horizon Work"
speaker: ["Rayan Garg", "unnamed co-founder and CTO"]
company: Theta Software
date: 2026-08-01
url: https://www.youtube.com/watch?v=2aS7aKoXn64
batch: "Agent Context Management & Simulation"
format: "two-speaker talk (~21 min, slides, no Q&A)"
tags: [rl-environments, long-horizon, verifiers, rubric-judges, benchmarks, vendor-talk]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Context Management & Simulation]]

# Rethinking Environments for Long-Horizon Work — Theta Software

Metadata names only Rayan Garg.
- **Speakers:** one speaker introduces himself as co-founder and "CTO" ([0:22](https://youtu.be/2aS7aKoXn64?t=22)) without a name in the captions. The other says "I'm Ryan", co-founder and CEO ([0:25](https://youtu.be/2aS7aKoXn64?t=25)), formerly at "Deep Silken" ([0:30](https://youtu.be/2aS7aKoXn64?t=30)) researching "turnary" (ternary) models ([0:32](https://youtu.be/2aS7aKoXn64?t=32)). The second speaker refers to a colleague as "Gver" ([19:55](https://youtu.be/2aS7aKoXn64?t=1195)). Which speaker is Rayan Garg (Ryan?) and what the CTO is called are both unresolved.
- **Caption renderings:** Data or Thata Software for Theta, "oral environments" for RL environments ([0:38](https://youtu.be/2aS7aKoXn64?t=38)), "meter" for METR, "software file domains" (probably soft-verifiable), "GDP valer" for GDPval.
- **Coverage:** all 690 available caption segments read (0:12–20:56). No caption-free stretches of 10 s or more. No Q&A.

## TL;DR
- Long horizon is a "scalar metric" ([1:33](https://youtu.be/2aS7aKoXn64?t=93)), not binary, and the bar keeps moving. Ways to measure it:
  - Human time: the METR ("meter" [1:09](https://youtu.be/2aS7aKoXn64?t=69)) "50% threshold" ([2:11](https://youtu.be/2aS7aKoXn64?t=131)), e.g. a "16- hour" level ([2:14](https://youtu.be/2aS7aKoXn64?t=134)).
  - Model units: "tokens" ([2:39](https://youtu.be/2aS7aKoXn64?t=159)), steps, tool calls. These are noisy across models and harnesses, e.g. "500,000" tokens for a GPT model ([3:11](https://youtu.be/2aS7aKoXn64?t=191)), or a GPT "5.5" ([3:46](https://youtu.be/2aS7aKoXn64?t=226)) reaching a "million trajectory" ([3:52](https://youtu.be/2aS7aKoXn64?t=232)).
  - Use both. Human-long ≠ model-hard: an "Excel" restyle ([4:51](https://youtu.be/2aS7aKoXn64?t=291)) is solved by a "Python script" ([5:06](https://youtu.be/2aS7aKoXn64?t=306)). Estimates get noisy at the "top 10%" of experts ([5:58](https://youtu.be/2aS7aKoXn64?t=358)).
- Capability dimensions:
  - "tool coordination" ([6:59](https://youtu.be/2aS7aKoXn64?t=419)), e.g. "graphana" (Grafana) ([7:34](https://youtu.be/2aS7aKoXn64?t=454)), GitHub, CloudWatch, DBs.
  - "state changes" ([7:50](https://youtu.be/2aS7aKoXn64?t=470)): tasks made "artificially" long ([8:07](https://youtu.be/2aS7aKoXn64?t=487)) by chaining don't count. "paralyzable" ([8:35](https://youtu.be/2aS7aKoXn64?t=515)) vs "sequential" complexity ([8:53](https://youtu.be/2aS7aKoXn64?t=533)), where a bad early query can "cascade" ([8:58](https://youtu.be/2aS7aKoXn64?t=538)).
  - "ambiguity" ([9:13](https://youtu.be/2aS7aKoXn64?t=553)) in starting artifacts forces exploration, but makes standardized evaluation "harder" ([10:03](https://youtu.be/2aS7aKoXn64?t=603)).
- Verifiers ([10:14](https://youtu.be/2aS7aKoXn64?t=614)) for soft-verifiable ("software file" [10:47](https://youtu.be/2aS7aKoXn64?t=647)) domains need a "judge model" ([11:01](https://youtu.be/2aS7aKoXn64?t=661)) over both final state and trajectory.
  - Catch "reward hacking" ([12:12](https://youtu.be/2aS7aKoXn64?t=732)), e.g. agents that "escape a sandbox" to see hidden tests ([12:17](https://youtu.be/2aS7aKoXn64?t=737)).
  - Too-rigid guidance can "collapse the state space" ([12:55](https://youtu.be/2aS7aKoXn64?t=775)); "reference answer" matching ([13:05](https://youtu.be/2aS7aKoXn64?t=785)) fails for open tasks.
- Principles:
  - "judges are agents too" ([13:44](https://youtu.be/2aS7aKoXn64?t=824)), reusing the agent harness with read-only access ([15:06](https://youtu.be/2aS7aKoXn64?t=906)).
  - Make trajectories "queryable" ([16:14](https://youtu.be/2aS7aKoXn64?t=974)) via DBs, sub-agents and phase parsing.
  - "learnability" ([16:34](https://youtu.be/2aS7aKoXn64?t=994)): reward "density" ([16:38](https://youtu.be/2aS7aKoXn64?t=998)) without overloading rubrics.
  - Deterministic checks in "tandem" ([17:25](https://youtu.be/2aS7aKoXn64?t=1045)); dynamic rubrics with "partial credit" ([17:37](https://youtu.be/2aS7aKoXn64?t=1057)).
  - Rubric QA: gold, "no op", variance ([18:04](https://youtu.be/2aS7aKoXn64?t=1084)), coverage, "expert agreement" ([18:19](https://youtu.be/2aS7aKoXn64?t=1099)).
- Claim: much current data is "flawed" ([18:38](https://youtu.be/2aS7aKoXn64?t=1118)). "GDP valer" (GDPval) ([18:43](https://youtu.be/2aS7aKoXn64?t=1123)), toolbench and "Apex" agents ([18:45](https://youtu.be/2aS7aKoXn64?t=1125)) fall below METR long-horizon hours, are saturated (Apex IB pass@1 means "57%" fully solved, [19:20](https://youtu.be/2aS7aKoXn64?t=1160)), are narrow, and have coarse rewards.
- Their finance data: "15 hours" average human time ([20:34](https://youtu.be/2aS7aKoXn64?t=1234)) over a "50 task" sample ([20:36](https://youtu.be/2aS7aKoXn64?t=1236)). Models still struggle: "mean five" (exact metric unclear) ([20:47](https://youtu.be/2aS7aKoXn64?t=1247)).

## Architecture
```mermaid
flowchart LR
  T[Long horizon task ambiguous artifacts] --> ENV[Environment many tools stateful]
  ENV --> AG[Agent under training]
  AG --> TRJ[Trajectory store queryable phases]
  AG --> ST[Final environment state]
  TRJ --> J[Judge agent read only harness]
  ST --> J
  DV[Deterministic checks] --> J
  J --> R[Rubric reward partial credit]
  QA[Rubric QA gold noop variance agreement] --> R
```

## Evidence
- The criticism of benchmarks relies on slides not visible here. Their own data stats are self-reported (vendor).

## Lessons
- Measure horizon on both human and model axes. Build judges as read-only agents. QA the rubrics.

## Quotes
- "judges are agents too" ([13:44](https://youtu.be/2aS7aKoXn64?t=824))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Reliable AI:** state-dependence ("sequential complexity") is a sharper definition of hard tasks than duration. Speaker identity is unresolved, so attribute statements carefully.

## Key concepts (prospective pages)
[[Long-horizon tasks]] · [[RL environments]] · [[Judge agents]] · [[Queryable trajectories]] · [[Rubric QA]] · [[Sequential complexity]]

## Open questions
- What does "mean five" refer to? What do the full rubric QA tests look like?

## References
- Talk: https://www.youtube.com/watch?v=2aS7aKoXn64
