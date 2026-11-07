---
title: "HTML Is All Agents Need"
speaker: [James Russo]
company: HeyGen
date: 2026-07-21
url: https://www.youtube.com/watch?v=Cz4v1WHVyZc
batch: "Harness Engineering & Agent Surfaces"
format: talk (~15 min)
tags: [hyperframes, html-to-video, generative-media, native-language-of-llms, deterministic-rendering, skills, taste, code-to-video-benchmark]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Harness Engineering & Agent Surfaces]]

# HTML Is All Agents Need — James Russo (HeyGen)

## TL;DR
- Coding agents made building easy, but **launching** (the launch video) is still hard. HeyGen started with AI avatars (A-roll) and now needs every layer: B-roll, animation, captions, music.
- The bet: HTML, CSS and JavaScript are **LLMs' native language**. A custom DSL or JSON is like "trying to ask Shakespeare to write a poem in Japanese or Chinese" ([2:09](https://youtu.be/Cz4v1WHVyZc?t=129)).
- Alternatives compared on quality vs agent-friendliness: After Effects and Premiere (high quality, not agent-friendly), Lottie and Rive (less editable), Remotion (they had to teach the framework, which cost creativity). Around November, with Gemini 3, models "naturally gravitated toward HTML".
- They designed with a **small model (Gemini 3 Flash)** as partner. The **thinnest wrapper won**: plain HTML with a few data attributes for timing.
- **HyperFrames** (open source) renders deterministically by **freezing the browser clock**, seeking frame by frame, waiting for every asset, then taking a screenshot and encoding. Anything the browser renders (three.js, charts, SVG, shaders, WebGL/WebGPU, Lottie) becomes video.
- Skills teach **taste**, not syntax. Great output needs craft: narrative → storyboard → per-frame motion → merge → studio last-mile editing (keyframes released at the talk).

## The problem
"browsers are async on purpose": fonts and assets load late, but video needs "everything on the page 100% of the time" ([7:53](https://youtu.be/Cz4v1WHVyZc?t=473)). And "the models still aren't good at creative work" ([13:10](https://youtu.be/Cz4v1WHVyZc?t=790)).

## Solution architecture
```mermaid
flowchart LR
  P[Prompt / website URL] --> AG[Any coding agent<br/>Claude Code, Codex, Cursor]
  SK[HyperFrames skills<br/>taste + motion examples,<br/>FrameMD brand capture] --> AG
  AG --> HTML[HTML + CSS + JS<br/>+ data attributes for timing]
  HTML --> PV[Browser preview]
  HTML --> R[Renderer: freeze clock →<br/>seek frame → wait for assets →<br/>screenshot → next]
  R --> ENC[Encode MP4]
  PV --> ST[Studio: keyframes,<br/>human last-mile edits]
  ST --> HTML
```

## Numbers (speaker claims)
- "Over 1.3 million videos" rendered by open-source users in the last 90 days; "267,000 creators"; about "15,000 videos every single day"; "32,000 GitHub stars" ([12:38](https://youtu.be/Cz4v1WHVyZc?t=758)).
- They have worked on it "for over a year now".

## What failed / tried first
- Custom DSLs and JSON formats (Lottie, Rive) and Remotion, which required teaching the framework.
- Thick wrappers with large system prompts and skills lost to the thinnest wrapper ([5:18](https://youtu.be/Cz4v1WHVyZc?t=318)).

## Lessons
- Don't fight the model's priors; target the format it already knows.
- Design for the smallest viable model so that bigger models are guaranteed to work.
- Separate language (free, already known) from taste (what skills must teach), and evaluate the skills continuously.
- Determinism comes from controlling time, not from the content.
- Keep a human editing surface for the last mile.

## Quotes
- "HTML, CSS, and JavaScript are the native languages of LLMs." ([2:09](https://youtu.be/Cz4v1WHVyZc?t=129))
- "the thinnest wrapper ultimately won" ([5:48](https://youtu.be/Cz4v1WHVyZc?t=348))
- "The one honest thing that we're going to say here is that the models still aren't good at creative work." ([13:10](https://youtu.be/Cz4v1WHVyZc?t=790))

## Tools and companies
HyperFrames (HeyGen, open source), HeyGen avatars, Gemini 3 / 3 Flash, Remotion, Lottie, Rive, After Effects, Premiere Pro, three.js, WebGL/WebGPU, Claude Code, Codex, Cursor. Andrej Karpathy and "Tarik" (as captioned) are cited for "HTML is the new markdown". A code-to-video benchmark is in progress with the labs.

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Reliable AI:** thinnest-wrapper-wins agrees with the [[Stop Telling Agents How - OpenProse]] markdown approach; design for model priors.
- **Software factory:** freezing time for deterministic rendering is a reusable trick for any visual regression test.
- **Personal brand:** directly usable. The same agent that builds a feature can make its launch video, so Mahdi could auto-produce video explainers from these notes.
- **Founder:** cheap launch videos for the survival app without hiring a motion designer.
- **Caveat:** the adoption numbers are self-reported; no quality benchmark has been published yet.

## Key concepts
[[HTML as agent-native format]] · [[Deterministic browser rendering]] · [[Thin wrappers]] · [[Taste skills]] · [[Code-to-video]]

## Open questions
- How does quality compare with motion designers? (benchmark not yet released)

## References
- Talk: https://www.youtube.com/watch?v=Cz4v1WHVyZc
- HyperFrames GitHub repo (QR code in the talk)
