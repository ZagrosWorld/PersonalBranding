---
title: "Autonomous Agents for Scientific Tasks"
speaker: [Sina Shahandeh]
company: Radicait
date: 2026-07-18
url: https://www.youtube.com/watch?v=XLEYtv3cMlw
batch: "Parallel & Long-Running Agents"
format: online talk (~19 min)
tags: [autoresearch, hypothesis-generation, research-taste, problem-decomposition, codex, medical-imaging, ct-to-pet, image-registration, multi-model-critique]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Parallel & Long-Running Agents]]

# Autonomous Agents for Scientific Tasks — Sina Shahandeh (Radicait)

Coverage (audit 2026-11-07): all 450 caption segments, 0:00–19:22, read end to end from the saved JSON.

## TL;DR
- Autoresearch-style hill climbing (Karpathy's repo) works on coding tasks, but on open-ended, long-horizon science agents "saturate": implementation is fine, they run out of ideas (research taste).
- Fix: **explicitly decompose the problem into a linked hierarchy of documents** (problem → components → code), then ask for hypotheses per component. That makes the search comprehensive and surfaces radical changes (2.5D → 3D convolutions).
- Add **multi-model loops**: a strong multimodal model reviews images as a QC metric; a stronger reasoning model (via Peter Steinberger's Oracle CLI to GPT-5.5 Pro, as heard) proposes and critiques hypotheses.
- Remaining bottleneck: multimodal models can't yet *observe* scientific images (e.g. a small nodule) like a trained scientist.

## The problem
Radicait builds in-silico PET: generating a PET scan from a CT scan to judge whether a lung nodule is cancerous, since a real PET is "a difficult process and very timeconuming" ([3:25](https://youtu.be/XLEYtv3cMlw?t=205)). Model training in Codex improved, then plateaued; the model tuned hyperparameters but "wouldn't do a very radical change" ([5:47](https://youtu.be/XLEYtv3cMlw?t=347)). The human had to inject ideas mid-loop.

## Solution architecture
```mermaid
flowchart TD
  P[Top problem: CT nodule patches -> PET] --> D[Agent decomposes into linked docs<br/>L1 README -> L2 components -> L3 -> code]
  D --> C1[Data] & C2[Architecture: 2.5D generator] & C3[Training loss] & C4[Metrics & evidence] & C5[Peripheral scripts]
  C1 & C2 & C3 & C4 & C5 --> H[Hypotheses per component<br/>e.g. 3D convolutions]
  H --> R[Adversarial / collaborative review<br/>by another model]
  R --> I[Implement + run]
  I --> M{Goal met?}
  M -- no --> H
  I --> Q[Multimodal model QC of images<br/>masks, alignment, crops]
  Q --> M
```
- The hierarchy "can be induced very easily using a prompt": the coding agent walks the codebase and writes "series of hyper um documents that are linked to each other", viewed as a graph in Obsidian ([7:53](https://youtu.be/XLEYtv3cMlw?t=473)).
- Second example: CT/PET **image registration** (scans taken at different times, breathing, patient movement, different scanners). Many metrics are qualitative, so a model with "better multimodal capability" reviews each image as a loop metric ([14:42](https://youtu.be/XLEYtv3cMlw?t=882)). The speaker built a skill for image review "with say with Gemini model" ([15:13](https://youtu.be/XLEYtv3cMlw?t=913)).
- Every loop asks the reasoning model: "this is what we implemented this is the outcome of it does this make sense what would you do next" ([16:17](https://youtu.be/XLEYtv3cMlw?t=977)).

## Additional source detail (audit)
- **Framing** ([1:00](https://youtu.be/XLEYtv3cMlw?t=60)–[3:00](https://youtu.be/XLEYtv3cMlw?t=180)): on open-ended tasks, agents plateau while good humans "keep going uh higher" and the top 1% keep improving. In the scientific-method loop (observe, question, hypothesize, experiment, learn), memory and implementation are "quite solved"; hypothesis generation is the hard step.
- **Why PET** ([3:03](https://youtu.be/XLEYtv3cMlw?t=183)–[4:00](https://youtu.be/XLEYtv3cMlw?t=240)): certain tissues absorb more radioactive tracer and light up, as tumors usually do. The model is an encoder-decoder (GAN-style) that encodes CT and decodes PET. Image fidelity of synthetic vs real PET is among the metrics.
- **Registration QC examples** ([12:15](https://youtu.be/XLEYtv3cMlw?t=735)–[15:00](https://youtu.be/XLEYtv3cMlw?t=900)): in the overlay, the liver shows high uptake and the lung is black. Checks a scientist would eyeball are now delegated to a multimodal model: is the lung mask applied correctly, and is the scan properly truncated or cropped?
- **Analogy** ([18:00](https://youtu.be/XLEYtv3cMlw?t=1080)–[18:30](https://youtu.be/XLEYtv3cMlw?t=1110)): hierarchical decomposition is to today's models what chain-of-thought was to base models like GPT-4o.

## Numbers
| Claim | Value | Source |
|---|---|---|
| Initial model input | "2 and a halfd" (CT slices stacked as channels, 2D convs) | [5:47](https://youtu.be/XLEYtv3cMlw?t=347) |
| Candidate solutions after decomposition | "100 different solutions" (illustrative) | [10:28](https://youtu.be/XLEYtv3cMlw?t=628) |
| Data share of work | "all the 80% of work to basically bringing the good data set" | [4:44](https://youtu.be/XLEYtv3cMlw?t=284) |
| Research horizon | "two years 10 years research process" | [3:40](https://youtu.be/XLEYtv3cMlw?t=220) |
No accuracy or fidelity results are reported.

## What failed / tried first
Giving the agent the codebase plus an objective (like Karpathy's `program.md`): "it would not generate it would saturate after a while" ([9:58](https://youtu.be/XLEYtv3cMlw?t=598)). Manual idea injection and paper reading worked but kept the human in the loop.

## Lessons
- Implementation and memory are mostly solved; **hypothesis generation** is the bottleneck.
- Make decomposition an explicit step, the "chain of thought" of research. It's a structured way "to scale the test time compute" ([18:53](https://youtu.be/XLEYtv3cMlw?t=1133)).
- Use different models for different roles: multimodal for observing, high-compute reasoning for hypotheses and critique.
- Expect newer, better post-trained models to need "less and less of these tricks".

## Quotes
- "they ran out of ideas uh or you know what people call them research taste" ([1:03](https://youtu.be/XLEYtv3cMlw?t=63))
- "I think what is much more difficult is it coming up with a hypothesis" ([2:05](https://youtu.be/XLEYtv3cMlw?t=125))
- "no LLM today is able to identify these very well because they're just not simply trained on scientific images and scientific data" ([17:19](https://youtu.be/XLEYtv3cMlw?t=1039))

## Tools, people, companies
Karpathy's autoresearch repo; Codex; Obsidian; Gemini (image review skill); Oracle CLI by Peter Steinberger (heard as "Spinberger"); "GP 5.5 Pro" (heard spelling); GAN encoder–decoder; Radicait.

## Q&A
None (online talk).

## Layered context for Mahdi
- **Reliable AI:** use a second model as a checker for qualitative metrics, and make the critique step explicit every iteration.
- **Software factory:** the linked-component-docs-then-hypotheses step is a reusable planning stage for any optimization loop, including code performance work. See [[Autoresearch & Research Agents]] and [[Self-Improving Agents]].
- **Personal brand:** a strong story: agents implement fine; the bottleneck is research taste, and decomposition is how you scale it.
- **Founder (health app):** medical-imaging AI is valuable but needs QC loops and expert observation; current LLMs miss small findings, so keep clinicians in review.

## Key concepts
[[Autoresearch]] · [[Research taste]] · [[Hierarchical problem decomposition]] · [[Hypothesis generation]] · [[Image registration]] · [[Multi-model critique]]

## Open questions
- How much did decomposition improve metrics in numbers? (not stated)
- How is reviewer-model QC validated against human QC? (not covered)

## References
- Talk: https://www.youtube.com/watch?v=XLEYtv3cMlw
