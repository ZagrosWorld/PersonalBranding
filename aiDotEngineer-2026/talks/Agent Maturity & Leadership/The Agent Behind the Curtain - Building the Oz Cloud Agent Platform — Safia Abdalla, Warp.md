---
title: "The Agent Behind the Curtain: Building the Oz Cloud Agent Platform"
speaker: ["Safia Abdalla"]
company: Warp
date: 2026-08-22
url: https://www.youtube.com/watch?v=L173Z8DpaJg
batch: "Agent Maturity & Leadership"
format: talk (~20 min, slides, no Q&A in captions)
tags: [cloud-agents, platform-design, multi-harness, orchestration, open-source-triage, software-factory, warp-oz]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Maturity & Leadership]]

# The Agent Behind the Curtain: Building the Oz Cloud Agent Platform — Safia Abdalla (Warp)

Name per metadata; captions give handle "Captain Sophia" (likely captainsafia). "agent behind the current" = curtain; "Interact" project as captioned (likely nteract); "warp zone harness" = Warp's own harness; "Oz" named once. Star counts are her recollection ("I think"). Vendor talk. **Coverage:** all 531 available caption segments read (0:01–20:32); caption-free 0:01–0:12 (music), cause unknown, audio not checked. Slides not seen.

## TL;DR
- Background: "eight years" of dev tooling ([0:33](https://youtu.be/L173Z8DpaJg?t=33)), Jupyter core team ([0:39](https://youtu.be/L173Z8DpaJg?t=39)), Microsoft. Good tools meet devs where they are and grow with them; preferences (shell, harness, review) matter.
- Warp's arc: terminal → local agents → cloud for long-running work, which adds infra complexity. Principle: platforms "should take on complexity before it" reaches the user ([3:28](https://youtu.be/L173Z8DpaJg?t=208)).
- Primitives: (1) sandboxes — started managed, added "self-hosting" ([4:55](https://youtu.be/L173Z8DpaJg?t=295)) for teams with own infra/devboxes; (2) "multih harness support" ([5:32](https://youtu.be/L173Z8DpaJg?t=332)) (Claude Code, Codex, custom, Warp's) without becoming "fragmented" ([5:46](https://youtu.be/L173Z8DpaJg?t=346)) — shared conversation state "rehydrate" ([6:13](https://youtu.be/L173Z8DpaJg?t=373)) and artifacts (PRs, issues, files); (3) multi-agent orchestration — real work rarely fits "one prompt" ([6:45](https://youtu.be/L173Z8DpaJg?t=405)); research/implement/validate agents on different harnesses/models for a "real adversar adversarial" approach ([7:11](https://youtu.be/L173Z8DpaJg?t=431)); via an orchestrate prompt or "via the API" ([8:06](https://youtu.be/L173Z8DpaJg?t=486)); every component exposed via API/SDK.
- Internal use: non-engineers built "Slack bots" ([9:37](https://youtu.be/L173Z8DpaJg?t=577)), e.g. DevRel social-mention triage with "sentiment analysis" and proposed replies ([9:52](https://youtu.be/L173Z8DpaJg?t=592)), competitive research.
- Open-sourcing "about three months ago" ([10:39](https://youtu.be/L173Z8DpaJg?t=639)): stars "from around 20,000 to over 60,000" ([10:53](https://youtu.be/L173Z8DpaJg?t=653)–[10:57](https://youtu.be/L173Z8DpaJg?t=657)), thousands of PRs. New issues: an agent will "start to triage" ([11:51](https://youtu.be/L173Z8DpaJg?t=711)), research, ask clarifying questions, draft specs; all PRs go through agent review and humans aren't pinged "until an agent has" approved ([12:39](https://youtu.be/L173Z8DpaJg?t=759)); "self-improvement loops" ([13:03](https://youtu.be/L173Z8DpaJg?t=783)).
- She dislikes "software factory" ([14:37](https://youtu.be/L173Z8DpaJg?t=877), "hate it", [14:52](https://youtu.be/L173Z8DpaJg?t=892)) — where are the people? Potter's "mug" story ([15:05](https://youtu.be/L173Z8DpaJg?t=905)): a workshop with stations, verification, "dozens of apprentices" ([16:35](https://youtu.be/L173Z8DpaJg?t=995)). Workshop principles: event-driven automations, "observable" ([18:30](https://youtu.be/L173Z8DpaJg?t=1110)), self-improving, cost-effective. Goal: remove "toil and drudgery" ([19:24](https://youtu.be/L173Z8DpaJg?t=1164)) so non-developers can ship.

## Architecture
```mermaid
flowchart LR
  U[User or API or Slack bot] --> ORC[Orchestrator agent]
  ORC --> R[Research agent harness A]
  ORC --> I[Implement agent harness B]
  ORC --> V[Validate agent harness C]
  R --> SB[Sandbox managed or self hosted]
  I --> SB
  V --> SB
  SB --> ART[Shared state and artifacts PRs issues]
  ISS[OSS issue] --> TRI[Triage agent]
  TRI --> PRV[Agent PR review gate]
  PRV --> HUM[Human reviewers]
```

## Evidence
- Star growth and PR volume (approximate); no gate precision data.

## Lessons
- Normalize state/artifacts across harnesses; gate human attention behind agent review.

## Quotes
- platforms "should take on complexity before it" reaches the user ([3:28](https://youtu.be/L173Z8DpaJg?t=208)) — partial.

## Q&A
None in captions.

## Our analysis: layered context for Mahdi
- Software factories: directly relevant — a named critique of the term, offering "workshop" as a human-centred reframing Mahdi could cite.
- Reliable AI: agent-first review gate trades human load for risk of false approvals; not quantified.

## Key concepts
[[Cloud agents]] · [[Multi-harness support]] · [[Agent orchestration]] · [[Agent review gate]] · [[Software factory]] · [[Workshop metaphor]]

## Open questions
- How often do agent-approved PRs get rejected by humans?

## References
- Talk: https://www.youtube.com/watch?v=L173Z8DpaJg
