---
title: "Designing CLIs for Agents, Not Humans"
speaker: [Pedro Lopez]
company: Airbyte
date: 2026-10-09
url: https://www.youtube.com/watch?v=3wj6sgbi1YA
batch: "Enterprise Readiness & Agent Costs"
format: talk + demos (~18 min)
tags: [cli-design, mcp-design, context-store, oauth, elicitation, skills, progressive-discovery, json-io]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Enterprise Readiness & Agent Costs]]

# Designing CLIs for Agents, Not Humans — Pedro Lopez (Airbyte)

Coverage (audit 2026-11-07): all 419 caption segments, 0:01–18:03, read end to end from the saved JSON.

## TL;DR
- Airbyte has gone from open-source data movement to the "data and action layer" for agents. Its **context store** is a search-optimized index over SaaS tools (Zendesk, Stripe, GitHub, HubSpot...). The interfaces are SDK, UI, MCP and CLI, which cover resource management, **secure third-party auth** (credentials never exposed to agents) and **ask and act** (search, read, write).
- MCP and CLI are **thin presentational layers** over shared APIs, generated from OpenAPI specs as the source of truth. The platform deploys "over 10 times a day".
- **MCP lessons:** keep the tool count small (two tools, `describe` for schema and `execute` for read, write and delete, with progressive discovery rather than a tool per entity). OAuth is the way (captioned "Olaf is the way") (clients like Claude's custom connectors offer no bearer-token field). Users expect mobile-app-like **long-lived sessions**. **Elicitation is not the way** (yet): URL-mode elicitation isn't supported by clients like Claude Desktop, so they generate their own connect links.
- **CLI lessons:** design for agents. JSON in, JSON out (pipe to `jq`). Consistent noun-verb (`connectors list`, `workspace list`). If agents keep making the same mistake, "consider making that your contract". Ship **skills** with the CLI, using references for progressive disclosure. **No interactive prompts**: use flags, env vars and config files out of band.
- Trade-offs: MCP has uneven spec support and provider limits (Claude's "2 kilobyte limit" on descriptions, tool runtime limits). CLIs have versioning and update burdens and no limits, so agents can loop. Use MCP for non-technical users, prototypes and one-off reports; use the CLI for technical users, long tasks and long outputs (Unix pipes, head, tail).

## The problem
How do you expose one platform to agents through both the MCP and CLI ecosystems without duplicated logic or leaked credentials?

## Solution architecture
```mermaid
flowchart LR
  OA[OpenAPI specs] --> API[Shared platform APIs]
  API --> CS[(Context store index<br/>Zendesk, Stripe, HubSpot...)]
  MCP[Hosted MCP: describe + execute<br/>OAuth, long sessions] --> API
  CLI[CLI: JSON in/out, noun-verb<br/>flags/env/config, shipped skill] --> API
  ChatGPT & Claude --> MCP
  Agents[Coding agents] --> CLI
  LINK[Generated connect link widget] --> CS
```

## Additional source detail (audit)
- **Speaker** ([0:01](https://youtu.be/3wj6sgbi1YA?t=1)–[0:10](https://youtu.be/3wj6sgbi1YA?t=10)): Pedro, software engineer at Airbyte ("Airbet"/"Airbite" in captions).
- **Interfaces** ([1:35](https://youtu.be/3wj6sgbi1YA?t=95)–[2:05](https://youtu.be/3wj6sgbi1YA?t=125)): the SDK is for people building their own agents. The web UI is a quick path. MCP and CLI bring the context store into existing agents like ChatGPT and Claude.
- **Distribution** ([4:10](https://youtu.be/3wj6sgbi1YA?t=250)–[4:40](https://youtu.be/3wj6sgbi1YA?t=280)): listed in ChatGPT's official app store. The Anthropic directory application was still pending (he asked anyone from Anthropic in the room to approve it). Otherwise you paste in the hosted MCP URL.
- **MCP demo** ([5:00](https://youtu.be/3wj6sgbi1YA?t=300)–[5:50](https://youtu.be/3wj6sgbi1YA?t=350)): it found four connectors, then answered a request to show five paying customers with Zendesk support tickets by cross-referencing Zendesk and Stripe through the context store.
- **Auth details** ([7:00](https://youtu.be/3wj6sgbi1YA?t=420)–[8:20](https://youtu.be/3wj6sgbi1YA?t=500)): bearer auth is technically possible but "you're really going to have a hard time". Long-lived MCP sessions are stored and managed separately from web-app sessions, with their own lifecycle.
- **Elicitation history** ([9:00](https://youtu.be/3wj6sgbi1YA?t=540)–[10:00](https://youtu.be/3wj6sgbi1YA?t=600)): form-mode elicitation was the only option for a long time and isn't suitable for API credentials. URL mode came later and resembles their own connect-link widget, but clients like Claude Desktop reject it.
- **CLI demo** ([10:10](https://youtu.be/3wj6sgbi1YA?t=610)–[11:00](https://youtu.be/3wj6sgbi1YA?t=660)): the same two questions, with the agent first loading the shipped skill. It returned the same five customers.
- **Skill trigger** ([14:05](https://youtu.be/3wj6sgbi1YA?t=845)–[14:20](https://youtu.be/3wj6sgbi1YA?t=860)): the skill's description surfaces "whenever you ask anything about connectors", which prompts the agent to invoke the CLI.
- **Close** ([19:40](https://youtu.be/3wj6sgbi1YA?t=1180)–[19:55](https://youtu.be/3wj6sgbi1YA?t=1195)): a booth and hiring plug. No Q&A.

## Numbers (speaker claims)
- Platform changes "over 10 times a day" ([3:12](https://youtu.be/3wj6sgbi1YA?t=192)); Claude 2 KB description limit ([15:42](https://youtu.be/3wj6sgbi1YA?t=942)). Demo: four connectors, five paying customers with Zendesk tickets.

## What failed / tried first
- One tool per connector entity (rejected through trial and error).
- Non-OAuth MCP auth.
- MCP elicitation for credentials (unsupported by clients).
- Human-style interactive CLI prompts, where agents "get stuck".

## Lessons
See the TL;DR. The meta-lesson is that agent mistakes are design feedback.

## Quotes
- "thin unified interfaces into our platform, not reimplementations of the platform" ([2:39](https://youtu.be/3wj6sgbi1YA?t=159))
- "Make it dead simple for agents to stumble across the the right way" ([13:05](https://youtu.be/3wj6sgbi1YA?t=785))

## Tools and companies
Airbyte, ChatGPT apps store, Anthropic/Claude connectors, Claude Desktop, MCP (OAuth, elicitation), OpenAPI, jq, Zendesk, Stripe, HubSpot, GitHub.

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Reliable AI:** describe plus execute with progressive discovery generalizes to any large API.
- **Software factory:** our tools (flat.py, verify_deep) should be JSON-in/out, non-interactive and come with skills. Relates to [[ACP - The Universal Remote Control for AI Agents]].
- **Personal brand:** a practical checklist post: 8 rules for agent-first CLIs.
- **Founder:** ship both an MCP (for reach) and a CLI (for power users).

## Key concepts
[[Agent-first CLI design]] · [[Progressive discovery]] · [[MCP OAuth]] · [[MCP elicitation]] · [[Skills as discovery]]

## Open questions
- How do they handle CLI versioning in practice? (named as a pain point, not solved)

## References
- Talk: https://www.youtube.com/watch?v=3wj6sgbi1YA
