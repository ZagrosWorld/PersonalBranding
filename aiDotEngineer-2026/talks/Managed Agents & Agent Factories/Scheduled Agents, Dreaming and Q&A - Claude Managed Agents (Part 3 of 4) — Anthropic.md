---
title: "Scheduled Agents, Dreaming and Q&A: Claude Managed Agents (Part 3 of 4)"
speaker: ["Anthropic presenters (one addressed as Gabe; others unnamed in captions)"]
company: Anthropic
date: 2026-10-12
url: https://www.youtube.com/watch?v=qJtcEDc_WJU
batch: "Managed Agents & Agent Factories"
format: "workshop segment (~26 min): demo finale then ~22 min audience Q&A"
tags: [managed-agents, deployments, scheduling, dreaming, rbac, multi-tenancy, evals, q-and-a]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Managed Agents & Agent Factories]]

# Scheduled Agents, Dreaming and Q&A — Claude Managed Agents (Part 3 of 4), Anthropic

The metadata names no speakers. In the captions one presenter is called "Gabe" by the other, and the rest are unnamed. This is part 3 of a 4-part workshop: it starts mid-demo, so the earlier context is in other parts (Part 1 is in this batch; Parts 2 and 4 are not in this category). Caption issues: "cloud" is Claude, our back/arvback is RBAC, "streaming analysis" is probably dreaming, "sunet five" is probably Sonnet 5, "hepo" is unknown, and "memory server" means memory store. The demo had Wi-Fi trouble and some deployments were "failing". **Coverage:** I read all 726 available caption segments (0:01–26:11). The only caption-free stretch is 0:01–0:12 (music); its cause is unknown and the audio was not checked. Demo screens were not seen.

## TL;DR (demo)
- **Multi-session orchestration:** the request was to analyze "Google and Microsoft" ([0:18](https://youtu.be/qJtcEDc_WJU?t=18)). A custom "dispatch analysis" tool ([0:38](https://youtu.be/qJtcEDc_WJU?t=38)) spins up one session per ticker. Each session runs multi-agent work with outcome definitions and shared memory stores.
- **Deployments for recurring work** ([1:22](https://youtu.be/qJtcEDc_WJU?t=82)):
  - The use case is running analysis on a schedule, e.g. "9:00 am" daily ([1:14](https://youtu.be/qJtcEDc_WJU?t=74)) or the "first of the month" ([1:17](https://youtu.be/qJtcEDc_WJU?t=77)).
  - A deployment combines an agent definition, a schedule, initial messages, and resources such as memory stores, repos and files.
  - It is API-first; the demo UI listed deployments and triggered them, and some runs failed live.
- **Dreaming preview:**
  - You pick a memory store, a model and optional instructions, and analyze the "last 30 days" of sessions ([3:29](https://youtu.be/qJtcEDc_WJU?t=209)) using sub-agents over the transcripts.
  - In the demo it found gaps in "the skill that we created" ([4:04](https://youtu.be/qJtcEDc_WJU?t=244)) and updated the memory store.
  - Planned: improving skills and prompts directly.

## Q&A (from captions)
1. **Telemetry** ([4:45](https://youtu.be/qJtcEDc_WJU?t=285))? All events are available in the console and through the API (debug view). You filter them yourself. Export to "OTEL" ([5:42](https://youtu.be/qJtcEDc_WJU?t=342)) is possible by building a connector on the API.
2. **How long can agents run?** Compaction is managed, and they have seen "10-hour sessions in production" ([6:19](https://youtu.be/qJtcEDc_WJU?t=379)). Daily tasks over months are fine.
3. **Orchestration graphs?** For now you use sub-agents and tell Claude what you want. Their view: remove guardrails as Claude improves and "let it cook" ([7:10](https://youtu.be/qJtcEDc_WJU?t=430)). There is no graph UI "yet".
4. **Enterprise separation/RBAC?** Today the primitive is "workspaces" ([8:16](https://youtu.be/qJtcEDc_WJU?t=496)); "our back is on our road map" ([8:36](https://youtu.be/qJtcEDc_WJU?t=516)).
5. **Is a deployment a snapshot?** No. It runs sessions on a schedule, e.g. research NVIDIA "once every quarter" ([9:16](https://youtu.be/qJtcEDc_WJU?t=556)). Memory stores are independent and get attached to sessions.
6. **What is a harness, and how do you gain confidence?** In CMA the harness is "the tool loop execution" ([10:07](https://youtu.be/qJtcEDc_WJU?t=607)); the session is the unit of work for building your own. For confidence, run evals and use outcomes with a rubric and "max iterations" ([11:05](https://youtu.be/qJtcEDc_WJU?t=665)).
7. **Skills vs agents?** Whether to use a "thick" or thin harness, or thick skills, keeps changing ([11:56](https://youtu.be/qJtcEDc_WJU?t=716)). Helpers "melt away" as Claude improves ([12:12](https://youtu.be/qJtcEDc_WJU?t=732)), so run evals. Skills are a good abstraction today; multi-agent setups often help, but your mileage may vary.
8. **Dreaming plus evals?** You choose the duration (e.g. 30 days, [13:40](https://youtu.be/qJtcEDc_WJU?t=820)). They run evals internally and report customer uplift, without numbers. It is in "research preview" ([14:25](https://youtu.be/qJtcEDc_WJU?t=865)). The questioner pushed for eval-gated branching of dreams; the answer was a joke ("trust me", [14:59](https://youtu.be/qJtcEDc_WJU?t=899)), so this is effectively unanswered.
9. **Is it just Claude Code in a box?** Claude Code was the "inspiration" ([16:07](https://youtu.be/qJtcEDc_WJU?t=967)), but CMA is an API and infrastructure product, not a terminal tool.
10. **Bedrock?** Not available on "bedrock" ([17:24](https://youtu.be/qJtcEDc_WJU?t=1044)); it is available through the Claude platform on AWS. **Non-Anthropic models?** "cloud models only for now" ([17:52](https://youtu.be/qJtcEDc_WJU?t=1072)).
11. **Multi-tenancy?** Bringing your own key per end user is discouraged because you lose observability. Use workspaces, either one per customer or a shared workspace with your own mapping; there is no RBAC beyond workspaces yet. **Scaling knobs?** None: you just make API calls, subject to rate limits.
12. **Deploying to customers?** Build your own UI that calls the API. Production examples given: "notion external agents" ([22:33](https://youtu.be/qJtcEDc_WJU?t=1353)) and Atlassian/Jira integrations.
13. **New model?** "sunet five" ([23:23](https://youtu.be/qJtcEDc_WJU?t=1403)) is supported.
14. **Co-work users moving up?** Co-work is for personal agents; CMA is for team or product agents. There is a managed-agents skill in Claude Code, and a console quick start.
15. **On-prem?** They are "seriously" considering it ([25:50](https://youtu.be/qJtcEDc_WJU?t=1550)); nothing to share.

## Architecture
```mermaid
flowchart LR
  DEP[Deployment schedule plus agent def plus resources] --> SES[Sessions per run]
  ORC[Main agent dispatch tool] --> SES
  SES --> SUB[Sub agents with outcomes]
  SES --> MEM[Attached memory store]
  LOG[Session transcripts 30 days] --> DRM[Dreaming sub agents]
  DRM --> MEM
  WS[Workspaces tenancy] --> SES
```

## Evidence
- The demo partly failed live. "10-hour sessions" is a spoken observation. The dreaming uplift is claimed without numbers.

## Lessons
- Treat memory as an attachable resource. Gate self-improvement on your own evals; the vendor offered no eval-gated dreaming.

## Quotes
- "let it cook" ([7:10](https://youtu.be/qJtcEDc_WJU?t=430))

## Our analysis: layered context for Mahdi
- **Reliable AI:** the Q&A exposes real gaps (no RBAC, no OTEL export, no eval-gated dreaming). These are useful counterweights to Part 1's claims.
- **Software factories:** deployments are the scheduling layer of an agent factory.

## Key concepts (prospective pages)
[[Scheduled agent deployments]] · [[Dreaming]] · [[Memory stores]] · [[Workspaces tenancy]] · [[Thin harness thick skills]] · [[Outcome graders]]

## Open questions
- How is a bad dream (one that degrades memory) detected and rolled back?

## References
- Talk: https://www.youtube.com/watch?v=qJtcEDc_WJU
