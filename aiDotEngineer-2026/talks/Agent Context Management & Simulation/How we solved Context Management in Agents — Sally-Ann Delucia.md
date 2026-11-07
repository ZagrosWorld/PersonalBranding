---
title: "How we solved Context Management in Agents"
speaker: ["Sally-Ann Delucia"]
company: "Arize (per captions; not in metadata title)"
date: 2026-05-10
url: https://www.youtube.com/watch?v=esY99nYXxR4
batch: "Agent Context Management & Simulation"
format: "talk (~16 min, slides, one Q&A question)"
tags: [context-management, truncation, memory, subagents, long-session-evals, arize-alex]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Context Management & Simulation]]

# How we solved Context Management in Agents — Sally-Ann Delucia (Arize)

Metadata gives the name. Captions say "I'm Sally Ann" ([0:34](https://youtu.be/esY99nYXxR4?t=34)), "head of product at Arize" ([0:36](https://youtu.be/esY99nYXxR4?t=36)). The company comes from the captions only; captions spell it "a rise". Related: the batch 15 Arize talk by Fuad Ali about the same agent, Alex. **Coverage:** all 536 available caption segments read (0:07–16:14). Caption-free stretch: 15:58–16:14 (applause and music in the surrounding captions); cause unknown, not audio-checked.

## TL;DR
- Alex, built over "close to a year" ([0:23](https://youtu.be/esY99nYXxR4?t=23)), is an AI harness with "40-plus" skills ([1:13](https://youtu.be/esY99nYXxR4?t=73)). Context engineering over prompt engineering (citing "Karpathy" [1:52](https://youtu.be/esY99nYXxR4?t=112)). The goal: let agents "remember what it needs" and forget the rest ([2:17](https://youtu.be/esY99nYXxR4?t=137)), choosing "strategically what the model sees" ([2:35](https://youtu.be/esY99nYXxR4?t=155)).
- Trace data makes context "multiply" ([3:22](https://youtu.be/esY99nYXxR4?t=202)). Context is "a product and a UX problem" ([3:42](https://youtu.be/esY99nYXxR4?t=222)).
- The "vicious loop" ([1:34](https://youtu.be/esY99nYXxR4?t=94)): they "built Alex using Alex" ([4:17](https://youtu.be/esY99nYXxR4?t=257)). Spans grew, it hit limits, it failed, more data was added.
- Attempts:
  1. Naive truncation to the first "100 characters" ([5:32](https://youtu.be/esY99nYXxR4?t=332)). "Follow-ups looked like new" conversations ([5:45](https://youtu.be/esY99nYXxR4?t=345)); over-"truncation had broke the reasoning" ([6:10](https://youtu.be/esY99nYXxR4?t=370)).
  2. LLM summarization was too "inconsistent" ([6:29](https://youtu.be/esY99nYXxR4?t=389)). She was most surprised that "summarization didn't work" ([11:07](https://youtu.be/esY99nYXxR4?t=667)).
  3. Smart truncation plus memory (in use today):
     - Keep head 100 and "100 off of the tail" ([6:57](https://youtu.be/esY99nYXxR4?t=417)); store the middle in a memory store Alex can fetch from.
     - Dedupe; keep the latest tool result; never reset the system prompt.
     - Not touched in "a few months" ([7:35](https://youtu.be/esY99nYXxR4?t=455)).
- Users don't "restart" chats ([8:06](https://youtu.be/esY99nYXxR4?t=486)), so failures appear late. Long-session evals load "10 turns" and test the "11th" ([9:00](https://youtu.be/esY99nYXxR4?t=540), [9:01](https://youtu.be/esY99nYXxR4?t=541)).
- "sub-agents" ([10:01](https://youtu.be/esY99nYXxR4?t=601)) hold heavy search data; the main conversation stays light. Called a "game-changer" ([10:50](https://youtu.be/esY99nYXxR4?t=650)).
- Still unsolved:
  - Huge inputs hit "provider limits" ([11:25](https://youtu.be/esY99nYXxR4?t=685)).
  - Sessions grew from under 10 turns to "20" plus ([12:13](https://youtu.be/esY99nYXxR4?t=733)). No "long-term memory" yet ([12:32](https://youtu.be/esY99nYXxR4?t=752)); it is in progress.
  - Selection is a "heuristic" ([12:59](https://youtu.be/esY99nYXxR4?t=779)), with no principled "context budget" ([13:10](https://youtu.be/esY99nYXxR4?t=790)).
  - They found Claude Code's leaked code ("quad code code" [13:27](https://youtu.be/esY99nYXxR4?t=807)) used a similar strategy.
- "agents don't fail because" of prompts but of context ([14:12](https://youtu.be/esY99nYXxR4?t=852)).

## Q&A
- On prompt-"cash" (cache) invalidation, raised about the "Claude Code Lee" (leak) ([15:08](https://youtu.be/esY99nYXxR4?t=908), [15:12](https://youtu.be/esY99nYXxR4?t=912)): not a focus yet. The middle is stored in a database with "IDs" ([15:24](https://youtu.be/esY99nYXxR4?t=924)), and a tool previews it.

## Architecture
```mermaid
flowchart LR
  U[User] --> MA[Main agent light context]
  MA --> TR[Smart truncation head 100 tail 100]
  TR --> MEM[Memory store middle by ID]
  MEM --> MA
  MA --> SA[Search subagent heavy trace data]
  SA --> MA
  EV[Long session evals 10 turns test 11th] --> MA
```

## Evidence
- Product experience. No metrics are given for the success of truncation plus memory.

## Lessons
- Test long sessions explicitly. Make dropped context retrievable rather than lost. Offload data-heavy work to sub-agents.

## Quotes
- "we built Alex using Alex" ([4:17](https://youtu.be/esY99nYXxR4?t=257))

## Our analysis: layered context for Mahdi
- **Reliable AI:** an honest list of what is still unsolved. It contrasts with Fuad Ali's batch 15 account (one memory file per user, capped at 8,000 characters), which suggests the long-term memory work she mentions later shipped. That is unverified; the dates differ (May vs later).
- **Library angle:** head-and-tail plus an ID-addressable archive is like an abstract plus a retrievable full text.

## Key concepts (prospective pages)
[[Context engineering]] · [[Smart truncation]] · [[Long-session evals]] · [[Retrievable context memory]] · [[Context-isolating subagents]]

## Open questions
- What eval metrics showed smart truncation beating summarization?

## References
- Talk: https://www.youtube.com/watch?v=esY99nYXxR4
