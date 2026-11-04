---
tags: [ai-engineer, voice-agents, elevenlabs, code-review, sparse-attention, voice-ux, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 70
parent: Voice & Multimodal
videos: 10
notebook: 47286f6d-c887-474c-b1c5-556521627a56
updated: 2026-11-04
---

# Chat Agents Get a Voice

## TL;DR
- **Chat agents gain voice.** ElevenLabs server and client SDKs plus client- and server-side tools upgrade chat agents to phone and Zoom. A viral talking-statues app was built in two hours.
- **PR bottleneck:** a three-layer cake of deterministic checks, review agents that commit fixes, then humans, triaged by one-way vs. two-way doors.
- **Act, confirm or stop:** a confirm threshold reduces the "ouch" of voice errors, and thresholds shift by modality.
- **MiniMax M3:** open weights, 1M context, native multimodality. MiniMax Sparse Attention (index plus sparse branch) gives 9× faster prefill and 15× faster decode.
- **Multiplayer agents:** group productivity, plus inversion of control where agents tap humans when needed.
- **Backchanneling breaks strict speak/listen splits** ("walkie-talkie").
- 9 of 10 talks covered (6 inferred), 1 skipped.

## Key ideas

### 1. Voice SDKs over existing chat agents
Related: [[Voice Agent Engineering]].

### 2. Review gates against slop
Related: [[Coding Agents in Practice]], [[AI Code Review]].

### 3. Behavioral thresholds in voice UX
Related: [[Guardrails & Compliance]].

### 4. Sparse attention for long context
Related: [[Inference Engines & KV Cache]].

### 5. Containerized personal agents
Related: [[Agent Sandboxes & Harnesses]].

```mermaid
flowchart LR
  CA[Existing chat agent] --> SDK[Voice SDK: server + client widget]
  SDK --> CH[Web / phone / Zoom]
  U[Voice request] --> TH{Confidence}
  TH -->|high| ACT[Act]
  TH -->|medium| CONF[Confirm: Did you mean X?]
  TH -->|low| STOP[Stop]
  PR[AI PR] --> D[Deterministic checks] --> RA[Review agent commits fixes] --> H[Human: one-way doors]
```

## Shared themes and disagreements
- **Shared:**
  - Agents move from text boxes into live voice and multimodal systems.
  - Less overhead and less friction.
- **Disagreement: text vs. voice primacy.**
- **Disagreement: autonomy.** Deterministic gates and human breaks vs. proactive autonomy that pings humans only on ambiguity.

## Per-video notes
> Speakers and dates come from the metadata. Gemini spellings: "Minimax" = MiniMax, "Olive" = Olive Song, "Joe" = Joe Reeve (Gemini calls him "ElevenLabs Growth"; the metadata gives Luke Harries as Head of Growth), "Revolute" (sic).

### [Give Your Chat Agent a Voice](https://www.youtube.com/watch?v=DCZZ3AJKzuc)
- **Speaker:** Luke Harries (ElevenLabs) · **Date:** 2026-05-09
- 2025 made chat the default; voice adds speed, accessibility and phone/Zoom reach.
- Server SDKs, shadcn-style client widgets, and auto-wrapping of codebases.
- Client tools manipulate the DOM; server tools reuse the chat backend.
- **Keywords:** voice SDK, tool calling

### [Lobster Trap: OpenClaw in Containers from Local to K8s and Back](https://www.youtube.com/watch?v=F1DYkY1BlfM)
- **Speaker:** Sally Ann O'Malley (Red Hat) · **Date:** 2026-05-22
- Match inferred (Gemini §7; low confidence).
- Containers keep the local machine clean.
- Personal sub-agents: "Joy" (weekly astrology readings), "Bruno" (sports briefings).
- **Keywords:** containers, sub-agents

### [How to talk to statues](https://www.youtube.com/watch?v=u-rJwPPU3QA)
- **Speaker:** Joe Reeve (ElevenLabs) · **Date:** 2026-06-01
- Museum statue app built in two hours with Cursor, OpenAI deep research and the Voice Design API.
- Moved from scraping to working with curators.
- Speakers in statues and red phone booths.
- Video hooks in the first 6–12 s, captions, music.
- **Keywords:** Voice Design, museums

### [Realtime multiplayer, automation, and you!](https://www.youtube.com/watch?v=iQ5xldZ9StU)
- **Speaker:** Idan Gazit (GitHub) · **Date:** 2026-08-08
- Match inferred (Gemini §6).
- Group collaboration over individual productivity.
- From heuristic (lint) to intelligence-based automation.
- Inversion of control: agents ask clarifying questions.
- **Keywords:** multiplayer, inversion of control

### The Next Game Engine Won't Have a Manual ([video](https://www.youtube.com/watch?v=VBCDhRrvlYo))
- **Speaker:** Arturo Nunez (Nereu) · **Date:** 2026-08-18
- Not covered in Gemini's answer (title only).

### [Reverse-Engineering the AI Buyer](https://www.youtube.com/watch?v=wdTRsfw0KG0)
- **Speaker:** Aliisa Rosenthal (Acrew Capital) · **Date:** 2026-08-26
- Match inferred (Gemini §8; low confidence).
- Reconcile self-serve PLG with contracted, supported POCs.
- **Keywords:** PLG, POC

### [Act, Confirm, or Stop? Smarter behavior for AI assistants, wearables & robots](https://www.youtube.com/watch?v=Zd5b40Jbp_k)
- **Speaker:** Amit Desai (Roku) · **Date:** 2026-09-15
- Match inferred (Gemini §3).
- Voice errors cost more once agents act.
- Confirm threshold alongside stop and act.
- Thresholds differ for smart speakers vs. TV with a remote.
- Minimize the "ouch".
- **Keywords:** confirm, thresholds

### [Your Voice Agent is Just a Walkie Talkie](https://www.youtube.com/watch?v=a8EcVumh71E)
- **Speaker:** Neil Zeghidour (Gradium) · **Date:** 2026-09-15
- Match inferred (Gemini §9).
- Backchannels signal listening without taking the turn.
- Strict speak/listen segmentation causes stilted interruptions.
- **Keywords:** backchanneling, full duplex

### [Fixing the PR Bottleneck](https://www.youtube.com/watch?v=LlgiOCmFG_w)
- **Speaker:** Matt Pocock (AIHero) · **Date:** 2026-09-26
- Match inferred (Gemini §2).
- AI code volume causes PR backlog and entropy.
- Three layers: deterministic checks, review agents, humans.
- Agents commit fixes instead of comments.
- One-way vs. two-way doors focus human review.
- **Keywords:** slop, blast radius

### [How MiniMax M3 Was Built: Sparse Attention and Native Multimodality](https://www.youtube.com/watch?v=htod7Nv1cBc)
- **Speaker:** Olive Song (MiniMax) · **Date:** 2026-10-10
- Open weights, frontier coding and agentic skill, 1M context.
- MSA: index branch (block max-pool, top-k) plus sparse branch; 9× prefill, 15× decode.
- Text and vision trained from scratch; 3D attention in the ViT over 4 frames.
- **Keywords:** MSA, native multimodality

## Glossary
| Term | Definition |
|---|---|
| MSA | MiniMax Sparse Attention: index plus sparse branch |
| One-/two-way door | Irreversible vs. reversible change |
| Software entropy | Codebase disorder growing over time |
| Backchanneling | Listening cues that don't take the turn |
| PLG | Product-led growth |

## Background and context
- **OpenClaw:** its README says "OpenClaw is an open-source AI assistant that runs on your own computer and meets you in the channels you already use" ([github.com/openclaw/openclaw](https://github.com/openclaw/openclaw)).

## References
- Videos linked above (10).
- https://github.com/openclaw/openclaw
- Gemini notebook `47286f6d-c887-474c-b1c5-556521627a56` (Nabat account)
- Index: [[README]]
