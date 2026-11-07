---
title: "Scaling GitHub for your Agents"
speaker: ["Sam Morrow"]
company: GitHub
date: 2026-04-27
url: https://www.youtube.com/watch?v=0n3MKk7r60w
batch: "Agentic Engineering Practice"
format: "talk (~20 min, slides and a short MCP-apps demo, one Q&A question)"
tags: [mcp, github-mcp-server, tool-count, context-reduction, oauth, security, scaling]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agentic Engineering Practice]]

# Scaling GitHub for your Agents — Sam Morrow (GitHub)

He introduces himself as "Sam" ([0:33](https://youtu.be/0n3MKk7r60w?t=33)), who leads development of GitHub's MCP server, speaking at AI Engineer Europe in London.
- **Coverage:** all 564 available caption segments read (0:07–20:24). No caption-free stretches of 10 s or more. One brief Q&A at the end.

## TL;DR
- **Origin:** local server open-sourced "April last year" ([1:32](https://youtu.be/0n3MKk7r60w?t=92)). It was the "most starred" repo that week ([1:49](https://youtu.be/0n3MKk7r60w?t=109)).
- **Tool bloat:** over "100 tools" ([2:18](https://youtu.be/0n3MKk7r60w?t=138)) made agents worse, matching "LangChain" research ([2:24](https://youtu.be/0n3MKk7r60w?t=144)).
- **Fixes tried:** toolsets, "dynamic tool" selection ([3:32](https://youtu.be/0n3MKk7r60w?t=212)), and an unreleased RAG tool search.
  - But "Everyone used the default settings" ([4:01](https://youtu.be/0n3MKk7r60w?t=241)).
  - Grouping proposals to the MCP spec have been "rejected" ([4:24](https://youtu.be/0n3MKk7r60w?t=264)).
  - Read-only mode is used by "17%" ([4:45](https://youtu.be/0n3MKk7r60w?t=285)); it maps to the readOnlyHint annotation, which no client filters on.
- **Context reduction:**
  - Focusing tools gave ~"49%" less initial load ([5:32](https://youtu.be/0n3MKk7r60w?t=332)). Grouped CRUD tools bring the default to "about 40 tools" ([5:42](https://youtu.be/0n3MKk7r60w?t=342)).
  - list_pull_requests output cut by more than "75%" ([6:08](https://youtu.be/0n3MKk7r60w?t=368)). Code mode is not ruled out.
- **Reliability:**
  - Tool success rate over "95%" ([6:49](https://youtu.be/0n3MKk7r60w?t=409)).
  - Agent "intent" is encoded into the tool surface ([7:08](https://youtu.be/0n3MKk7r60w?t=428)): multiple API calls server-side to save round trips.
  - "evals" ([7:32](https://youtu.be/0n3MKk7r60w?t=452)) test tool descriptions "against each other" ([7:49](https://youtu.be/0n3MKk7r60w?t=469)) so tools don't fight.
- **Security:**
  - "plain text" PATs ([8:26](https://youtu.be/0n3MKk7r60w?t=506)): long-lived and over-privileged.
  - Remote server with "OAuth 2.1" ([9:20](https://youtu.be/0n3MKk7r60w?t=560)); the team helped add "PKCE" ([9:26](https://youtu.be/0n3MKk7r60w?t=566)) to GitHub's authorization server.
  - Rejected "dynamic client registration" ([9:46](https://youtu.be/0n3MKk7r60w?t=586)): unbounded app growth, rate-limit bucketing, no reliable app identity. He is pushing for "client ID metadata" ([10:25](https://youtu.be/0n3MKk7r60w?t=625)).
  - "Invariant Labs" ([10:50](https://youtu.be/0n3MKk7r60w?t=650)) prompt-injection exfil attack; it's the "lethal trifecta" ([11:21](https://youtu.be/0n3MKk7r60w?t=681)), not unique to GitHub. Users range from "air-gapped" GHES ([11:54](https://youtu.be/0n3MKk7r60w?t=714)) to full-token setups.
  - Tools filtered by PAT "scopes" ([12:43](https://youtu.be/0n3MKk7r60w?t=763)); "step-up" OAuth ([12:50](https://youtu.be/0n3MKk7r60w?t=770)) scope challenges mean the tool call continues instead of failing; user-specific tools hidden for "server tokens" ([13:29](https://youtu.be/0n3MKk7r60w?t=809)).
- **Scale:**
  - Fully "stateless" ([13:48](https://youtu.be/0n3MKk7r60w?t=828)), with Redis sessions used only for client identity.
  - A new server instance on "every single request" ([14:28](https://youtu.be/0n3MKk7r60w?t=868)) with per-config/policy tools. No session affinity.
  - "7 million" tool calls a week ([14:47](https://youtu.be/0n3MKk7r60w?t=887)).
- **"Insiders"** mode ([15:19](https://youtu.be/0n3MKk7r60w?t=919)) feature flags; demo of "MCP apps" ([15:41](https://youtu.be/0n3MKk7r60w?t=941)) to edit an AI-drafted issue before posting (human in the loop).
- **Future:**
  - Automatic discovery; compositional tools ("piping", [16:42](https://youtu.be/0n3MKk7r60w?t=1002)); Cloudflare "code mode" ([16:46](https://youtu.be/0n3MKk7r60w?t=1006)) and tool search APIs.
  - "thousands of tools" will be normal ([17:03](https://youtu.be/0n3MKk7r60w?t=1023)), reversing the fewer-tools decisions. Experiment with "harnesses like Pi" ([17:34](https://youtu.be/0n3MKk7r60w?t=1054)).
- **Numbers:** "11 million" Docker downloads ([18:10](https://youtu.be/0n3MKk7r60w?t=1090)), "126 contributors" ([18:17](https://youtu.be/0n3MKk7r60w?t=1097)), "2,300" issues/PRs ([18:22](https://youtu.be/0n3MKk7r60w?t=1102)), "4,000 forks" ([18:43](https://youtu.be/0n3MKk7r60w?t=1123)), "30,000" stars ([18:51](https://youtu.be/0n3MKk7r60w?t=1131)), approaching "8 million" calls a week ([18:54](https://youtu.be/0n3MKk7r60w?t=1134)).

## Architecture
```mermaid
flowchart LR
  C[MCP client] --> AU[OAuth 2.1 PKCE or PAT]
  AU --> LB[Stateless remote server]
  LB --> NI[New server instance per request]
  NI --> TF[Tool filter config scopes policy]
  TF --> GH[GitHub APIs multi call per intent]
  LB --> RD[Redis session client identity]
  AU --> SU[Step up scope challenge]
```

## Evidence
- Usage numbers are first-party. Eval details are deferred to a blog post.

## Lessons
- Defaults matter more than options. Measure output tokens. Filter tools by auth scopes. Statelessness scales.

## Quotes
- "Everyone used the default settings." ([4:01](https://youtu.be/0n3MKk7r60w?t=241))

## Q&A
- **"What's your take on piping tool calls?"** ([19:43](https://youtu.be/0n3MKk7r60w?t=1183)) Try wrapping read-only MCP tools in a CLI with "proper help" ([20:01](https://youtu.be/0n3MKk7r60w?t=1201)); it's surprisingly effective.

## Our analysis: layered context for Mahdi
- **Reliable AI:** scope-derived tool filtering and step-up auth are concrete least-privilege patterns. Admitting that the lethal trifecta is unsolved is honest.

## Key concepts (prospective pages)
[[Tool bloat]] · [[Scope-filtered tools]] · [[Step-up OAuth]] · [[Stateless MCP servers]] · [[Lethal trifecta]] · [[MCP apps]]

## Open questions
- What did the eval methodology for competing tool descriptions look like?

## References
- Talk: https://www.youtube.com/watch?v=0n3MKk7r60w
