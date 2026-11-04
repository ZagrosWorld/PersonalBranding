---
tags: [ai-engineer, voice-agents, turn-taking, latency, observability, state-machines, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 68
parent: Voice & Multimodal
videos: 11
notebook: 6f8059f1-8399-4d92-aae2-bb13cc0b261f
updated: 2026-11-04
---

# Voice Agent Engineering

## TL;DR
- **Voice is a real-time system.** About 200 ms is the window to detect barge-in and back off. Turn-taking is an audio-engineering problem, not an LLM problem (AWS).
- **Don't let the LLM drive.** Frontier reasoning adds seconds of latency, so put the workflow in state machines and leave the LLM to conversational delivery (Microsoft).
- **Modular pipelines are the production standard:** ASR, LLM, TTS and VAD, each with a latency budget.
- **Transcripts hide failures:** dead air, overlaps, mishearings, flat tone. Debug with audio-linked traces (Arize, OpenInference).
- **Week-one failures** include ASR brittleness; treat data capture as UX with Pydantic/Zod schemas (Plivo). A linguistic layer map (sounds → words → interaction → mental model) and EVA-Bench help diagnose breakdowns (ServiceNow).
- 9 of 11 talks covered (2 inferred), 2 skipped.

## Key ideas

### 1. Latency budgets and turn-taking
Three levels: silence detection, VAD tuning, then dedicated turn-detection models. Related: [[Voice AI & Generative Media]].

### 2. Decoupled reasoning
Use state machines and smaller models. Related: [[Agent Runtimes & Architecture]], [[Small Models & Agent Computers]].

### 3. Audio-native observability
Related: [[Agent Observability]].

### 4. Real-time video avatars
Expressive audio encoders and small models bring cost to parity with voice.

### 5. AI-native developer workflow
Fleets of agents, voice coding, hooks. Related: [[Coding Agents in Practice]].

```mermaid
flowchart LR
  U[User audio] --> VAD[VAD / turn detector] --> ASR[ASR + custom vocab]
  ASR --> SM[State machine: workflow]
  SM --> LLM[LLM: delivery only] --> TTS[TTS] --> OUT[Agent audio]
  U -. "barge-in < 200 ms" .-> TTS
  OUT --> TR[Audio-linked trace + evals]
```

## Shared themes and disagreements
- **Shared:**
  - Real-time pressure.
  - A monolithic frontier LLM call is too slow.
  - Large gap between demo and production.
- **Disagreement: architecture.** End-to-end speech-to-speech/native audio vs. strict ASR → LLM → TTS pipelines with explicit state machines.

## Per-video notes
> Speakers and dates come from the metadata. Gemini spellings: "Zach Proer & Nick Mi" = Zack Proser & Nick Nisi, "Arise" = Arize, "Chinten & Daniel Wger" = Chintan Agrawal & Daniel Wirjo, "Madam Kim" = Midam Kim, "RNS engineering" (sic, as transcribed), "Pipcat" = Pipecat. Gemini names the Arize speaker "Fouad Matin"; the metadata names no speaker.

### Reachy Mini: the $300 open source robot you can actually hack ([video](https://www.youtube.com/watch?v=0jeZfjJMfmo))
- **Speaker:** Andres Marafioti (Hugging Face) · **Date:** 2026-05-29
- Not covered in Gemini's answer (title only).

### [Engineering voice agents: Latency, quality, and scale](https://www.youtube.com/watch?v=N7b1PJc7SFc)
- **Speaker:** Rishabh Bhargava (Together AI) · **Date:** 2026-05-31
- Match inferred (Gemini §3).
- Billions of high-intent calls (support, healthcare booking).
- Pipeline architecture is the production standard; optimize ASR, LLM, TTS and VAD separately.
- Strict latency budgets and trade-offs.
- **Keywords:** pipeline, latency budget

### [Don't Let the LLM Drive](https://www.youtube.com/watch?v=m24UKZomm7k)
- **Speakers:** Ornella Bahidika & Joel Allou (Microsoft) · **Date:** 2026-07-19
- Frontier reasoning adds multi-second latency to live tutoring (ACE AI tutor).
- Move reasoning steps into state machines.
- The LLM handles conversational delivery only.
- **Keywords:** state machine, AI tutor

### [Your Voice Agent Doesn't Need a Frontier Model](https://www.youtube.com/watch?v=fnLBmfsI_Fg)
- **Speakers:** Joel Allou & Ornella Bahidika (Microsoft) · **Date:** 2026-07-19
- Match inferred (Gemini §5; low confidence; Gemini gives one section for both Microsoft talks).
- Same thesis: structured orchestration keeps the experience fast, reliable and cheap without frontier models driving.
- **Keywords:** cost, latency

### [Designing Voice Agents for Real Conversations](https://www.youtube.com/watch?v=hMlLw1LeIK8)
- **Speakers:** Chintan Agrawal & Daniel Wirjo (AWS) · **Date:** 2026-07-19
- Turn-taking is audio engineering; broken turns destroy trust.
- 200 ms limit to detect interruptions.
- Three levels, from silence detection to custom turn models.
- **Keywords:** turn-taking, barge-in

### [Voice agents with Realtime Video](https://www.youtube.com/watch?v=z1dqv74SpUs)
- **Speaker:** Sidney Primas (LemonSlice) · **Date:** 2026-08-18
- Match inferred (Gemini §2).
- Video models give emergent body motion and micro-expressions.
- Audio encoders trained on expressive, non-audiobook data.
- Small models bring cost to parity with voice; a move from diffusion to token-based video is expected.
- **Keywords:** interactive video, avatars

### ["My name is... my name is...": A Linguistic Map for Voice Agents](https://www.youtube.com/watch?v=IDNfAZVKvPE)
- **Speaker:** Midam Kim (ServiceNow) · **Date:** 2026-09-15
- Communication is joint activity across sounds, words, interaction and mental model.
- Acoustics vanish, but frustration persists.
- EVA-Bench diagnoses layer breakdowns.
- **Keywords:** linguistics, EVA-Bench

### [5 Voice Agent Failure Modes You'll Hit in Week One](https://www.youtube.com/watch?v=vblnYHzBgS4)
- **Speaker:** Venky B (Plivo) · **Date:** 2026-09-15
- POCs fail on five architectural bottlenecks.
- Noise, accents and jargon raise WER; fix with normalization, custom vocab and neural transliteration.
- Data collection as UX with Pydantic/Zod schemas.
- **Keywords:** WER, structured capture

### [The Transcript Looked Fine. The Call Wasn't. — Debugging Voice Agents](https://www.youtube.com/watch?v=42Bz0TUfeOQ)
- **Speaker:** Arize (metadata names no speaker) · **Date:** 2026-10-05
- Transcripts hide dead air, overlaps and flat tone.
- Unified view of audio, transcript and trace tree.
- Evals on tone/sentiment plus time to first audio.
- OpenInference/OTel tracing enables self-healing loops.
- **Keywords:** TTFA, audio traces

### [Lifestyles of the AI-Native](https://www.youtube.com/watch?v=AgBAOXVxt4A)
- **Speakers:** Nick Nisi & Zack Proser (WorkOS) · **Date:** 2026-10-05
- Move from babysitting sessions to running agent fleets.
- Voice coding, skills, hooks, scheduled tasks.
- A small team handles dozens of multi-language repos.
- **Keywords:** agent fleets, voice coding

### How to Build Voice Agents That Don't Fall Apart When You Interrupt ([video](https://www.youtube.com/watch?v=OmyqelTwpOo))
- **Speaker:** Jesse Hall (LiveKit) · **Date:** 2026-10-26
- Not covered in Gemini's answer (title only).

## Glossary
| Term | Definition |
|---|---|
| TTFA | Time from user stopping to agent audio starting |
| Barge-in | User interrupts mid-utterance |
| WER | Word error rate of ASR |
| Turn detection | Deciding when the user has finished |
| State machine orchestration | Workflow logic kept outside the LLM |

## Background and context
- **LiveKit Agents:** its README says "The Agent Framework is designed for building realtime, programmable participants that run on servers" ([github.com/livekit/agents](https://github.com/livekit/agents)).

## References
- Videos linked above (11).
- https://github.com/livekit/agents
- Gemini notebook `6f8059f1-8399-4d92-aae2-bb13cc0b261f` (Nabat account)
- Index: [[README]]
