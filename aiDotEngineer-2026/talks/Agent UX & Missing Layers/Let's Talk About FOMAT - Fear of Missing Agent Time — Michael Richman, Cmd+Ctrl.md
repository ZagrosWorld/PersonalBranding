---
title: "Let's Talk About FOMAT: Fear of Missing Agent Time"
speaker: ["Michael Richman"]
company: Cmd+Ctrl
date: 2026-05-24
url: https://www.youtube.com/watch?v=W-SX_srBa3Y
batch: "Agent UX & Missing Layers"
format: talk with recorded demos (~16 min, no Q&A)
tags: [agent-ux, mobile, notifications, session-management, control-plane, agent-orchestration, developer-experience]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent UX & Missing Layers]]

# Let's Talk About FOMAT: Fear of Missing Agent Time — Michael Richman (Cmd+Ctrl)

Captioned "My name is Michael Richmond" ([0:16](https://youtu.be/W-SX_srBa3Y?t=16)); metadata spells Richman and lists company Cmd+Ctrl — in the captions he says he leads teams "at Bitly" ([0:18](https://youtu.be/W-SX_srBa3Y?t=18)), co-leads its AI coding tools strategy, and "co-wrote the Bitly MCP server" ([2:37](https://youtu.be/W-SX_srBa3Y?t=157)); "Command and Control" is his own tool (its corporate status not stated in captions). Caption issues: "Simon Wilson" ([14:56](https://youtu.be/W-SX_srBa3Y?t=896)) likely = Simon Willison; "Cloud Code" = Claude Code. **Coverage:** all 392 available caption segments (0:07–16:09) read; no caption-free stretches ≥10 s; demos were pre-recorded videos (visuals not seen).

## TL;DR
- FOMAT: having an idea "out on a walk" ([0:40](https://youtu.be/W-SX_srBa3Y?t=40)) with no way to task your agent; returning to find it stopped "after 2 minutes" ([1:05](https://youtu.be/W-SX_srBa3Y?t=65)) to ask a question. Reality is "babysitting" ([1:25](https://youtu.be/W-SX_srBa3Y?t=85)). Tasks of "5 minutes or 45" ([1:37](https://youtu.be/W-SX_srBa3Y?t=97)) are manageable; at "5 hours" or 5 days ([1:58](https://youtu.be/W-SX_srBa3Y?t=118)) you need to know when it needs you.
- Context: road "being paved" as we drive ([3:03](https://youtu.be/W-SX_srBa3Y?t=183)); Anthropic "remote control" and teleport ([3:24](https://youtu.be/W-SX_srBa3Y?t=204)); Cursor shipped something "2 days ago" ([3:29](https://youtu.be/W-SX_srBa3Y?t=209)). He can't track more than "two or three sessions at a time" ([4:14](https://youtu.be/W-SX_srBa3Y?t=254)).
- Command and Control: iPhone/Android/web app (even "your watch", [5:06](https://youtu.be/W-SX_srBa3Y?t=306)) to monitor, interact with and launch sessions across Claude Code, Codex, Gemini, Cursor, Copilot. Nod to "Agent Craft" ([5:21](https://youtu.be/W-SX_srBa3Y?t=321)).
- Demos (recorded): session started in terminal visible in app ("27 seconds ago", [6:05](https://youtu.be/W-SX_srBa3Y?t=365)); subscribe and get a "push notification" on completion ([6:41](https://youtu.be/W-SX_srBa3Y?t=401)); start a new session from the app and resume in CLI; he issues prompts "from bed" ([8:57](https://youtu.be/W-SX_srBa3Y?t=537)). Session sections: notifications, "on my radar" ([10:02](https://youtu.be/W-SX_srBa3Y?t=602)), recent 24 h, rest — "thousands of sessions" ([10:19](https://youtu.be/W-SX_srBa3Y?t=619)); overview dashboard with "stand-up summary" ([10:38](https://youtu.be/W-SX_srBa3Y?t=638)).
- Architecture: per-agent "daemon" ([11:40](https://youtu.be/W-SX_srBa3Y?t=700)) watches lifecycle (blocked, needs help) → control plane aggregating dev machine and cloud VMs → API/UI. A "single pane of glass" ([12:19](https://youtu.be/W-SX_srBa3Y?t=739)); "the daemon layer is open" source ([12:49](https://youtu.be/W-SX_srBa3Y?t=769)).
- Broader: new flow is "agent choreography" ([14:10](https://youtu.be/W-SX_srBa3Y?t=850)). Always-available agents highlight "time away" ([14:49](https://youtu.be/W-SX_srBa3Y?t=889)) — cites Matt Pocock ([14:52](https://youtu.be/W-SX_srBa3Y?t=892)) and the Simon Willison interview on Lenny's podcast ([14:56](https://youtu.be/W-SX_srBa3Y?t=896)); breaks produce "our best ideas" ([15:19](https://youtu.be/W-SX_srBa3Y?t=919)).

## Architecture
```mermaid
flowchart LR
  A1[Claude Code on Mac] --> D1[CnC daemon]
  A2[Codex CLI on cloud VM] --> D2[CnC daemon]
  D1 --> CP[Control plane]
  D2 --> CP
  CP --> API[API layer]
  API --> UI[Mobile, web, watch UI]
  UI -->|push notifications, new sessions| CP
```

## Evidence
- Personal tool demos; no usage metrics.

## Lessons
- Agent idleness waiting on humans is a real cost; notifications and session triage are UX layers.

## Quotes
- "single pane of glass" ([12:19](https://youtu.be/W-SX_srBa3Y?t=739))
- "agent choreography" ([14:10](https://youtu.be/W-SX_srBa3Y?t=850))

## Q&A
None.

## Our analysis: layered context for Mahdi
- Software factories: blocked-state notification is the human interface of the control plane (compare Paperclip's liveness model in this batch).
- Wellbeing angle: designing for breaks is a rare, useful framing.

## Key concepts
[[Agent UX]] · [[Agent notifications]] · [[Session management]] · [[Control plane]] · [[Agent choreography]] · [[Remote agent control]]

## Open questions
- Security model for remote session control is not described in captions.

## References
- Talk: https://www.youtube.com/watch?v=W-SX_srBa3Y
