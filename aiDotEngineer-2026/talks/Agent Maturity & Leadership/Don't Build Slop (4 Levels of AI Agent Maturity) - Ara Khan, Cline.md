---
title: "Don't Build Slop (4 Levels of AI Agent Maturity)"
speaker: ["Ara Khan"]
company: Cline
date: 2026-05-19
url: https://www.youtube.com/watch?v=yUmS-F9IX90
batch: "Agent Maturity & Leadership"
format: talk (~17 min) plus ~1.5 min audience Q&A
tags: [agent-maturity, state-machines, prompt-minimalism, kanban, cloud-agents, frameworks, reasoning-traces]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Maturity & Leadership]]

# Don't Build Slop (4 Levels of AI Agent Maturity) — Ara Khan (Cline)

Speaker does not state his name in captions; name/company per metadata. Caption issues: "client" ([3:11](https://youtu.be/yUmS-F9IX90?t=191), [7:03](https://youtu.be/yUmS-F9IX90?t=423)) = Cline; "Clock Code" ([12:52](https://youtu.be/yUmS-F9IX90?t=772)) = Claude Code; "slob" ([8:43](https://youtu.be/yUmS-F9IX90?t=523)) = slop; "Can Man" = Kanban; "Gemini 1.5 1 Pro" ([10:02](https://youtu.be/yUmS-F9IX90?t=602)) as captioned (likely a newer Gemini, unverified); "formal" ≈ FOMO. Claims such as the Codex prompt size ratio ([6:34](https://youtu.be/yUmS-F9IX90?t=394)) are his, unverified. **Coverage:** all 566 available caption segments (0:14–18:30) read; no caption-free stretches ≥10 s. Slides/screen not seen.

## TL;DR
- A "mass psychosis" ([0:45](https://youtu.be/yUmS-F9IX90?t=45)): should you run "15 agents" ([1:03](https://youtu.be/yUmS-F9IX90?t=63)) or read every line? Factory, Codex and Cursor UIs look alike ([2:01](https://youtu.be/yUmS-F9IX90?t=121)). Slow down.
- Four levels: (1) framework, (2) build your own as a "state machine" ([2:38](https://youtu.be/yUmS-F9IX90?t=158)), (3) "Kanban" UX ([2:41](https://youtu.be/yUmS-F9IX90?t=161)), (4) ship to cloud.
- Level 1: frameworks like "LangChain, LangGraph" ([3:06](https://youtu.be/yUmS-F9IX90?t=186)) to find "PMF" ([3:21](https://youtu.be/yUmS-F9IX90?t=201)) — something working in "half" an hour ([3:38](https://youtu.be/yUmS-F9IX90?t=218)); they lack customizability for production ("a lot of those people are wrong", [4:10](https://youtu.be/yUmS-F9IX90?t=250)).
- Level 2 rules: (1) every agent is a "state machine" ([4:40](https://youtu.be/yUmS-F9IX90?t=280)) — "a while loop with a few conditions" ([4:53](https://youtu.be/yUmS-F9IX90?t=293)); (2) everything you add risks "making it worse" ([5:58](https://youtu.be/yUmS-F9IX90?t=358)) — e.g. Codex's GPT-5.3 prompt "1/3 of the" GPT-5 size ([6:34](https://youtu.be/yUmS-F9IX90?t=394)); Cline rewritten "at least seven times from scratch" ([7:12](https://youtu.be/yUmS-F9IX90?t=432)); (3) make the agent part of a "pseudo RL pipeline" ([7:24](https://youtu.be/yUmS-F9IX90?t=444)) — a CLI, "agents.md" ([8:11](https://youtu.be/yUmS-F9IX90?t=491)), CI so other coding agents can build/test it; (4) don't build "slob" (slop, [8:43](https://youtu.be/yUmS-F9IX90?t=523)) — humans own "architecture" ([9:25](https://youtu.be/yUmS-F9IX90?t=565)); (5) frontier labs "lock you down" ([9:45](https://youtu.be/yUmS-F9IX90?t=585)) — "reasoning traces" ([10:07](https://youtu.be/yUmS-F9IX90?t=607)) must be passed back in exact format or performance silently degrades; "Open Router" isn't enough ([10:48](https://youtu.be/yUmS-F9IX90?t=648)).
- Level 3: his "March 26th" tweet ([11:22](https://youtu.be/yUmS-F9IX90?t=682)) for Kanban: you're "inference bound" ([11:47](https://youtu.be/yUmS-F9IX90?t=707)) so run several isolated agents; you become "an engineering" manager ([12:25](https://youtu.be/yUmS-F9IX90?t=745)); Claude Code shipped similar "10 hours ago" ([12:52](https://youtu.be/yUmS-F9IX90?t=772)).
- Level 4: cloud agents — parallel machines, no local dependencies; for "8,000 people" orgs ([13:36](https://youtu.be/yUmS-F9IX90?t=816)); long tasks with manual click-through QA "50 to 60 minutes" ([15:01](https://youtu.be/yUmS-F9IX90?t=901)); "pull down the PR" ([15:29](https://youtu.be/yUmS-F9IX90?t=929)). Future: Kanban UX, cloud compute.

## Q&A (from captions)
1. "How do you do planning inside of a Can Man" ([17:16](https://youtu.be/yUmS-F9IX90?t=1036))? Each card opens the task trace (Codex CLI); converse until it can go alone, then step away.
2. Does it transition when it needs review ([18:08](https://youtu.be/yUmS-F9IX90?t=1088))? Yes — in progress → "review" when input needed ([18:23](https://youtu.be/yUmS-F9IX90?t=1103)).

## Architecture
```mermaid
flowchart LR
  L1[Level 1 framework prototype] --> L2[Level 2 own state machine loop]
  L2 --> CLI[CLI and CI for agent self testing]
  L2 --> L3[Level 3 Kanban board many isolated agents]
  L3 --> L4[Level 4 cloud agents parallel machines]
  L4 --> PR[Pull request back to human]
```

## Evidence
- Opinion and anecdotes; no metrics.

## Lessons
- Keep prompts minimal, model agents as explicit state machines, make agents testable by other agents.

## Quotes
- "a while loop with a few conditions" ([4:53](https://youtu.be/yUmS-F9IX90?t=293))

## Our analysis: layered context for Mahdi
- Software factories: maturity ladder maps well to a factory adoption roadmap; Kanban-as-manager-console matches the batch's leadership theme.
- Reliable AI: silent degradation from mis-sent reasoning traces is a subtle reliability risk worth noting.

## Key concepts
[[Agent maturity levels]] · [[Agents as state machines]] · [[Prompt minimalism]] · [[Kanban for agents]] · [[Cloud agents]] · [[Reasoning trace passthrough]]

## Open questions
- How does one detect silent reasoning-trace degradation?

## References
- Talk: https://www.youtube.com/watch?v=yUmS-F9IX90
