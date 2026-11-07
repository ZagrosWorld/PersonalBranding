---
title: "Agent Output Is Not UX: Rendering Layer Your LLM Pipeline Is Missing"
speaker: ["Bala Ramdoss"]
company: Amazon Lens
date: 2026-07-19
url: https://www.youtube.com/watch?v=maTp79FD9gI
batch: "Agent UX & Missing Layers"
format: talk (~14 min, no Q&A)
tags: [generative-ui, a2ui, mobile, streaming, bff, server-driven-ui, rendering-contract, agent-ux]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent UX & Missing Layers]]

# Agent Output Is Not UX: Rendering Layer Your LLM Pipeline Is Missing — Bala Ramdoss (Amazon Lens)

Self-introduced, captioned "I'm Balaram Das" ([1:09](https://youtu.be/maTp79FD9gI?t=69)); metadata spelling used. Spent "the past 6 years" building Amazon Lens ([1:17](https://youtu.be/maTp79FD9gI?t=77)); states he is speaking "on my own", opinions not his employer's ([1:48](https://youtu.be/maTp79FD9gI?t=108)). Caption issues: "ATUI from Google" ([3:29](https://youtu.be/maTp79FD9gI?t=209)) = A2UI; "MC PA apps" ([4:47](https://youtu.be/maTp79FD9gI?t=287)) = MCP Apps; "rounds" = rungs; "Co-pilot Kit" = CopilotKit; "CX" likely = UX/UI components. **Coverage:** all 367 available caption segments (0:01–14:06) read; no caption-free stretches ≥10 s; slide visuals (restaurant example, Gemini screenshot) not seen.

## TL;DR
- Opening: asking an assistant to "reserve a table" ([0:03](https://youtu.be/maTp79FD9gI?t=3)) returns correct text (even the walk-in "oyster bar", [0:15](https://youtu.be/maTp79FD9gI?t=15)) but leaves the work to you; the same answer rendered as "a date, a time, a couple of taps" ([0:42](https://youtu.be/maTp79FD9gI?t=42)). The missing piece is the layer between model and human.
- The problems (snappy vs slow, all-at-once vs incremental, fragmented mobile versions) are "delivery problems" ([2:44](https://youtu.be/maTp79FD9gI?t=164)), not model problems. "2 years ago" ([3:01](https://youtu.be/maTp79FD9gI?t=181)) he had no name for it; now "Generative UI" ([3:25](https://youtu.be/maTp79FD9gI?t=205)) with an open spec, A2UI from Google ([3:29](https://youtu.be/maTp79FD9gI?t=209)): UI described as data, rendered with native widgets.
- Spectrum (CopilotKit's framing, "three rounds", [4:16](https://youtu.be/maTp79FD9gI?t=256)): controlled (pick pre-built component) → declarative (compose from catalog; A2UI) → open-ended (MCP Apps, [4:47](https://youtu.be/maTp79FD9gI?t=287)). Most production mobile apps stay in "the bottom two" ([4:59](https://youtu.be/maTp79FD9gI?t=299)).
- Mobile constraint: unknown content types make clients "crash" ([5:34](https://youtu.be/maTp79FD9gI?t=334)) for weeks on un-updated installs; you cannot "meaningfully patch the client" ([5:46](https://youtu.be/maTp79FD9gI?t=346)).
- Pipeline: version-aware context → model emits "typed UI intent" ([6:03](https://youtu.be/maTp79FD9gI?t=363)) → "BFF backend for frontend" ([6:06](https://youtu.be/maTp79FD9gI?t=366)) → client renderer with safe fallback.
  1. "rendering contract" ([6:19](https://youtu.be/maTp79FD9gI?t=379)): model knows client capabilities; a version map surfaces e.g. a flight card only "from version 2.0 onwards" ([7:12](https://youtu.be/maTp79FD9gI?t=432)); model streams conversation blocks and UI blocks; layout rules (1–3 flights a "swipable carousel", [8:06](https://youtu.be/maTp79FD9gI?t=486); 4+ a list); model "never invents a component" ([8:16](https://youtu.be/maTp79FD9gI?t=496)).
  2. Streaming: "skeleton" → partial → complete ([9:37](https://youtu.be/maTp79FD9gI?t=577)); measure "time to first chunk" ([10:01](https://youtu.be/maTp79FD9gI?t=601)), not total latency; a classic "spinner won't work" ([10:09](https://youtu.be/maTp79FD9gI?t=609)); keep users engaged (Lens Live, [10:26](https://youtu.be/maTp79FD9gI?t=626)); users are out of the "forgiving phase" ([10:48](https://youtu.be/maTp79FD9gI?t=648)); show agent progress like Gemini ([11:01](https://youtu.be/maTp79FD9gI?t=661)).
  3. BFF: "server-driven UI" ([11:39](https://youtu.be/maTp79FD9gI?t=699)); owns platform rules; does "hydration and adds actions" ([12:18](https://youtu.be/maTp79FD9gI?t=738)); each element carries an "action" payload ([12:23](https://youtu.be/maTp79FD9gI?t=743)) (tap, deep link, impression metric) plus conversation context; reuse "existing CX units" ([12:47](https://youtu.be/maTp79FD9gI?t=767)) for native feel.
- Takeaways: typed versioned contract; stream typed components not text; let the BFF absorb output so the client can "stay dumb and safe" ([13:42](https://youtu.be/maTp79FD9gI?t=822)); "your agent output is not the CX" ([13:58](https://youtu.be/maTp79FD9gI?t=838)).

## Architecture
```mermaid
flowchart LR
  VM[Client version capability map] --> CTX[Version aware context]
  CTX --> LLM[Model emits typed UI intent blocks]
  LLM -->|stream| BFF[BFF, hydration, actions, platform rules]
  BFF -->|stream chunks| CL[Native client renderer]
  CL --> FB[Safe fallback for unknown types]
```

## Evidence
- Experience-based patterns; no metrics. Product examples on slides only.

## Lessons
- Treat rendering as a contract; version-gate components; optimize time to first chunk.

## Quotes
- "your agent output is not the CX" ([13:58](https://youtu.be/maTp79FD9gI?t=838))
- "stay dumb and safe" ([13:42](https://youtu.be/maTp79FD9gI?t=822))

## Q&A
None.

## Our analysis: layered context for Mahdi
- Beginner: AI answers become buttons and cards, not walls of text.
- Reliable AI: constraining the model to a fixed component menu is a safety boundary as much as a UX choice.

## Key concepts
[[Generative UI]] · [[A2UI]] · [[Rendering contract]] · [[Backend for frontend]] · [[Server-driven UI]] · [[Streaming UX]] · [[Time to first chunk]] · [[MCP Apps]]

## Open questions
- How is the component menu context scaled as surfaces grow (he left this open)?

## References
- Talk: https://www.youtube.com/watch?v=maTp79FD9gI
