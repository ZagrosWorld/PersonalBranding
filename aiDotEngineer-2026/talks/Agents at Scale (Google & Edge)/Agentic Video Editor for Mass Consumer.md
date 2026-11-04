---
title: "Building an Agentic Video Editor for Mass Consumer"
speaker: Ekaterina Deyneka
company: Reelful
date: 2026-08-18
url: https://www.youtube.com/watch?v=pPj_tjlvYjA
batch: "Agents at Scale (Google & Edge)"
format: lightning talk (~10 min)
tags: [video, remotion, sandbox, consumer-ux, verification, templates]
transcript: transcribeyoutube.com (280 segments)
---
Up: [[Agents at Scale (Google & Edge)]]

# Agentic Video Editor for Mass Consumer — Ekaterina Deyneka (Reelful)

## TL;DR
Reelful edits **real, messy footage** into social-ready clips. The flow has five stages:
1. **Understand** the media and transcribe it.
2. **Creative plan**, which the user approves.
3. A **sandbox** VM where "an agent with tools and skills" writes a **Remotion** composition. Remotion is "videos as code, as React code".
4. A **verification layer** that checks the composition renders and loops on errors.
5. **Render**, then hand the result to a built-in manual editor.

The key idea is to treat video as code, because "agents are really good at writing code". For mass consumers, the product is **mobile-first**, uses **directional templates** so no prompt is needed, and has an editor for small fixes.

## The problem
- People record a lot and post very little. Editing is "tedious", "largely still manual" and feels like "an art".
- Editing real footage is harder than generating from nothing: "if the agent has a blank blank canvas, it can do whatever they can. But in the editing case, the agent has to figure out which moments are the best. Uh what to omit" ([4:38](https://youtu.be/pPj_tjlvYjA?t=278)).
- Consumers don't want to know about the infrastructure, and prompting a video is hard.

## Solution architecture
```mermaid
flowchart LR
  M[Photos + videos + prompt<br/>or directional template] --> U[Media understanding<br/>+ transcription]
  U --> CP[Creative plan] -->|user approves / edits / regenerates| SB
  subgraph SB[Sandbox VM]
    AG[Agent + skills<br/>cut rules · font pairs · B-roll] --> SUB[Subprocesses<br/>music · voiceover · SFX · image animation]
    AG --> RC[Remotion composition<br/>React code]
    SUB --> RC
    RC --> V{Verification layer}
    V -- errors --> AG
  end
  V -- ok --> R[Render] --> E[Built-in editor<br/>trim · fix caption word] --> Share
```

## Implementation details
- **Sandbox.** "There is a remote machine which is called sandbox, uh which is spinning up, and inside this machine, there is an agent with tools and skills" ([3:27](https://youtu.be/pPj_tjlvYjA?t=207)). It starts "Once the user approved this plan" ([6:13](https://youtu.be/pPj_tjlvYjA?t=373)).
- **Creative plan gate.** "we are providing a creative plan for the user so that they can approve if they like it or not, what they want to change or maybe regenerate" ([5:54](https://youtu.be/pPj_tjlvYjA?t=354)).
- **Skills.** Cut rules (remove pauses and failed takes), font pairs, and B-roll. Subprocesses handle music, voice-over, sound effects and "animating" photos to make them "more dynamic and engaging".
- **Remotion.** "open-source open-source framework, uh, to create videos as code, as React code … just like a a file with the" order of assets, tracks and timing ([7:15](https://youtu.be/pPj_tjlvYjA?t=435)).
- **Verification.** "agent can make mistakes and that's why we develop this verification layer to make sure that all the the composition is clean, is well defined, everything will be rendered" ([7:52](https://youtu.be/pPj_tjlvYjA?t=472)).
- **Consumer UX:**
  - "we decided to go mobile first so that users can edit videos videos while driving, walking or maybe lifting weights" ([8:42](https://youtu.be/pPj_tjlvYjA?t=522)).
  - "directional templates … users can just select these directional templates, drop their media and that's it. Even without any prompt it will it will work" ([9:00](https://youtu.be/pPj_tjlvYjA?t=540)).
  - A built-in editor.

## Analogy (from the talk)
| | Agentic app builder | Agentic video editor |
|---|---|---|
| Input | prompt | media + prompt / template |
| Runtime | remote sandbox | remote sandbox |
| Agent workspace | codebase | Remotion composition |
| Output | app preview | rendered video |

## Numbers
The talk gives no metrics. Funding by a16z Speedrun and a v2 beta for attendees are *Gemini-sourced* ("speedrun" is not found in the transcript).

## Lessons
1. Turn a creative medium into **code** so that coding agents can work on it.
2. Put a **plan-approval gate** before the expensive work.
3. Add a **verify-and-retry loop** before rendering.
4. For consumers, use templates instead of prompts and keep a manual editor as an escape hatch.

## Verified quotes
> "Remotion is a framework, open-source open-source framework, uh, to create videos as code, as React code." — 7:20

> "Of course agent can make mistakes and that's why we develop this verification layer" — 7:52

## Related
[[Agentic Sites]] · [[Agents Building Agents]] · [[Event-Sourced Agent Harness Using Stream Processors]]
