---
title: "The Spatial Harness: Bringing Agents to the Canvas"
speaker: ["Max Drake"]
company: tldraw
date: 2026-09-10
url: https://www.youtube.com/watch?v=XWcXwnysmpY
batch: "Claude Agent SDK & Production Agents"
format: "talk with live demos (~19 min, no Q&A)"
tags: [canvas, spatial-ui, multi-agent, multiplayer, tldraw, code-mode, task-graphs]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Claude Agent SDK & Production Agents]]

# The Spatial Harness: Bringing Agents to the Canvas — Max Drake (tldraw)

Captions say "my name is Max Reich" ([0:55](https://youtu.be/XWcXwnysmpY?t=55)); metadata says Max Drake. Treat the surname as uncertain. Captions render tldraw as Teal Draw, TLA, Traw or TLR. He is a product engineer working on agents on the canvas. **Coverage:** all 526 available caption segments read (0:01–18:49). Caption-free stretches: 0:01–0:13 and 18:31–18:49 (music in the surrounding captions); cause unknown, not audio-checked. No Q&A. The opening demo had not finished by the end ([15:23](https://youtu.be/XWcXwnysmpY?t=923)).

## TL;DR
- Opening task: find a Notion doc his colleague "Spencer" emailed ([0:33](https://youtu.be/XWcXwnysmpY?t=33)) and build it in the tldraw desktop app.
- He has worked on canvas agents since "before chat" GPT ([1:10](https://youtu.be/XWcXwnysmpY?t=70)). tldraw is a London company ([2:01](https://youtu.be/XWcXwnysmpY?t=121)) whose infinite-canvas SDK powers others, e.g. "Replet" (Replit) ([2:28](https://youtu.be/XWcXwnysmpY?t=148)). It has "multiplayer" built in ([3:47](https://youtu.be/XWcXwnysmpY?t=227)).
- Coding agents work because the medium is "text in, text out" ([4:39](https://youtu.be/XWcXwnysmpY?t=279)). Agents are bad at "2D space" ([4:56](https://youtu.be/XWcXwnysmpY?t=296)).
- Progression:
  1. "teach": a single-shot prompt over screenshot plus JSON, e.g. make the mouse blow out the "candle" ([5:28](https://youtu.be/XWcXwnysmpY?t=328)).
  2. The agent "starter kit" ([6:50](https://youtu.be/XWcXwnysmpY?t=410)), "MIT" licensed ([6:57](https://youtu.be/XWcXwnysmpY?t=417)): an agentic loop with "to-dos" ([7:40](https://youtu.be/XWcXwnysmpY?t=460)) and viewport moves.
  3. "fairies" ([8:15](https://youtu.be/XWcXwnysmpY?t=495)): multiplayer multi-agent work (try it with a "Gmail signup" [8:41](https://youtu.be/XWcXwnysmpY?t=521)). Visual identity matters so you know "which one is which" ([9:10](https://youtu.be/XWcXwnysmpY?t=550)). Demo: a "board meeting" memo ([10:05](https://youtu.be/XWcXwnysmpY?t=605)) via an "orchestrator" fairy ([11:03](https://youtu.be/XWcXwnysmpY?t=663)) assigning tasks.
  4. Fairies are "trapped" in the canvas ([11:52](https://youtu.be/XWcXwnysmpY?t=712)), which motivated the hackathon "tech tree" app ([13:14](https://youtu.be/XWcXwnysmpY?t=794)): the launch-time "dependency graph" ([12:27](https://youtu.be/XWcXwnysmpY?t=747)) where each task node is a coding agent. He merges a PR unread ("just going to merge this" [14:01](https://youtu.be/XWcXwnysmpY?t=841)). Comparable to Conductor and OpenAI "symfony" ([14:47](https://youtu.be/XWcXwnysmpY?t=887)).
  5. The tldraw desktop app exposes the editor to any agent writing JavaScript, i.e. "code mode" ([15:59](https://youtu.be/XWcXwnysmpY?t=959)). A colleague's experiments: tldraw as a desktop window manager, and "Pong" ([16:55](https://youtu.be/XWcXwnysmpY?t=1015)) with windows.
- Thesis: the canvas as a shared place to collaborate with agents.

## Architecture
```mermaid
flowchart LR
  AG[Claude Code or other agent] --> SRV[Desktop app server]
  SRV --> ED[tldraw editor instance JS]
  ED --> CAN[Multiplayer canvas]
  CAN --> HUM[Humans cursors selections]
  CAN --> FA[Fairy agents orchestrator workers]
  TT[Tech tree task graph] --> CA[Coding agents per node]
  CA --> PR[Pull requests]
```

## Evidence
- Live demos; some were slow and the final one was incomplete at the end. No metrics.

## Lessons
- Spatial state can replace reading chat logs for supervising many agents. Make agents visually distinguishable.

## Quotes
- "text in, text out" ([4:39](https://youtu.be/XWcXwnysmpY?t=279))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Software factories:** a dependency graph as the control surface for agents is a concrete factory UI. Note the reliability tension: he merges an agent PR without review on stage.
- **Library angle:** spatial knowledge maps as a shared agent-human workspace.

## Key concepts (prospective pages)
[[Spatial harness]] · [[Canvas agents]] · [[Code mode]] · [[Task dependency graph]] · [[Agent visual identity]] · [[Multiplayer agents]]

## Open questions
- How are conflicts handled when humans and agents edit the same shapes?

## References
- Talk: https://www.youtube.com/watch?v=XWcXwnysmpY
