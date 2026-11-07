---
title: "Running a Chess YouTube Channel entirely by AI"
speaker: ["Stephan Steinfurt"]
company: TNG
date: 2026-07-08
url: https://www.youtube.com/watch?v=BqZrTdgBaPw
batch: "Personal Agents & Agent Consistency"
format: talk (~16 min) with demo video and audience Q&A
tags: [chess, tool-use, content-automation, text-to-speech, youtube, agent-tools, reasoning-models]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Personal Agents & Agent Consistency]]

# Running a Chess YouTube Channel entirely by AI — Stephan Steinfurt (TNG)

Speaker does not state his name in captions; name/company from metadata. Caption issues: "Gemini 3 but 1 Pro" ([5:17](https://youtu.be/BqZrTdgBaPw?t=317)) likely = Gemini 3.1 Pro (unverified); "Maya engine" ([14:30](https://youtu.be/BqZrTdgBaPw?t=870)) likely = Maia; "Wilhelm Weber" quoted from a German newspaper ([0:57](https://youtu.be/BqZrTdgBaPw?t=57)), name as captioned. Channel figures are his own claims. **Coverage:** all 435 available caption segments (0:14–16:11) read; no caption-free stretches ≥10 s; slides and video visuals not seen. Q&A captioned, audience questions partly garbled.

## TL;DR
- Title reframed after a German newspaper called AI chess explanation the "holy grail of chess program" (as captioned, [0:57](https://youtu.be/BqZrTdgBaPw?t=57)), saying it could take "5 years" ([0:51](https://youtu.be/BqZrTdgBaPw?t=51)). Plays a 2-minute auto-generated video explaining a rook sacrifice and knight fork.
- Pipeline: nightly download of games from "lichess" ([4:13](https://youtu.be/BqZrTdgBaPw?t=253)), background analysis, agent deeper analysis, a special intermediate format, then video. Videos generated nightly and uploaded to YouTube.
- Problem: engines play well but can't "explain chess well" ([4:51](https://youtu.be/BqZrTdgBaPw?t=291)); LLMs describe but play poorly — combine them. Model: "Gemini 3" (1 Pro as captioned, [5:17](https://youtu.be/BqZrTdgBaPw?t=317)), which he calls the best he has seen on chess, speculating about post-training.
- Tools: "legal moves" ([5:46](https://youtu.be/BqZrTdgBaPw?t=346)) to prevent illegal ideas; a full board to play and take back variations; engine calls; "checks, captures and threats" ([6:11](https://youtu.be/BqZrTdgBaPw?t=371)) data; web search for historic context. Example where the best move is sacrificing "the rook on E3" ([7:24](https://youtu.be/BqZrTdgBaPw?t=444)), not the obvious checks.
- "who should do the" thinking ([8:06](https://youtu.be/BqZrTdgBaPw?t=486)): early "Python scripts" ([8:12](https://youtu.be/BqZrTdgBaPw?t=492)) pre-assembled info for the LLM; reasoning models let agents think and call tools themselves — "Grok 4" ([8:45](https://youtu.be/BqZrTdgBaPw?t=525)) best last autumn. "conflicting information" ([9:06](https://youtu.be/BqZrTdgBaPw?t=546)) from tools (best vs human-like moves, history) is beneficial.
- Output: "11 Labs V3" text-to-speech ([9:58](https://youtu.be/BqZrTdgBaPw?t=598)) with audio tags like "excited" ([10:06](https://youtu.be/BqZrTdgBaPw?t=606)); the agent picks highlighted squares, arrows, brilliant-move labels. "is that all slop" ([10:24](https://youtu.be/BqZrTdgBaPw?t=624))? He thinks not: input is human games, no clickbait effects; scaling coverage to ordinary players' games, unlike streamers like "Gotham" Chess ([11:17](https://youtu.be/BqZrTdgBaPw?t=677)). Channel ~"500k views" ([11:45](https://youtu.be/BqZrTdgBaPw?t=705)), "more than 4,000 subscribers" ([11:48](https://youtu.be/BqZrTdgBaPw?t=708)), mostly in the last month.

## Q&A (from captions)
1. Costs/monetization? Not monetized yet; "net minus" ([12:23](https://youtu.be/BqZrTdgBaPw?t=743)).
2. Quality / human review? Automation enabled a few weeks ago; still mostly watches first; roughly "every 20th" video has a weird description, e.g. a missed checkmate ([12:57](https://youtu.be/BqZrTdgBaPw?t=777)) — useful for learning (e.g. a missing final tool call); increasingly takes bad ones down afterwards.
3. Cost per video? "20-30 cents" ([13:39](https://youtu.be/BqZrTdgBaPw?t=819)); longer videos reach euros; not optimizing; "redundant tool calls" ([14:05](https://youtu.be/BqZrTdgBaPw?t=845)), e.g. going through a game twice.
4. Human moves? Uses the "Maya" (Maia) engine from the "University of Toronto" ([14:30](https://youtu.be/BqZrTdgBaPw?t=870)–[14:35](https://youtu.be/BqZrTdgBaPw?t=875)) that predicts a move for a given rating; a mix of signals; could target audiences — e.g. "checkmate in one" ([15:40](https://youtu.be/BqZrTdgBaPw?t=940)) videos for beginners.
5. "other games" ([16:00](https://youtu.be/BqZrTdgBaPw?t=960))? Not yet; possible to extend.

## Architecture
```mermaid
flowchart LR
  L[Nightly lichess games] --> P[Background engine analysis]
  P --> AG[Reasoning LLM agent]
  T1[Legal moves tool] --> AG
  T2[Board play and takeback] --> AG
  T3[Engine and checks captures threats] --> AG
  T4[Maia human move model] --> AG
  T5[Web search history] --> AG
  AG --> F[Intermediate video format]
  F --> TTS[ElevenLabs v3 voice and board graphics]
  TTS --> YT[YouTube upload]
```

## Evidence
- Self-reported: ~1 in 20 error rate, 20–30 cents per video, 500k views, 4,000+ subscribers. No formal eval.

## Lessons
- Ground an LLM in domain tools (legality, engine, structured threats) rather than trusting its own play; diverse, even conflicting, tool views improve explanation.

## Quotes
- "who should do the" thinking — partial; full sentence "the big question is who should do the thinking" spans segments ([8:06](https://youtu.be/BqZrTdgBaPw?t=486))

## Our analysis: layered context for Mahdi
- Software factories: a nightly content factory with a human spot-check that is gradually relaxed — a concrete case of moving from pre-review to post-hoc takedown.
- Reliable AI: the legal-moves tool is a deterministic guardrail pattern applicable beyond chess.

## Key concepts
[[Tool grounding]] · [[Reasoning models]] · [[Content automation]] · [[Human-like move models]] · [[Text-to-speech]] · [[Post-hoc review]]

## Open questions
- How are factual chess errors detected automatically before upload?

## References
- Talk: https://www.youtube.com/watch?v=BqZrTdgBaPw
