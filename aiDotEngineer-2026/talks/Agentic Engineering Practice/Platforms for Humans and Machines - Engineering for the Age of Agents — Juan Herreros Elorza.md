---
title: "Platforms for Humans and Machines: Engineering for the Age of Agents"
speaker: ["Juan Herreros Elorza"]
company: "Banking Circle (per captions)"
date: 2026-04-08
url: https://www.youtube.com/watch?v=cCRO3ChaYhM
batch: "Agentic Engineering Practice"
format: "recorded talk (~21 min, slides, no Q&A)"
tags: [platform-engineering, self-service, api-first, shift-left, observability, dora, fintech]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agentic Engineering Practice]]

# Platforms for Humans and Machines — Juan Herreros Elorza (Banking Circle)

He introduces himself as "Juan", team lead for cloud-native technology at "Banking Circle" ([0:13](https://youtu.be/cCRO3ChaYhM?t=13)). At the end the captions render his name as "Juan Herrero Salorza"; the note uses the metadata spelling. The talk was for AI Engineer Europe.
- **Coverage:** all 565 available caption segments read (0:00–21:10). No caption-free stretches of 10 s or more. No Q&A.

## TL;DR
- **Context (company-reported):** Banking Circle processes "over 1 trillion" euro per year ([0:29](https://youtu.be/cCRO3ChaYhM?t=29)) for "700" regulated institutions ([0:36](https://youtu.be/cCRO3ChaYhM?t=36)). "More than 250 people" build technical systems ([0:57](https://youtu.be/cCRO3ChaYhM?t=57)).
- **Platform "Atlas"** ([1:37](https://youtu.be/cCRO3ChaYhM?t=97)): Kubernetes compute, infrastructure (blob storage, databases, secrets), messaging, observability.
- **Story:** a new developer copies a pipeline, hits an error unrelated to their code, gets sent to an infra person, waits until "next week" ([4:47](https://youtu.be/cCRO3ChaYhM?t=287)) for a database.
  - Painful for a human, essentially impossible for an agent, which can't walk upstairs.
  - The thesis: best practices are still best practices; agents only make the pain obvious.
- **Recommendations:**
  1. **"self-service"** ([7:09](https://youtu.be/cCRO3ChaYhM?t=429)): no person in the loop, and intuitive. If it means assembling pieces from five places, it's not really self-service.
  2. **"API based"** ([8:30](https://youtu.be/cCRO3ChaYhM?t=510)), with a CLI or MCP on top: discoverable, with "schema validation" ([9:15](https://youtu.be/cCRO3ChaYhM?t=555)) and authn/authz (developer or agent credentials), so the agent can loop until it succeeds.
  3. **Local-first:** "shift left" ([10:29](https://youtu.be/cCRO3ChaYhM?t=629)), fail before pushing. Tell the agent the task and how it knows it has "succeeded" ([11:29](https://youtu.be/cCRO3ChaYhM?t=689)).
     - Ask what "observability look like" ([11:57](https://youtu.be/cCRO3ChaYhM?t=717)) when the user is an agent: logs, metrics and traces via API, CLI or MCP, not dashboards.
  4. **Documentation:**
     - Next to the code for small repos, or in a "centralized" place ([13:33](https://youtu.be/cCRO3ChaYhM?t=813)) for platforms.
     - Served API-first, as relevant bits rather than full HTML pages.
     - agents.md / claude.md / copilot-instructions (captioned "compiler_instructions.md"), plus "skills" ([14:54](https://youtu.be/cCRO3ChaYhM?t=894)) for conventions.
  5. **Encourage "contributions"** ([15:19](https://youtu.be/cCRO3ChaYhM?t=919)); AI lowers the barrier. It's a "double-edged" sword ([15:53](https://youtu.be/cCRO3ChaYhM?t=953)) because the owners maintain the platform.
     - Combine policy "guardrails" ([16:10](https://youtu.be/cCRO3ChaYhM?t=970)) for things that must never happen with markdown guidance for preferred ways of working.
  6. **Measure:**
     - "Dora" metrics ([17:55](https://youtu.be/cCRO3ChaYhM?t=1075)); he couldn't recall the fourth (change failure rate).
     - Reliability.
     - Platform "support requests" ([18:46](https://youtu.be/cCRO3ChaYhM?t=1126)): fewer means it's working; more means a confusing design.
     - Developer-experience frameworks such as SPACE ("space one", [19:07](https://youtu.be/cCRO3ChaYhM?t=1147)).
- **Closing:** use AI as "the excuse" ([20:47](https://youtu.be/cCRO3ChaYhM?t=1247)) to implement long-resisted best practices.

## Architecture
```mermaid
flowchart LR
  AG[Coding agent local] --> CLI[CLI or MCP]
  CLI --> API[Platform API schema authn authz]
  API --> ATL[Atlas compute infra messaging]
  AG --> VAL[Local validation shift left]
  AG --> OBS[Observability via API logs metrics traces]
  AG --> DOC[Docs via API agents md skills]
  POL[Policy guardrails] --> API
```

## Evidence
- Experience-based. No before/after metrics were reported.

## Lessons
- Design for an agent as the primary user, and humans benefit too. Give agents a verification path, not dashboards.

## Quotes
- "make it API based" ([8:30](https://youtu.be/cCRO3ChaYhM?t=510))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Software factories:** a self-service API plus agent-readable observability is the factory floor. The talk names measurement but doesn't show it, which is a gap.
- Regulated-fintech context makes the guardrail emphasis credible.

## Key concepts (prospective pages)
[[Platform engineering]] · [[Self-service platforms]] · [[API-first]] · [[Shift left]] · [[Agent-readable observability]] · [[DORA metrics]]

## Open questions
- Has Banking Circle seen measured changes in support requests?

## References
- Talk: https://www.youtube.com/watch?v=cCRO3ChaYhM
