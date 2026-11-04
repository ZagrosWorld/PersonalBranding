---
tags: [ai-engineer, voice-ai, diffusion, generative-media, hybrid-rag, full-duplex, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 67
parent: Voice & Multimodal
videos: 11
notebook: 79d618cc-233e-4628-82dc-a28268f540a2
updated: 2026-11-04
---

# Voice AI & Generative Media

## TL;DR
- **How diffusion works:** encoders compress inputs to latents, and Gaussian noise strips fine detail before global structure. Fourier spectra show the order. Video models denoise 3D pixel volumes, and hybrids (autoregressive over time, diffusion per frame) enable real-time systems like Genie.
- **Knowledge has three pillars:** intrinsic (parametric), extrinsic (grounded search) and learned (org refinement loops). Hybrid vector + lexical retrieval with agentic checks raises recall (Microsoft Foundry IQ).
- **Framework-free hybrid RAG:** raw SQL fusion of vector and keyword results, with Langfuse telemetry (Ogilvy).
- **Full duplex is hard.** Backchanneling is up to 20% of conversational overlap, and quiet-room demos hide how rigid speech-to-speech models are.
- **Creative AI:** guitar notes become speech via the YIN pitch algorithm, ADSR envelopes, Whisper and a local LLM, built with JUCE.
- 6 of 11 talks covered (3 inferred), 5 skipped.

## Key ideas

### 1. Diffusion intuition
Coarse-to-fine noise and frequency structure. Related: [[Evaluating Vertical & Media AI]].

### 2. Hybrid retrieval
Vector plus lexical beats either alone. Related: [[Is RAG Dead? Retrieval Basics]], [[Retrieval Signals & Agent Graphs]].

### 3. Conversational realism
Backchannels, interruptions and cultural norms. Related: [[Voice Agent Engineering]].

### 4. AI-native software
Harnesses with progressive tool disclosure, from Bush to the Knowledge Navigator. Related: [[Harness Engineering & Agent Surfaces]].

```mermaid
flowchart LR
  IMG[Image / video] --> ENC[Encoder] --> LAT[Latent]
  LAT -->|add noise: details first| NOISE[Noisy latent] -->|denoise| DEC[Decoder]
  Q[Query] --> VEC[Vector search] & LEX[Lexical / SQL]
  VEC & LEX --> FUSE[Fusion] --> CHECK[Agentic sufficiency check] --> ANS[Answer]
  MIC[User speech] --> DUP{Full duplex?} -->|backchannel| BC[Keep listening]
  DUP -->|turn end| RESP[Respond]
```

## Shared themes and disagreements
- **Shared:**
  - Precise retrieval beats raw text dumps.
  - Production needs harnesses, eval loops and telemetry.
- **Disagreement: optimism vs. friction.** Media and audio breakthroughs vs. the awkward timing and failure modes of full-duplex voice.

## Per-video notes
> Speakers and dates come from the metadata. Gemini spellings: "Abet Matini"/"Ogov" = Abed Matini / Ogilvy, "SQLRF" = SQL RRF, "Koval" = Coval, "Yin" = YIN.

### Contact Center Voice AI: Low-Latency Intelligence Extraction from Messy Audio Streams ([video](https://www.youtube.com/watch?v=IEF842ZEU5A))
- **Speaker:** Dippu Singh · **Date:** 2026-04-08
- Not covered in Gemini's answer (title only).

### [Building Generative Image & Video models at Scale](https://www.youtube.com/watch?v=xOP1PM8fwnk)
- **Speaker:** Sander Dieleman (Google DeepMind) · **Date:** 2026-04-21
- Match inferred (Gemini §1).
- Encoder-decoder bottlenecks produce latents.
- Noise strips fine detail (whiskers) before global structure.
- 2D Fourier transforms with radial averaging.
- Video models denoise 3D volumes; time-autoregressive, per-frame diffusion powers Genie.
- **Keywords:** latent diffusion, spectral analysis

### [Voice AI: when is the "Her" moment?](https://www.youtube.com/watch?v=P_RI1kCkRbo)
- **Speaker:** Neil Zeghidour (Gradium AI) · **Date:** 2026-05-09
- Match inferred (Gemini §5).
- Critiques the movie *Her* as the benchmark for voice assistants.
- Backchanneling accounts for up to 20% of conversational overlap.
- Speech-to-speech models without interruption handling feel rigid.
- Japanese etiquette: frequent backchannels signal politeness.
- **Keywords:** full duplex, backchanneling

### Beyond Transcription: Building Voice AI That Understands Conversations ([video](https://www.youtube.com/watch?v=mFLlVpnGpds))
- **Speaker:** Hervé Bredin (pyannoteAI) · **Date:** 2026-06-05
- Not covered in Gemini's answer (title only).

### [Bypassing the Multimodal Tax: Hybrid RAG, SQL RRF & UI Telemetry](https://www.youtube.com/watch?v=Akm1sqvWG4A)
- **Speaker:** Abed Matini (Ogilvy) · **Date:** 2026-06-28
- Raw file drops cause context bloat and hallucination.
- Framework-free hybrid RAG in raw SQL plus Langfuse telemetry.
- Chunking by unique IDs and section hierarchy.
- Vector kNN plus exact keyword match; runs in a GitHub Codespace.
- **Keywords:** hybrid RAG, RRF

### [On AI and Knowledge](https://www.youtube.com/watch?v=RGSFUqzqErE)
- **Speaker:** Pablo Castro (Microsoft) · **Date:** 2026-07-17
- Intrinsic, extrinsic and learned knowledge.
- Vector plus lexical (Azure Search / Foundry IQ) wins.
- Layered design: defaults for most users, quantization control for experts.
- Agentic retrieval checks sufficiency; hill-climbing tunes instructions.
- **Keywords:** Foundry IQ, agentic retrieval

### [The New Primitives: Building AI Native Software](https://www.youtube.com/watch?v=LZuWZRze3MU)
- **Speaker:** Kwindla Kramer (Daily) · **Date:** 2026-08-07
- Match inferred (Gemini §6; low confidence).
- Nadella on multi-model harnesses and progressive tool disclosure.
- 1995 web pages compared with today's AI-native apps.
- From the abacus to Bush's 1945 *As We May Think*.
- Apple's 1987 Knowledge Navigator reimagined in one take with 2026 tech.
- **Keywords:** AI-native, Knowledge Navigator

### [While my guitar gently speaks](https://www.youtube.com/watch?v=E_Txocq-Lrw)
- **Speaker:** Todd Fisher (Philo Ventures) · **Date:** 2026-08-18
- From pickups and pedals to Frampton's talk box and DAW emulators.
- YIN pitch detection and ADSR turn guitar notes into speech.
- Whisper plus a local LLM for live conversation.
- JUCE plugins; build passion projects.
- **Keywords:** talk box, YIN, JUCE

### 1 Trillion Phone Calls/yr, 10% Error rate: The Crisis in Voice AI ([video](https://www.youtube.com/watch?v=qStB9GbppMU))
- **Speaker:** Sumanyu Sharma (Hamming AI) · **Date:** 2026-09-15
- Not covered in Gemini's answer (title only).

### Tolan: Voice-First AI Companion ([video](https://www.youtube.com/watch?v=xLUQOqjudtA))
- **Speaker:** Paula Dozsa (Tolan) · **Date:** 2026-09-15
- Not covered in Gemini's answer (title only).

### Voice AI Where One Wrong Question Breaks the Rules ([video](https://www.youtube.com/watch?v=3osCbSufv8g))
- **Speakers:** Shiv Indap (Upstart) & Brooke Hopkins (Coval) · **Date:** 2026-10-31
- Not covered in Gemini's answer (title only); Gemini lists Upstart and Coval among mentioned companies.

## Glossary
| Term | Definition |
|---|---|
| Latent | Compressed learned encoding used by diffusion |
| Hybrid RAG | Vector plus lexical/SQL retrieval |
| Full duplex | Simultaneous two-way audio |
| Backchanneling | "Uh-huh" cues while another person speaks |
| ADSR | Attack, decay, sustain, release envelope |

## Background and context
- **As We May Think:** Wikipedia describes it as "a 1945 essay by Vannevar Bush which has been described as visionary and influential, anticipating many aspects of information society", first published in *The Atlantic Monthly* in July 1945 ([Wikipedia](https://en.wikipedia.org/wiki/As_We_May_Think)).

## References
- Videos linked above (11).
- https://en.wikipedia.org/wiki/As_We_May_Think
- Gemini notebook `79d618cc-233e-4628-82dc-a28268f540a2` (Nabat account)
- Index: [[README]]
