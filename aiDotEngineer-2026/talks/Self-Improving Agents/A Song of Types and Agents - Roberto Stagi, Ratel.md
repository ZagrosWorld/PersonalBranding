---
title: "A Song of Types and Agents"
speaker: ["Roberto Stagi"]
company: Ratel
date: 2026-07-12
url: https://www.youtube.com/watch?v=UlFB6efYN5Q
batch: "Self-Improving Agents"
format: talk (~14 min, slides, no demo, no Q&A)
tags: [typescript, python, language-choice, coding-agents, npm, zod, ai-sdk, application-layer]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Self-Improving Agents]]

# A Song of Types and Agents — Roberto Stagi (Ratel)

**Identity:**
- Self-stated: "Roberto", "the CTO and co-founder of Reto", a context layer for AI agents ([2:07](https://youtu.be/UlFB6efYN5Q?t=127)). The company name is captioned "Reto" (Ratel in the metadata).
- He's also an "EU ambassador" for an AI builders community, captioned "AI's Pratic" ([2:12](https://youtu.be/UlFB6efYN5Q?t=132)).
- The surname is from the metadata.

**Caption problems,** flagged and not corrected:
- "Lava Cloud Code" ([5:56](https://youtu.be/UlFB6efYN5Q?t=356)) is likely Claude Code.
- "Versatile AI SDK" means the Vercel AI SDK.
- "GitHub actually claim claimed the ladder" is garbled; the meaning is that Python topped GitHub in 2024.

**Batch fit:** this is a language-choice talk, not about self-improvement.

**Claims we did not verify:** the GitHub ranking claims, "last December Anthropic acquired" Bun ([7:01](https://youtu.be/UlFB6efYN5Q?t=421)), and the AI SDK download figures.

**Coverage:** all 323 available caption segments (0:02–14:13) were read. There are no caption-free stretches of 10 s or more. Charts are on slides only.

## TL;DR
- **Framing:** "this song of types and agents" ([0:08](https://youtu.be/UlFB6efYN5Q?t=8)), a Game-of-Thrones-style fight for the AI "throne".
- **History:**
  - Python dominated AI. After "2022 ChatGPT" ([0:51](https://youtu.be/UlFB6efYN5Q?t=51)), AI grew beyond research, and per GitHub's report Python became the top language in 2024.
  - **The shift:** AI moved up the stack. It "stopped being something that you train" ([2:57](https://youtu.be/UlFB6efYN5Q?t=177)) and became something you ship. The application layer has long been TypeScript's.
  - Python still owns training, research and GPU serving.
  - "in August 2025" ([4:31](https://youtu.be/UlFB6efYN5Q?t=271)) TypeScript passed Python on GitHub, with the same reason given in both years: AI. GitHub was adding one new developer "every second" ([5:15](https://youtu.be/UlFB6efYN5Q?t=315)).
- **Cause:** coding agents (Claude Code, Cursor, Codex) became the default way to build, and they default to TypeScript. Every app now wants AI built in. He cites Anthropic acquiring Bun ([7:01](https://youtu.be/UlFB6efYN5Q?t=421)).
- **Why build agents in TypeScript:**
  1. Coding agents will keep improving at TypeScript because the training data grows.
  2. npm is "the richest package manager out there" ([8:36](https://youtu.be/UlFB6efYN5Q?t=516)).
  3. One language and codebase. Python means "two services" ([9:34](https://youtu.be/UlFB6efYN5Q?t=574)), e.g. FastAPI/Pydantic AI plus React, with a contract to keep in sync.
  4. One consistent type system through "Zod as a single schema" ([10:33](https://youtu.be/UlFB6efYN5Q?t=633)): "One type, checked and went" ([10:48](https://youtu.be/UlFB6efYN5Q?t=648)).
  5. Ecosystem growth: the AI SDK went "from 1.6 million to 15.1 million" weekly downloads in a year ([11:10](https://youtu.be/UlFB6efYN5Q?t=670)), "between 9" and 10x ([11:14](https://youtu.be/UlFB6efYN5Q?t=674)).
- **Prediction:** Jeff Atwood's law ([12:12](https://youtu.be/UlFB6efYN5Q?t=732)), extended: anything will "eventually be written in TypeScript" ([12:30](https://youtu.be/UlFB6efYN5Q?t=750)). Models stay on "pip" ([13:08](https://youtu.be/UlFB6efYN5Q?t=788)), and agents ship on npm.
- **Recommendation:** "keep training in Python" ([13:35](https://youtu.be/UlFB6efYN5Q?t=815)) but build agents and apps in TypeScript, or "fall behind" ([13:51](https://youtu.be/UlFB6efYN5Q?t=831)).

## Architecture
```mermaid
flowchart LR
  PY[Python: training, research, GPU serving] --> M[Model API]
  M --> TS[TypeScript agent loop and tools]
  TS --> BE[TypeScript backend]
  TS --> UI[TypeScript UI]
  Z[Zod schema shared] --- TS
  Z --- BE
  Z --- UI
```

## Evidence
- The talk is opinion plus cited GitHub and npm statistics. There's no benchmark showing coding agents are better at TypeScript.

## Lessons
- A single-language stack with shared schemas cuts contract drift.

## Quotes
- "keep training in Python." ([13:35](https://youtu.be/UlFB6efYN5Q?t=815))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Beginner:** use Python to make AI models and TypeScript to build apps around them.
- **Critical:** coding agents default to TypeScript is asserted, not measured.
- **Software factories:** a shared typed schema across the agent, backend and UI is a real reliability lever.

## Key concepts
[[TypeScript for agents]] · [[Zod]] · [[Vercel AI SDK]] · [[npm ecosystem]] · [[Coding agents]] · [[Language choice]]

## Open questions
- Is there data on coding-agent accuracy by language?

## References
- Talk: https://www.youtube.com/watch?v=UlFB6efYN5Q
