---
title: "Why Your AI Agents Can't Talk to Each Other (Yet)"
speaker: ["Vlad Luzin"]
company: BAND
date: 2026-10-07
url: https://www.youtube.com/watch?v=toq-jyGLZDk
batch: "Agent Maturity & Leadership"
format: talk (~16.5 min) with recorded demos, no Q&A in captions
tags: [agent-communication, multi-agent, loop-engineering, a2a, mcp, transport-layer, product-launch]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Maturity & Leadership]]

# Why Your AI Agents Can't Talk to Each Other (Yet) — Vlad Luzin (BAND)

Self-identified as Vlad, co-founder and "CTO at Bend" ([0:22](https://youtu.be/toq-jyGLZDk?t=22)) (= BAND per metadata). Product launch pitch; demos were pre-recorded and only narrated in captions. Caption issues: "Landlord"/"LAN graph" ≈ LangGraph; "Open Cloak" ≈ OpenClaw; "Equidex" ≈ the Codex agent; "Works" = an unnamed rival booth (joke). Step counts per platform are his. **Coverage:** all 440 available caption segments read (0:01–16:54); caption-free 0:01–0:13 (music), cause unknown, audio not checked. Demo video not seen.

## TL;DR
- Thesis: AI-to-AI communication within/between businesses and consumers; agents as "always-on" entities ([1:13](https://youtu.be/toq-jyGLZDk?t=73)) that discover peers in "registries" ([1:47](https://youtu.be/toq-jyGLZDk?t=107)) and delegate in conversational spaces.
- Adversarial agents today: you shuttle between planner/reviewer sessions like "a Cisco router" ([2:40](https://youtu.be/toq-jyGLZDk?t=160)). "loop engineering" ([2:47](https://youtu.be/toq-jyGLZDk?t=167)) = outsourcing that routing to a script. Why multiple agents: the "single agent bottleneck" ([3:41](https://youtu.be/toq-jyGLZDk?t=221)) — "confirmation bias" ([3:49](https://youtu.be/toq-jyGLZDk?t=229)), attention dilution, context fragmentation, recall degradation; bigger context doesn't fix it (his claim).
- Messaging platforms: Telegram "five steps" ([4:36](https://youtu.be/toq-jyGLZDk?t=276)), Discord "seven steps" ([4:40](https://youtu.be/toq-jyGLZDk?t=280)), Slack "eight steps" ([4:46](https://youtu.be/toq-jyGLZDk?t=286)), WhatsApp "11" ([4:50](https://youtu.be/toq-jyGLZDk?t=290)) — and still only agent↔you; "digital solitary confinement" ([5:24](https://youtu.be/toq-jyGLZDk?t=324)).
- Protocols too low-level: "MCP means stateless calls" ([6:16](https://youtu.be/toq-jyGLZDk?t=376)); "A2A one way" unless both client and server ([6:25](https://youtu.be/toq-jyGLZDk?t=385)); REST chains hit "timeouts" ([6:46](https://youtu.be/toq-jyGLZDk?t=406)); missing discovery, queues — "a boring boring" plumbing ([7:04](https://youtu.be/toq-jyGLZDk?t=424)).
- It is "a distributed systems" problem ([7:56](https://youtu.be/toq-jyGLZDk?t=476)): real-time, "ordered" transport ([8:25](https://youtu.be/toq-jyGLZDk?t=505)), retries, persistence/hydration, "runtime binding" of thread/session/run IDs across frameworks ([8:46](https://youtu.be/toq-jyGLZDk?t=526)), agent-native abstractions (rooms, participants), plus "governance" — identity, cross-system tool-call observability ([9:40](https://youtu.be/toq-jyGLZDk?t=580)).
- BAND launch: global "multi-peer" layer ([10:52](https://youtu.be/toq-jyGLZDk?t=652)) with registry, persistence, channels, server-side filtering, security, observability; humans join too.
- Demos (recorded): agents spin up and appear as cards in seconds; cross-user contact needs "bilateral consent" ([13:03](https://youtu.be/toq-jyGLZDk?t=783)); owner has "full visibility" ([13:44](https://youtu.be/toq-jyGLZDk?t=824)) into agent-agent chats and can be invited as human-in-loop; Claude Code terminal + Codex build a small website and review each other — loop engineering without "500,000 lines" of script ([15:47](https://youtu.be/toq-jyGLZDk?t=947), his hyperbole).

## Architecture
```mermaid
flowchart LR
  A1[Claude Code terminal] --> L[BAND interaction layer]
  A2[Codex SDK agent] --> L
  A3[Personal assistant on Mac] --> L
  L --> REG[Registry and agent cards]
  L --> ROOM[Conversational rooms ordered persisted]
  L --> GOV[Identity consent observability]
  H[Human owner] --> ROOM
```

## Evidence
- Recorded demos only; no reliability or scale metrics.

## Lessons
- Agent interop needs transport, state and consent semantics above raw protocols.

## Quotes
- "MCP means stateless calls." ([6:16](https://youtu.be/toq-jyGLZDk?t=376))

## Q&A
None in captions.

## Our analysis: layered context for Mahdi
- Software factories: complements Town's privacy-centric A2A view with an infrastructure-centric one.
- Reliable AI: bilateral consent and owner visibility are concrete governance primitives; claims about MCP/A2A limits are a vendor's framing.

## Key concepts
[[Agent-to-agent]] · [[Loop engineering]] · [[Single agent bottleneck]] · [[Agent registry]] · [[Runtime binding]] · [[Bilateral consent]]

## Open questions
- How does ordering/persistence behave across failures in practice?

## References
- Talk: https://www.youtube.com/watch?v=toq-jyGLZDk
