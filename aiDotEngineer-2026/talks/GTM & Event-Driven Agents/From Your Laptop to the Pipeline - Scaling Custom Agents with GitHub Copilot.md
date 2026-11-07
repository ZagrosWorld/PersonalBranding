---
title: "From Your Laptop to the Pipeline: Scaling Custom Agents with GitHub Copilot"
speaker: [Jose Palafox]
company: GitHub
date: 2026-10-10
url: https://www.youtube.com/watch?v=b9UhZkKjX_A
batch: "GTM & Event-Driven Agents"
format: talk + product walkthrough (~19 min)
tags: [github-copilot, custom-agents, copilot-cli, agent-marketplace, agentic-workflows, github-actions, orchestrate, cost, cache-hits, otel]
transcript: youtube-transcript-api (timestamped)
---
Up: [[GTM & Event-Driven Agents]]

# From Your Laptop to the Pipeline — Jose Palafox (GitHub)

## TL;DR
- There are two modes: **local agents** that you use yourself and **autonomous pipeline agents** that run for the repo.
- Every interface (IDE, CLI, SDK for Slack or Teams, github.com) goes through the same harness, "Cappy", the Copilot API service, which handles chunking, filtering against open-source matches, auth, metrics and audit logs.
- The scaling path has five steps:
  1. **Build** a custom agent in markdown, scaffolded by Copilot.
  2. **Share** it through a marketplace repo (versioning, updates, vulnerability notices) or an org-level `.github-private` repo.
  3. **Orchestrate** cross-repo work with sub-agents per issue and repo.
  4. Move it to **agentic workflows**: headless CLI `-p` in GitHub Actions, triggered by events or cron, with human slash-command gates.
  5. **Observe** cost and behaviour with OTel.
- Reusable agents raise cache hits and cut cost. Running in CI makes optimisation possible.

## The problem
Agents written locally don't spread, can't act in other repos, run on a personal budget and identity, stop when the laptop does, and are invisible to anyone trying to optimise cost. Agentic development also adds "lots of spaghetti code" and duplication ([13:29](https://youtu.be/b9UhZkKjX_A?t=809)).

## Solution architecture
```mermaid
flowchart TD
  IF[IDE / Copilot CLI / SDK Slack-Teams / github.com] --> CAPI[Cappy: Copilot API harness<br/>chunking, OSS filter, auth, metrics, audit]
  CAPI --> MP[Model providers] --> CAPI
  A[Custom agent .md<br/>model + instructions, scaffolded] --> M[Marketplace repo / .github-private]
  M --> IF
  O[orchestrate: issues -> sub-agents per repo] --> CAPI
  subgraph Pipeline[Agentic workflows in GitHub Actions]
    CR[cron / event trigger] --> D[Dedup-finder agent -> issues]
    D --> H1{Dev slash command}
    H1 --> PM[PRD agent -> plan]
    PM --> IM[Copilot implements]
    IM --> H2{Dev acceptance}
  end
  Pipeline --> OT[OTel -> SIEM/logging: tokens, P90 cost, tool failures]
```
- Built-in CLI agents: an explorer agent on a small model ("Haiku") for code-base research; "Rubber duck" validates a plan written by Opus with a pass from GPT ([4:09](https://youtu.be/b9UhZkKjX_A?t=249)).
- Pipeline agents run "on that repo's budget, not on my budget" and with the repo's identity ([11:55](https://youtu.be/b9UhZkKjX_A?t=715)).
- Cost loop: when an agent "exceeds its P90" cost, investigate; A/B test front matter or models to pick a cheaper one ([18:07](https://youtu.be/b9UhZkKjX_A?t=1087)).

## Numbers (speaker claims)
| Claim | Value | Source |
|---|---|---|
| Agents in the gh-aw project, which is built by agents | "I don't know, 200 agents" | [15:02](https://youtu.be/b9UhZkKjX_A?t=902) |
| Off-the-shelf pipeline agents in Agentics (githubnext) | "30 or so" | [16:35](https://youtu.be/b9UhZkKjX_A?t=995) |
| Speaker tenure | "6 and 1/2 years" at GitHub | [0:01](https://youtu.be/b9UhZkKjX_A?t=1) |
The speaker himself hedged the 200 figure.

## What failed / tried first
- Running agents only locally (no visibility, interruptions, personal budget).
- Agents confined to the repo they live in.
- No central repo for sharing agents and skills, which is common at customers.

## Lessons
- Choose the model per agent; use a different provider to review a plan.
- Create a central marketplace first when scaling adoption.
- Shared, standardised agents raise the "cash rate" (cache rate, as heard) and lower the bill ([9:50](https://youtu.be/b9UhZkKjX_A?t=590)).
- Put human gates between pipeline phases so people decide when to spend more.
- Move workloads to CI to gain observability and optimisation.

## Quotes
- "it all just ends up being marked down at the end of the day" ([3:39](https://youtu.be/b9UhZkKjX_A?t=219))
- "Not every agent needs to be me taking an action." ([12:27](https://youtu.be/b9UhZkKjX_A?t=747))
- "if I can't see it, I can't do any of that optimization" ([17:37](https://youtu.be/b9UhZkKjX_A?t=1057))

## Tools and companies
GitHub Copilot (IDE, CLI with `/agents`, `/remote`, `-p`; SDK; cloud agent; Copilot app `orchestrate`), marketplace repos, `.github-private`, awesome-copilot, GitHub Actions, gh-aw (agentic workflows), githubnext Agentics, OTel, Haiku, Opus, GPT, Slack, Teams, Semmle (named as a past acquisition).

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Reliable AI:** P90 cost alerts per agent plus model A/B tests give a concrete FinOps loop for agents.
- **Software factory:** issue → slash-command gate → PRD agent → implementation → acceptance gate is a ready-made factory pipeline on GitHub; gh-aw being "built entirely by agents" is a reference case. Compare [[Software Factories]].
- **Personal brand:** publish your own skills and agents as a marketplace repo, as a portfolio piece.
- **Founder:** put dedup and doc-update agents on cron early to keep an AI-written codebase tidy.

## Key concepts
[[Copilot harness]] · [[Agent marketplace]] · [[Agentic workflows]] · [[Pipeline agents]] · [[Cross-repo orchestration]] · [[Agent cost observability]]

## Open questions
- What are the cost and cache-hit numbers after standardisation? (not stated)
- How are pipeline agent permissions scoped? (only "repo identity" is mentioned)

## References
- Talk: https://www.youtube.com/watch?v=b9UhZkKjX_A
