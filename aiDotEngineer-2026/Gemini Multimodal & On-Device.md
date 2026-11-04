---
tags: [multimodal, gemini, speech-to-speech, vision, ssm, ai-engineer, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 71
parent: Voice & Multimodal
videos: 11
notebook: 77bc7b8d-ced6-492d-92af-021e7bf19711
updated: 2026-11-04
---

# Gemini Multimodal & On-Device

## TL;DR
- **Any-to-any:** Gemini natively ingests text, code, images, audio, video, URLs and Search. One minute of audio is about 1,920 tokens, so 1M tokens holds 9+ hours of audio.
- **Native audio-to-audio** Live API removes cascaded latency. Gemini TTS steers ~30 base voices with director's notes.
- **Voice beyond talk-back:** speech-to-speech, speech-to-action and event-to-speech (OpenAI). "AGI will not be typed; it will be spoken" (DeepMind).
- **Vision skill issue:** don't use VLMs for 30–40 fps detection. Use RF-DETR, watch AGPL licenses, and let VLMs label data.
- **Sarvam's 3B state-space document model** covers 22 Indian languages with linear compute.
- 10 of 11 talks covered (2 inferred), 1 skipped.

## Key ideas

### 1. Cascade vs. native
Native audio-to-audio (Gemini Live) vs. modular perception/planning harnesses likened to self-driving cars (EliseAI). Related: [[Voice Agent Engineering]].

### 2. Voice roles
Ask what role voice plays in the loop, not what kind of voice agent you are building. Related: [[Chat Agents Get a Voice]].

### 3. Specialist vision
Specialized detectors and SSMs over general VLMs. Related: [[Vision, TTS & MLX]].

### 4. Structured audio outputs
Response schemas give speakers, timestamps, translation and emotion in one call. Related: [[Voice AI & Generative Media]].

```mermaid
flowchart LR
  subgraph Cascaded
  A1[Audio] --> ASR --> LLM --> TTS --> A2[Audio]
  end
  subgraph Native
  B1[Audio/video/text] --> G[Gemini any-to-any] --> B2[Audio/text/action]
  end
  G --> M{Mode}
  M --> S2S[Speech-to-speech]
  M --> S2A[Speech-to-action]
  M --> E2S[Event-to-speech]
```

## Shared themes and disagreements
- **Shared:**
  - Cascaded pipelines are giving way to native multimodal models.
  - Voice as the ultimate interface.
  - Structured outputs and developer control knobs.
- **Disagreement: native vs. cascaded.** DeepMind favors native audio-to-audio; EliseAI keeps cascaded harnesses for control.
- **Disagreement: transformers vs. SSMs.** Sarvam argues L² attention scales poorly for dense documents.

## Per-video notes
> Speakers and dates come from the metadata. Gemini spellings: "Guiam" = Guillaume Vernade, "Marv" = Merve Noyan, "RFDTR" = RF-DETR, "Servin" = Sarvam, "Alise AI"/"Bo" = EliseAI/Bohan Li, "Sarah Chang" = Sarah Chieng, "Bjour" (sic), "ITNN" (sic).

### [Let's go Bananas with GenMedia](https://www.youtube.com/watch?v=BcWFc3H7Khg)
- **Speaker:** Guillaume Vernade, Google DeepMind · **Date:** 2026-05-18
- DeepMind's vision: world models that ingest all senses and output across modalities.
- DevRel equips developers with docs, samples and primitives such as skills.
- Mid-generation modality switching (bubble sort explained with music).
- Building is prompt-driven and accessible.
- **Keywords:** GenMedia, world models

### [Any-to-Any: Building Native Multimodal Agents](https://www.youtube.com/watch?v=GIRpQEfYf3U)
- **Speaker:** Patrick Löber, Google DeepMind · **Date:** 2026-05-20
- Native ingestion of text, code, images, audio, video, URLs and Search.
- ~1,920 tokens per audio minute; 9+ hours of audio or ~1 hour of video in 1M tokens.
- Live API on Gemini Flash is native audio-to-audio.
- Multimodal embeddings; Gemma for edge.
- **Keywords:** any-to-any, token economics

### Gemini Nano on device ([video](https://www.youtube.com/watch?v=owH1f0N-keY))
- **Speakers:** Florina Muntenescu & Oli Gaymond, Google DeepMind · **Date:** 2026-05-22
- Not covered in Gemini's answer (title only).

### [From Transcription to Live Music: Gemini's Audio Stack](https://www.youtube.com/watch?v=Bc6Ojl2XS1w)
- **Speaker:** Thor Schaeff, Google DeepMind · **Date:** 2026-06-09
- Match inferred (Gemini §10).
- Built on Gemini 3 research: understands, transcribes and reasons over audio, including overlapping speech.
- Response schemas return speakers, timestamps, translation and emotion.
- About 30 base voices steered by director's notes or scene prompts.
- Regional accent demo (Singapore hawker centre).
- **Keywords:** audio understanding, director's notes

### [Realtime Voice Agents with Frontier Intelligence](https://www.youtube.com/watch?v=MBHOH1NmDqc)
- **Speaker:** Bohan Li, EliseAI · **Date:** 2026-09-15
- Voice agents parallel self-driving cars.
- Perception (transcription) and planning stacks.
- Cascaded architectures give modular control.
- **Keywords:** perception, planning

### [Voice Agents Can Just Do Things](https://www.youtube.com/watch?v=OpY6MmZFeHo)
- **Speaker:** Charlie Guo, OpenAI · **Date:** 2026-09-15
- Three modes: speech-to-speech, speech-to-action, event-to-speech.
- Speech-to-action is an underexplored capability overhang.
- Event-to-speech escalates from logs to animation to voice.
- Accessibility for programmers who lost hand mobility.
- **Keywords:** speech-to-action, event-to-speech

### [Speech-to-Speech Model Research at Google DeepMind](https://www.youtube.com/watch?v=18Um2VjMM_g)
- **Speakers:** Valeria Wu Fon & Tom Ouyang, Google DeepMind · **Date:** 2026-09-15
- Voice is the most natural interface.
- One token space across audio, video, text, ASR and TTS.
- Many Gemini users are non-English; localization is a north star.
- "AGI will not be typed; it will be spoken."
- **Keywords:** speech-to-speech, localization

### [From Scratch to SOTA: Training a 3B State-Space Vision Model](https://www.youtube.com/watch?v=T72nqdC92PM)
- **Speaker:** Krishna Prasad Srinivasan, Sarvam · **Date:** 2026-09-23
- A 3B model on one GPU is SOTA for document AI and beats models 100× larger.
- Trained in India; English plus 22 Indian languages.
- SSMs give linear compute and constant memory.
- Recipe: pretraining, 300M image-text pairs, 100M OCR SFT samples, RL.
- **Keywords:** SSM, document AI

### [Skill issue: stop deploying vision language models, use them with Skills](https://www.youtube.com/watch?v=dKcTBQzR7jI)
- **Speaker:** Merve Noyan, Hugging Face · **Date:** 2026-09-23
- VLMs are misused for real-time detection (30–40 fps).
- RF-DETR beats VLMs in robustness.
- YOLO's AGPL-3.0 license vs. Apache-2.0 alternatives.
- VLM labelers with small-model judges; coding agents lack CV common sense (flipping traffic signs).
- **Keywords:** RF-DETR, auto-labeling

### [Can Your Agent Hear You Now? Building Live Voice Agents with Gemini](https://www.youtube.com/watch?v=xfPVBzDYjH4)
- **Speaker:** Thor Schaeff · **Date:** 2026-10-11
- Match inferred (Gemini §3; low confidence).
- Gemini TTS: expressive, steerable, lower latency.
- Live Translate auto-detects language.
- Robust audio streaming for multilingual apps.
- **Keywords:** Live API, translation

### [The AI Content System Behind 200M Views](https://www.youtube.com/watch?v=CFbnVpSsDFQ)
- **Speakers:** Sarah Chieng, Cerebras & Cova Lee, OpenAI · **Date:** 2026-10-21
- Visuals raise retention from 10% to 65% after 3 days.
- Six stages: ideate, script, record, edit, repurpose, publish.
- Ideas come from curiosity outside the tech bubble.
- **Keywords:** content creation

## Glossary
| Term | Definition |
|---|---|
| Any-to-any | One model handling many input and output modalities |
| SSM | State-space model with linear compute |
| Speech-to-action | Voice triggers tools, not replies |
| Event-to-speech | Events escalate to a voice alert |
| Capability overhang | Ability ahead of products |

## Background and context
- Gemini is a family of multimodal large language models developed by Google DeepMind, announced on December 6, 2023 ([source](https://en.wikipedia.org/wiki/Gemini_(language_model))).

## References
- Videos linked above (11).
- https://en.wikipedia.org/wiki/Gemini_(language_model)
- Gemini notebook `77bc7b8d-ced6-492d-92af-021e7bf19711` (Nabat account)
- Index: [[README]]
