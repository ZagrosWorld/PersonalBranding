---
title: "Agents, codebases, and teams"
speaker: ["Aditya Khandelwal"]
company: Amazon AGI Lab
date: 2026-08-11
url: https://www.youtube.com/watch?v=aeTb5BdmTTc
batch: "Agent Maturity & Leadership"
format: talk (~14 min) plus ~2 min Q&A (one question)
tags: [team-adoption, harness-engineering, progressive-disclosure, shared-setup, leadership, self-healing-codebase]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Maturity & Leadership]]

# Agents, codebases, and teams — Aditya Khandelwal (Amazon AGI Lab)

Speaker does not state name/company in captions; per metadata. Which team/product he led is not stated. Caption issues: "hardness" = harness; "Cloud MD" ([3:51](https://youtu.be/aeTb5BdmTTc?t=231)) = CLAUDE.md; "self-tours"/"sev twos" ([1:34](https://youtu.be/aeTb5BdmTTc?t=94)) = SEV2 incidents; "slot factory" = slop factory; "gigantic reviews" possibly agentic reviews (unverified). **Coverage:** all 518 available caption segments read (0:01–16:54); caption-free 0:01–0:12, 16:18–16:31, 16:37–16:54 (music/outro), cause unknown, audio not checked.

## TL;DR
- Personal agent setups break in team production; he led "a team of like 10 people" ([0:53](https://youtu.be/aeTb5BdmTTc?t=53)).
- Enterprise arc: early leverage → mandates and "token max" ([1:24](https://youtu.be/aeTb5BdmTTc?t=84)) → slop and "sev twos" ([1:34](https://youtu.be/aeTb5BdmTTc?t=94)) → budgets. Developers sit on a "fear axis" ([2:17](https://youtu.be/aeTb5BdmTTc?t=137)) × confidence/utilization grid; goal is low fear, high use.
- "create a Cloud MD", add skills ([3:51](https://youtu.be/aeTb5BdmTTc?t=231)) is not enough. Symptoms: "babysitting your agents" ([4:23](https://youtu.be/aeTb5BdmTTc?t=263)); blaming the model when the harness changed; blowing through "500k context" ([4:57](https://youtu.be/aeTb5BdmTTc?t=297)) to auto-compact on simple tasks; long sessions needing intervention.
- Frame: "It's a job for leadership" ([5:47](https://youtu.be/aeTb5BdmTTc?t=347)). Otherwise "10 PRs a day" people look like gods and 1–2 PR people inherit the "review burden" ([6:23](https://youtu.be/aeTb5BdmTTc?t=383)); codebase changes need team buy-in.
- Principles: "harness engineering" per codebase ([7:03](https://youtu.be/aeTb5BdmTTc?t=423)); "Smart prompt injection" ([7:25](https://youtu.be/aeTb5BdmTTc?t=445)) — codebase as a map delivering right context at right time (docs in code comments); "close the loop" ([8:03](https://youtu.be/aeTb5BdmTTc?t=483)) — self-healing pipeline because slop is inevitable; iterate continuously; "treat it like a human problem" ([8:35](https://youtu.be/aeTb5BdmTTc?t=515)).
- Playbook: progressive disclosure; spread best ICs' practices into a "shared setup" ([9:45](https://youtu.be/aeTb5BdmTTc?t=585)); one high-value skill "called ship it" (see timestamp below) taking code-done to PR-ready (PR, descriptions, comments, CI), often running "over an hour" ([10:15](https://youtu.be/aeTb5BdmTTc?t=615)); wired issues/boards/CI; a nightly "code gardener" ([10:39](https://youtu.be/aeTb5BdmTTc?t=639)); win "over the skeptics" ([10:56](https://youtu.be/aeTb5BdmTTc?t=656)), letting them edit the shared setup; budget X% of IC time.
- Problems hit: "4 or 500" issues within a couple of weeks ([11:56](https://youtu.be/aeTb5BdmTTc?t=716)) from mis-wired agents; people reverting to babysitting ([12:19](https://youtu.be/aeTb5BdmTTc?t=739)); long agent runs (he argues that's good); "merge hell" ([12:51](https://youtu.be/aeTb5BdmTTc?t=771)); experiment slop — treat as "prototype" and opt out of standards ([13:08](https://youtu.be/aeTb5BdmTTc?t=788)). Not "my setup" but "the shared setup" ([13:46](https://youtu.be/aeTb5BdmTTc?t=826)). Skiing: "pizza braking" crashes ([14:05](https://youtu.be/aeTb5BdmTTc?t=845)) — commit.

## Q&A (from captions)
1. Best progressive-disclosure strategies (question repeated by speaker)? "hard limit for like 100 lines" per skill.md ([14:59](https://youtu.be/aeTb5BdmTTc?t=899)) since a skill is a folder; runbooks referenced from code comments; CLAUDE.md/AGENTS.md as "a thin index" ([15:41](https://youtu.be/aeTb5BdmTTc?t=941)); check first-prompt context: "20, 25K tokens" baseline ([16:05](https://youtu.be/aeTb5BdmTTc?t=965)), "40K, 50K" means something's wrong ([16:11](https://youtu.be/aeTb5BdmTTc?t=971)).

## Architecture
```mermaid
flowchart LR
  IDX[Thin index AGENTS md] --> SK[Skills under 100 lines]
  IDX --> CM[Docs in code comments]
  SK --> SHIP[Ship it skill code done to PR ready]
  SHIP --> CI[CI and reviews]
  GARD[Nightly code gardener] --> REPO[Shared repo setup]
  CI --> REPO
  TEAM[Team feedback incl skeptics] --> SK
```

## Evidence
- Anecdotal from one ~10-person team; 400–500 issue blow-up; token thresholds as heuristics.

## Lessons
- Treat harness as shared team infrastructure owned by leadership; measure first-prompt context.

## Quotes
- "It's a job for leadership." ([5:47](https://youtu.be/aeTb5BdmTTc?t=347))

## Our analysis: layered context for Mahdi
- Software factories: the "ship it" skill is a factory station; the gardener is continuous maintenance.
- Reliable AI: adoption failure modes are human/organizational, not model-quality.

## Key concepts
[[Harness engineering]] · [[Progressive disclosure]] · [[Shared agent setup]] · [[Code gardener]] · [[Closing the loop]] · [[Team AI adoption]]

## Open questions
- How was the issue flood throttled once agents were re-wired?

## References
- Talk: https://www.youtube.com/watch?v=aeTb5BdmTTc
