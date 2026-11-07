---
title: "Building an Autonomous Engineering Org"
speaker: ["Angie Jones"]
company: "Agentic AI Foundation (per metadata); talk describes her work at Block"
date: 2026-06-28
url: https://www.youtube.com/watch?v=whue9_YquGA
batch: "Agentic Engineering Practice"
format: "recorded talk (~17.5 min, slides, no Q&A)"
tags: [ai-enablement, maturity-model, ai-champions, goose, orchestration, layoffs, block]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agentic Engineering Practice]]

# Building an Autonomous Engineering Org — Angie Jones

The speaker's name comes from metadata; she doesn't say it in the captions. Metadata gives her affiliation as the Agentic AI Foundation, but the whole talk describes her work at Block (Square, Cash App, Afterpay, Tidal). "Build-A-Bot" in the captions is probably Builder Bot.
- **Coverage:** all 436 available caption segments read (0:00–17:32). No caption-free stretches of 10 s or more. No Q&A.

## TL;DR
- **Goal:** transform Block's "3,500"-person engineering org ([0:02](https://youtu.be/whue9_YquGA?t=2)).
  - Block built "Goose" ([0:20](https://youtu.be/whue9_YquGA?t=20)) before tool calling existed. It became the MCP client "reference implementation" ([0:32](https://youtu.be/whue9_YquGA?t=32)).
  - "about 90%" of engineers used AI tools ([0:44](https://youtu.be/whue9_YquGA?t=44)), but the "CEO" ([0:57](https://youtu.be/whue9_YquGA?t=57)) saw no faster shipping. He was right about outcomes.
- **Phases:** experimentation, adoption, impact. She led enablement for "12,000" employees ([1:58](https://youtu.be/whue9_YquGA?t=118)).
- **Definition:** an agentic engineering org is one where agents are engineers' primary means of producing outcomes.
- **"maturity model"** ([3:10](https://youtu.be/whue9_YquGA?t=190)), reorganized after Steve Yegge's "Gastown" article ([3:25](https://youtu.be/whue9_YquGA?t=205)):
  - Stage 0: no AI.
  - Stage 1: autocomplete.
  - Stage 2: chat, no PRs.
  - Stage 3: delegate and review.
  - Stage 4: parallel agents.
  - "stage five" ([3:57](https://youtu.be/whue9_YquGA?t=237)): complete tasks shipped without guidance.
  - Most engineers were at stages 1–2. Obstacles: no playbook, fast churn, fatigue, top-down "AI or die" ([4:49](https://youtu.be/whue9_YquGA?t=289)).
- **"1990 rule"** ([4:52](https://youtu.be/whue9_YquGA?t=292)): 1% create, 9% interact, 90% consume. So focus on the 1%.
  - An AI champions program of "about 50 engineers" ([5:52](https://youtu.be/whue9_YquGA?t=352)), handpicked rather than volunteers, dedicating "at least 30% of their time" ([6:10](https://youtu.be/whue9_YquGA?t=370)).
- **Stage 3, around "June 2025"** ([6:46](https://youtu.be/whue9_YquGA?t=406)): AI-ready repos.
  - Champions from Square, "Cash App" ([7:48](https://youtu.be/whue9_YquGA?t=468)), Afterpay and Tidal, across all stacks.
  - Monorepos: JVM devs' "inheritance patterns" ([8:21](https://youtu.be/whue9_YquGA?t=501)) gave root plus service-level contexts. Mobile differed from web; no "one-size-fits-all" ([8:42](https://youtu.be/whue9_YquGA?t=522)).
  - Standard kit: agents.md/claude.md, rules files, slash commands and skills, an AI code reviewer with instructions, AI "attribution" on PRs ([9:35](https://youtu.be/whue9_YquGA?t=575)).
- **Hands-off delegation:** champions were still "babysitting" ([10:05](https://youtu.be/whue9_YquGA?t=605)).
  - Delegation from Slack, Jira/Linear and GitHub issues.
  - A Slack story: "@goose" ([10:53](https://youtu.be/whue9_YquGA?t=653)) diagnosed a bug, offered three options, and opened a PR within minutes.
  - Agents in sprints: teams ran out of work "twice" ([11:59](https://youtu.be/whue9_YquGA?t=719)).
- **Results after 3 months:** AI-authored code up "69%" ([12:39](https://youtu.be/whue9_YquGA?t=759)), reported time savings up "37%" ([12:43](https://youtu.be/whue9_YquGA?t=763)), automated PRs up "21 times" ([12:45](https://youtu.be/whue9_YquGA?t=765)).
- **Stage 4:**
  - Review bottleneck: "Codex" on all repos ([13:51](https://youtu.be/whue9_YquGA?t=831)) plus an "auto-fix" loop ([14:00](https://youtu.be/whue9_YquGA?t=840)).
  - Laptops ran out of "memory" ([14:32](https://youtu.be/whue9_YquGA?t=872)); moved to "cloud workspaces" ([14:35](https://youtu.be/whue9_YquGA?t=875)).
  - An orchestrator, "Builder Bot" ([15:04](https://youtu.be/whue9_YquGA?t=904)).
- **Stage 5:** a company "world model" ([15:24](https://youtu.be/whue9_YquGA?t=924)) of "25,000" repos ([15:29](https://youtu.be/whue9_YquGA?t=929)), machine-readable services and dependencies, enabling cross-codebase plans. Anyone could @"Build-A-Bot" in Slack ([16:29](https://youtu.be/whue9_YquGA?t=989)).
- **Ending:** "Until it became a nightmare" ([16:43](https://youtu.be/whue9_YquGA?t=1003)). She refers to "layoffs" ([16:47](https://youtu.be/whue9_YquGA?t=1007)): "Was this my fault?" ([16:54](https://youtu.be/whue9_YquGA?t=1014)). She closes with "What are we doing?" ([17:25](https://youtu.be/whue9_YquGA?t=1045)).

## Architecture
```mermaid
flowchart LR
  CH[AI champions 1 percent] --> RR[AI ready repos context rules skills]
  RR --> DL[Delegation from Slack Jira GitHub]
  DL --> PAR[Parallel agents cloud workspaces]
  PAR --> RV[Codex review plus autofix loop]
  PAR --> BB[Builder Bot orchestrator]
  WM[World model 25000 repos] --> BB
  BB --> PR[Shippable PRs]
```

## Evidence
- Internal metrics (69%, 37% reported, 21x) with no baselines shown. The time savings are self-reported. The layoff link is the speaker's reflection; she doesn't state causation.

## Lessons
- Seed adoption through committed champions and repo readiness. Delegation should feel native to existing tools. Fix review capacity before scaling parallelism.

## Quotes
- "What are we doing?" ([17:25](https://youtu.be/whue9_YquGA?t=1045))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Software factories:** this is the most complete enterprise factory narrative in the batch, from maturity model to world model. The ending is her reflection, including "Was this my fault?"; she does not say the AI program caused the layoffs.

## Key concepts (prospective pages)
[[Agentic maturity model]] · [[AI champions]] · [[AI-ready repos]] · [[Company world model]] · [[Review bottleneck]]

## Open questions
- How were the 69% and 21x figures measured?

## References
- Talk: https://www.youtube.com/watch?v=whue9_YquGA
