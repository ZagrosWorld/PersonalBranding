---
title: "How Many Credentials Should Your AI Agent Have? Zero."
speaker: ["Jim Clark"]
company: Docker
date: 2026-10-06
url: https://www.youtube.com/watch?v=ZUZVNKFSmTM
batch: "Personal Agents & Agent Consistency"
format: talk (~18 min, slides, no demo or Q&A in captions)
tags: [sandboxes, mcp-gateway, credentials, least-privilege, agent-identity, xaa, progressive-disclosure, docker]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Personal Agents & Agent Consistency]]

# How Many Credentials Should Your AI Agent Have? Zero. — Jim Clark (Docker)

Self-identified as "Jim", engineer at Docker; surname per metadata. Caption issues: "Entropic, Octo" ([12:27](https://youtu.be/ZUZVNKFSmTM?t=747)) likely = Anthropic, Okta (unverified); "cross app application" = cross-app access (XAA, as he names it); "ID jag" ([13:42](https://youtu.be/ZUZVNKFSmTM?t=822)) = ID-JAG authorization grant; "belaying" = belying; "contact size" = context size. Partnership and spec claims are as stated, unverified. **Coverage:** all 456 available caption segments (0:01–18:11) read; caption-free 0:01–0:13 and 17:55–18:11 (intro/outro), cause unknown, audio not checked. Slides not seen. No Q&A captioned.

## TL;DR
- Slides made with Claude Code using Marp and Mermaid MCPs ([0:54](https://youtu.be/ZUZVNKFSmTM?t=54)). Real topic: "AI safety" ([1:01](https://youtu.be/ZUZVNKFSmTM?t=61)) via sandboxes, gateways, harnesses. Agents run longer; he no longer sits saying "Yes. Yes." ([1:30](https://youtu.be/ZUZVNKFSmTM?t=90)); low supervision raises worry.
- Harness ≈ loop that takes context and "emits tool calls" ([2:45](https://youtu.be/ZUZVNKFSmTM?t=165)); harnesses proliferate and get swapped; alone it's in "a dead room" ([3:30](https://youtu.be/ZUZVNKFSmTM?t=210)) — MCPs bring context and tools. Safety = give only the needed resources to limit the "blast radius" ([4:33](https://youtu.be/ZUZVNKFSmTM?t=273)). Sandboxes started as the "entire laptop" ([5:04](https://youtu.be/ZUZVNKFSmTM?t=304)) and are shrinking; sandbox the tools and context flowing in, not the harness.
- "newsroom" analogy ([5:57](https://youtu.be/ZUZVNKFSmTM?t=357)): researcher sandbox with web but no write MCPs; "fact-checker" ([6:44](https://youtu.be/ZUZVNKFSmTM?t=404)) with fact DB but "no network" ([7:36](https://youtu.be/ZUZVNKFSmTM?t=456)); reporter with publisher/Notion MCP, no network. Combined, the workflow has everything, but no single sandbox holds "a dangerous combination" of unfiltered input plus powerful tools ([8:30](https://youtu.be/ZUZVNKFSmTM?t=510)).
- Coding example: an hour-long task needs Git "signing keys" for maybe "2 minutes" ([9:20](https://youtu.be/ZUZVNKFSmTM?t=560)); model the sandbox on "the intent" of the task ([9:41](https://youtu.be/ZUZVNKFSmTM?t=581)).
- Docker sandbox design: a single in-sandbox gateway endpoint (e.g. "mcp.gateway.docker.internal", [10:39](https://youtu.be/ZUZVNKFSmTM?t=639)) funnels all MCP traffic — "a control point" ([11:00](https://youtu.be/ZUZVNKFSmTM?t=660)); harnesses become "MCP agnostic" ([11:26](https://youtu.be/ZUZVNKFSmTM?t=686)). Credentials: "the right answer is always zero" ([12:05](https://youtu.be/ZUZVNKFSmTM?t=725)).
- XAA ([12:30](https://youtu.be/ZUZVNKFSmTM?t=750)): agent identity exchanged with existing IdP/SSO yields an "ID jag" authorization grant ([13:42](https://youtu.be/ZUZVNKFSmTM?t=822)) in the latest MCP spec, reusing existing OAuth resource servers without "crazy consent screens" ([14:07](https://youtu.be/ZUZVNKFSmTM?t=847)) and with centralized administration.
- Gateways enable "progressive disclosure" ([14:27](https://youtu.be/ZUZVNKFSmTM?t=867)) of tools; a workflow may use "50" MCPs but each sandbox needn't ([14:47](https://youtu.be/ZUZVNKFSmTM?t=887)). Orchestrators choose harness, MCPs, network rules (e.g. "api.github.com", [15:45](https://youtu.be/ZUZVNKFSmTM?t=945)), resources per task. "Never have any" creds in harnesses ([16:37](https://youtu.be/ZUZVNKFSmTM?t=997)). CLI: "brew install sbx" ([17:32](https://youtu.be/ZUZVNKFSmTM?t=1052)); colleague "Tushar" Jain demo later ([17:06](https://youtu.be/ZUZVNKFSmTM?t=1026)).

## Architecture
```mermaid
flowchart LR
  OR[Orchestrator reads task intent] --> SB1[Researcher sandbox web, no write]
  OR --> SB2[Fact-checker sandbox no network]
  OR --> SB3[Reporter sandbox publisher MCP]
  SB1 --> GW[MCP gateway control point]
  SB2 --> GW
  SB3 --> GW
  GW --> IDP[Identity provider XAA ID-JAG]
  IDP --> RS[Resource servers Notion GitHub Slack]
```

## Evidence
- Conceptual; no demo or measurements in this talk.

## Lessons
- Split workflows into intent-scoped sandboxes; keep credentials outside, brokered by a gateway.

## Quotes
- "the right answer is always zero." ([12:05](https://youtu.be/ZUZVNKFSmTM?t=725))

## Q&A
None in captions.

## Our analysis: layered context for Mahdi
- Reliable AI: a clean least-privilege story — separation of duties applied to agents, akin to the lethal-trifecta concern (that term is not used in the talk).
- Software factories: per-task sandbox provisioning is a factory station design.

## Key concepts
[[Agent sandboxes]] · [[MCP gateway]] · [[Zero credentials]] · [[Cross-app access]] · [[Progressive disclosure]] · [[Least privilege]] · [[Role separation]]

## Open questions
- How does the gateway enforce tool-level policy and audit per call?

## References
- Talk: https://www.youtube.com/watch?v=ZUZVNKFSmTM
