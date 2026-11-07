---
title: "I Built a Personal AI Agent on a Raspberry Pi"
speaker: ["Jeremy Adams"]
company: Neo4j
date: 2026-10-03
url: https://www.youtube.com/watch?v=oUZEt4EiPbk
batch: "Personal Agents & Agent Consistency"
format: talk (~20 min) with live hardware and graph demos, no Q&A in captions
tags: [personal-agents, raspberry-pi, nanoclaw, graph-memory, neo4j, edge, offline-mode, pole-o]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Personal Agents & Agent Consistency]]

# I Built a Personal AI Agent on a Raspberry Pi — Jeremy Adams (Neo4j)

Self-identified as Jeremy Adams from Neo4j. Caption issues: Neo Forj/Neoforj = Neo4j; "poll plus O"/"pole plus o" ([11:08](https://youtu.be/oUZEt4EiPbk?t=668)) = POLE+O; "cloud agent SDK"/"cloud code" = Claude Agent SDK/Claude Code; "reaxes" ([15:45](https://youtu.be/oUZEt4EiPbk?t=945)) = regexes; "cipher" = Cypher; "Horus Gump"/"Robert Zmechus" = Forrest Gump/Robert Zemeckis; "MCPU server" = MCP server. Vendor-affiliated side project. **Coverage:** all 503 available caption segments (0:12–20:07) read; caption-free 19:51–20:07 (closing music), cause unknown, audio not checked. Screen and device not seen. Audience show-of-hands only; no Q&A captioned.

## TL;DR
- Asks the room about OpenClaw/"Hermes" agents ([0:42](https://youtu.be/oUZEt4EiPbk?t=42)), edge devices, graphs, agent memory. Live-assembles a wearable: mic, HDMI capture, battery, a "Raspberry Pi 4B" ([4:53](https://youtu.be/oUZEt4EiPbk?t=293)) switched to "64-bit" ARM OS ([5:05](https://youtu.be/oUZEt4EiPbk?t=305)), running "nano claw" ([5:52](https://youtu.be/oUZEt4EiPbk?t=352)) plus Docker and a local Neo4j.
- "small claws" motivation: conservative ex-"cisadmin" (as captioned)/DevOps ([6:22](https://youtu.be/oUZEt4EiPbk?t=382)), didn't want an agent on his laptop; wanted cheap, open, hackable, understandable. A "Craigslist" Mac Mini with OpenClaw pre-installed was "a red flag" ([6:42](https://youtu.be/oUZEt4EiPbk?t=402)–[6:48](https://youtu.be/oUZEt4EiPbk?t=408)) and no longer "600" ([6:53](https://youtu.be/oUZEt4EiPbk?t=413)). Reused a pandemic-era Pi from a sink "dishes" weight project ([7:09](https://youtu.be/oUZEt4EiPbk?t=429)).
- NanoClaw chosen: about "15 source files" ([8:13](https://youtu.be/oUZEt4EiPbk?t=493)), agents in "Docker containers" ([8:18](https://youtu.be/oUZEt4EiPbk?t=498)), Claude Agent SDK, encourages modification. Channel: "WhatsApp" ([8:50](https://youtu.be/oUZEt4EiPbk?t=530)). "There's no inference" on the Pi ([9:19](https://youtu.be/oUZEt4EiPbk?t=559)) — LLM in the cloud.
- Graph 101 (Tom Hanks / movie, [9:56](https://youtu.be/oUZEt4EiPbk?t=596)); asked via WhatsApp "what movies Tom Hanks acted in" through an "MCP server" to Neo4j ([10:14](https://youtu.be/oUZEt4EiPbk?t=614)–[10:17](https://youtu.be/oUZEt4EiPbk?t=617)); first reply reported broken auth. Found WhatsApp worked on an "airplane" without paid Wi-Fi ([10:49](https://youtu.be/oUZEt4EiPbk?t=649)).
- Memory: POLE+O (person, object, location, event, organization), from "European policing" string diagrams ([11:19](https://youtu.be/oUZEt4EiPbk?t=679)); the agent built a skill with a persistent "mount point" ([11:36](https://youtu.be/oUZEt4EiPbk?t=696)). Graph shows e.g. visiting the "snowflake" office in Menlo Park ([13:06](https://youtu.be/oUZEt4EiPbk?t=786)).
- Hardware: inspired by "bird" song recording ([13:36](https://youtu.be/oUZEt4EiPbk?t=816)); added USB mic and a hand-made "button" ([14:09](https://youtu.be/oUZEt4EiPbk?t=849)) to trigger voice-to-text. Plan: go "booth to booth" ([15:00](https://youtu.be/oUZEt4EiPbk?t=900)) recording booth messaging; exhibitor data model; "offline mode" ([15:35](https://youtu.be/oUZEt4EiPbk?t=935)) with local Neo4j and regexes to parse booth numbers. Later uploaded and enriched in the cloud; derived theme nodes e.g. "Evaluation and observability" ([17:52](https://youtu.be/oUZEt4EiPbk?t=1072)).
- Upgrade: loaded all WhatsApp history into Neo4j's "agent memory service" ([18:45](https://youtu.be/oUZEt4EiPbk?t=1125)), distilled people/locations/concepts, exposed via MCP. Plug for "Graph Academy" ([19:39](https://youtu.be/oUZEt4EiPbk?t=1179)).

## Architecture
```mermaid
flowchart LR
  PH[iPhone or MacBook WhatsApp] --> NC[NanoClaw on Raspberry Pi in Docker]
  MIC[USB mic and button] --> NC
  NC --> LLM[Claude Agent SDK in cloud]
  NC --> LN[Local Neo4j offline mode]
  NC -->|MCP| CN[Neo4j Aura cloud memory POLE plus O]
  LN -->|later upload and enrich| CN
  CN --> TH[Theme nodes]
```

## Evidence
- Live demo; anecdotal. No metrics on memory quality.

## Lessons
- Small, readable agent runtimes in containers trade features for understanding; offline fallbacks with deterministic parsing.

## Quotes
- "That's a red flag." ([6:48](https://youtu.be/oUZEt4EiPbk?t=408))

## Q&A
None in captions (audience show-of-hands only).

## Our analysis: layered context for Mahdi
- Librarian lens: POLE+O is a controlled entity model; theme nodes from booth notes are subject indexing.
- Reliable AI: deliberate minimalism and containerization as a trust strategy.

## Key concepts
[[NanoClaw]] · [[Graph memory]] · [[POLE+O]] · [[Edge agents]] · [[Offline mode]] · [[Neo4j]] · [[MCP]]

## Open questions
- How are entity duplicates resolved in the memory graph?

## References
- Talk: https://www.youtube.com/watch?v=oUZEt4EiPbk
