---
title: "Prototyping as Leadership: How a CTO Ships with AI Agents"
speaker: ["Hursh Agrawal"]
company: The Browser Company
date: 2026-08-20
url: https://www.youtube.com/watch?v=bdHaOXZOhcM
batch: "Agent Maturity & Leadership"
format: talk (~18 min, slides, no Q&A in captions)
tags: [leadership, overnight-runs, context-gathering, eval-hill-climbing, model-training-agents, code-hygiene]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Maturity & Leadership]]

# Prototyping as Leadership: How a CTO Ships with AI Agents — Hursh Agrawal (The Browser Company)

Self-identified ("Hersh Agarwal" in captions) as "the CTO and co-founder of" The Browser Company, makers of Arc and Dia ([0:17](https://youtu.be/bdHaOXZOhcM?t=17)). He openly promotes Dia (own product). Caption issues: "Julie Zo" (likely Julie Zhuo), "Simon Lass" (likely Simon Last, Notion co-founder), "codto", "GBT", "5mm prompt", "Opus 4.8" — as captioned, unverified. **Coverage:** all 536 available caption segments read (0:01–18:00); caption-free 0:01–0:13 (music), cause unknown, audio not checked. Slides not seen.

## TL;DR
- His week: "15 plus recurring" meetings ([0:40](https://youtu.be/bdHaOXZOhcM?t=40)), seven reports, yet ships "two to 10 PRs a week" ([0:52](https://youtu.be/bdHaOXZOhcM?t=52)); can't work "996" ([1:03](https://youtu.be/bdHaOXZOhcM?t=63)), 40–50 h. The "manager schedule" ([0:24](https://youtu.be/bdHaOXZOhcM?t=24)) is now usable building time.
- Why leaders should build: frontier models change "every 3 months" ([2:06](https://youtu.be/bdHaOXZOhcM?t=126)) and you can only learn their contours hands-on; prototypes persuade engineers better than argument; leader context makes steering more impactful "per token" ([3:57](https://youtu.be/bdHaOXZOhcM?t=237)); delegation transfers; models good at execution but not "judgment" ([4:30](https://youtu.be/bdHaOXZOhcM?t=270)) — leaders push back.
- What to build (citing a poll of Bay Area leaders): internal tools, celebration artifacts, vision prototypes; "would not take any critical path work" ([5:38](https://youtu.be/bdHaOXZOhcM?t=338)).
- Schedule: "two to three hours a day" ([5:53](https://youtu.be/bdHaOXZOhcM?t=353)): morning review block, steering blocks, and the key "5:00 p.m." block ([6:16](https://youtu.be/bdHaOXZOhcM?t=376)) to launch an overnight run of "four six eight" hours ([6:47](https://youtu.be/bdHaOXZOhcM?t=407)).
- Example 1 features: a co-work agent (he recommends Dia) mines Slack/Jira/Notion to draft a rich prompt — "30 seconds to whisper flow" ([8:32](https://youtu.be/bdHaOXZOhcM?t=512)); prompt: "write the tests first" ([9:05](https://youtu.be/bdHaOXZOhcM?t=545)), test end-to-end "with computer use" ([9:14](https://youtu.be/bdHaOXZOhcM?t=554)), split into reviewable PRs, get CI green, run AI code review in a clean sub-agent, fix bot comments, encouragement, morning report. Overnight handles "weeks of work" ([10:38](https://youtu.be/bdHaOXZOhcM?t=638)).
- Example 2 eval hill-climbing: add a "feedback button" ([11:16](https://youtu.be/bdHaOXZOhcM?t=676)); collect 10–30 JSON dumps; overnight build eval set, scoring, harness, hill-climb; "just tell it to not overfit" ([12:35](https://youtu.be/bdHaOXZOhcM?t=755)); "save this flow as a generic skill" ([12:50](https://youtu.be/bdHaOXZOhcM?t=770)). Used for their internal code reviewer.
- Example 3 training: a "modern BERT PII classifier" ([13:34](https://youtu.be/bdHaOXZOhcM?t=814)) replacing Opus/Haiku calls; agent cleans/augments data, "train two" ([14:10](https://youtu.be/bdHaOXZOhcM?t=850)), sandboxed AWS — "do not give it prod" ([14:16](https://youtu.be/bdHaOXZOhcM?t=856)); several pushed to production.
- Push "task scope" ([14:59](https://youtu.be/bdHaOXZOhcM?t=899)). Caveat: depends on org scaffolding — AI reviewers, agents.md hygiene, trusted CI, feature flags, a "prototype branch" to employees only ([15:59](https://youtu.be/bdHaOXZOhcM?t=959)). He's "caused sevs" ([16:19](https://youtu.be/bdHaOXZOhcM?t=979)). Hygiene: test before PR, avoid "three 5,000 line PRs" ([16:54](https://youtu.be/bdHaOXZOhcM?t=1014)), never add reviewers to code "you haven't read" ([17:09](https://youtu.be/bdHaOXZOhcM?t=1029)).

## Architecture
```mermaid
flowchart LR
  CW[Co-work agent mines Slack Notion Jira] --> PR[Rich overnight prompt]
  PR --> CC[Coding agent overnight 4 to 8 h]
  CC --> TS[Tests first and computer use e2e]
  CC --> RV[AI code review sub agent]
  CC --> CI[Small PRs CI green]
  CI --> RPT[Morning report]
  RPT --> ME[CTO tests and reads before reviewers]
  FB[Feedback JSONs] --> EV[Eval set and hill climb harness]
  EV --> SKL[Reusable skill]
```

## Evidence
- Personal anecdotes; no quantified quality results disclosed.

## Lessons
- The overnight loop works only on top of trusted CI, flags and review infrastructure.

## Quotes
- "would not take any critical path work." ([5:38](https://youtu.be/bdHaOXZOhcM?t=338))

## Q&A
None in captions.

## Our analysis: layered context for Mahdi
- Software factories: leader-as-prototyper is a governance model; "prototype branch" is a containment layer.
- Reliable AI: sandboxed cloud credentials and no prod access are concrete safety practices.

## Key concepts
[[Overnight agent runs]] · [[Context gathering agents]] · [[Eval hill climbing]] · [[Leader prototyping]] · [[Task scope]] · [[Code hygiene]]

## Open questions
- How often do overnight stacks get discarded vs merged?

## References
- Talk: https://www.youtube.com/watch?v=bdHaOXZOhcM
