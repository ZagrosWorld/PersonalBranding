---
title: "ACP: The Universal Remote Control for AI Agents"
speaker: [Alex Hancock]
company: Block
date: 2026-09-09
url: https://www.youtube.com/watch?v=YkNulwcc5jk
batch: "Enterprise Readiness & Agent Costs"
format: talk + live demos (~11 min)
tags: [acp, agent-client-protocol, goose, mcp, interoperability, json-rpc, remote-transport, zed, jetbrains]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Enterprise Readiness & Agent Costs]]

# ACP: The Universal Remote Control for AI Agents — Alex Hancock (Block)

## TL;DR
- Problem: harness interfaces are bespoke, and some harnesses have only one client. That's like needing one browser per website.
- MCP standardizes the agent → tools direction ("everyone uses MCP"). Nothing standard exists yet for **client → agent**: giving tasks and getting updates.
- **ACP (Agent Client Protocol)** came from Zed and JetBrains: one quality client implementation controls any harness. The Goose team sees broader use beyond editors.
- Design: connections with capabilities; sessions; user messages; agent replies (text, images, audio), tool-call notifications and **permission requests**. JSON-RPC. Extensible via `_`-prefixed custom methods, so common patterns can graduate to the standards track.
- Demo: Goose over stdio, driven from Zed and from a Poolside terminal client with the same experience. Block specified a **remote HTTP transport with a WebSocket upgrade** (landing now). A live-coded client sends "Write a poem" over the network.
- Four movable components: client, harness, tools (MCP), model. With remote transports for all, any of them can live anywhere.

## The problem
"we don't yet have a good solution or a standard for client software to tell agents what to do" ([2:36](https://youtu.be/YkNulwcc5jk?t=156)).

## Solution architecture
```mermaid
flowchart LR
  C1[Zed] -->|ACP stdio| H[Harness: Goose]
  C2[Poolside terminal client] -->|ACP stdio| H
  C3[Custom/mobile/white-label client] -->|ACP HTTP + WebSocket| H
  H -->|MCP| T[Tools]
  H -->|Responses-style API| M[Model]
  H -->|tool-call notifications, permission requests| C1
```

## Numbers
- MCP has "thousands or tens of thousands of servers" (rough claim). No other metrics.

## What failed / tried first
ACP initially lacked remote support; Block added the HTTP transport ([7:15](https://youtu.be/YkNulwcc5jk?t=435)).

## Lessons
- Standards create ecosystems and markets, and competition among clients raises UX quality.
- Extension conventions let a protocol be "shaped by usage".

## Quotes
- "the most powerful thing about MCP is not anything about MCP itself, but it's that everyone uses MCP" ([2:36](https://youtu.be/YkNulwcc5jk?t=156))
- "aligning on standards and making sure that they have good transport stories is what's going to let us move all the pieces" ([8:19](https://youtu.be/YkNulwcc5jk?t=499))

## Tools and companies
Block (Cash App, Square, Tidal, captioned "Title"), Goose (donated to the Linux Foundation), MCP (Rust SDK), ACP, Zed, JetBrains/IntelliJ, Poolside AI, Codex.

## Q&A
None. He opened with a joke that he hasn't implemented MCP tasks support "because I'm lazy".

## Our analysis: layered context for Mahdi
- **Reliable AI:** standard permission-request messages make human-in-the-loop portable.
- **Software factory:** ACP lets one personal dashboard drive several harnesses; it relates to remote control in [[Your Attention Is the Bottleneck, Not Your Agents]].
- **Personal brand:** a clear explainer of ACP as MCP for the other direction.
- **Founder:** building an ACP client (e.g. mobile) is a low-cost niche.

## Key concepts
[[Agent Client Protocol]] · [[Model Context Protocol]] · [[Harness interoperability]] · [[Remote transport]]

## Open questions
- ACP's governance and standards track in relation to the Linux Foundation (not stated).

## References
- Talk: https://www.youtube.com/watch?v=YkNulwcc5jk
- ACP site (linked in the talk)
