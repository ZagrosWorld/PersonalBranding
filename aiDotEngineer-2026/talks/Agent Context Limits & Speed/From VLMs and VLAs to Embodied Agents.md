---
title: "From VLM/VLA's to Embodied Agents"
speaker: [Armen Aghajanyan]
company: Perceptron AI
date: 2026-09-23
url: https://www.youtube.com/watch?v=ZZcE0HeO-Hc
batch: "Agent Context Limits & Speed"
format: talk + Q&A (~20 min)
tags: [embodied-foundation-models, vla, early-fusion, data-sparse-moe, video-context-bloat, scaling-laws, teleop-data, physical-ai]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Context Limits & Speed]]

# From VLMs/VLAs to Embodied Agents — Armen Aghajanyan (Perceptron AI)

Coverage (audit 2026-11-07): all 561 caption segments, 0:01–20:41, read end to end from the saved JSON.

## TL;DR
- Perceptron's research stance is to stop splitting VLMs, ER models, VLAs and world models, and build one **embodied foundation model** that perceives, reasons and controls.
- **Challenge 1, sparse supervision:** an hour of video is about 1M visual tokens, but captions or transcripts supervise only about 2% of them, and predicting every pixel spreads attention poorly. Their answer is a learned "natural perceptive objective", predicting the percepts that matter (method not disclosed).
- **Challenge 2, context bloat:** always-on cameras and robots. Naive patch averaging gives up to 10x compression and is "a hack". Their **data-sparse MoE** has a router that learns which tokens to process or skip in each layer, and it learns task-dependent focus.
- Their model is claimed to be frontier vs Gemini 3.1 Pro, better than Gemini ER, and about 15x cheaper, trained on a 1 PB multimodal plus trajectory dataset. Detection becomes agentic (zoom, contrast, tiling, code).
- New scaling law: 10x more video pretraining data can replace 10x less teleop data (teleop costs about $100/hour).

## The problem
For video, "any way you try to figure out how to fix this, you're essentially injecting a wrong training signal. Either the signal is too sparse, it's too synthetic, or it's too indiscriminate." ([4:08](https://youtu.be/ZZcE0HeO-Hc?t=248)). Pixel prediction treats "a background pixel with the same degree of importance as" a gripper tip ([4:39](https://youtu.be/ZZcE0HeO-Hc?t=279)).

## Solution architecture
```mermaid
flowchart LR
  IN[Early-fusion inputs<br/>text, image, video, audio, trajectories] --> R[Data-sparse MoE router<br/>per layer: process or skip token]
  R --> EFM[Embodied foundation model]
  EFM --> PER[Perception<br/>agentic detection: zoom, contrast, code]
  EFM --> ER[Embodied reasoning<br/>orchestrate subtasks]
  EFM --> CTL[Control tokens]
  OBJ[Natural perceptive objective<br/>predict future percepts that matter] -.training.-> EFM
  AUG[Online augmentations<br/>lighting, camera off] -.training.-> EFM
```
- He describes a spectrum from a VLA-only setup to an orchestrator (embodied reasoning) plus a tactile policy, using a coffee-making example ([10:51](https://youtu.be/ZZcE0HeO-Hc?t=651)).
- Demo: a single model reads a book title, uses its knowledge of the book and sorts it into a bin ([14:28](https://youtu.be/ZZcE0HeO-Hc?t=868)).

## Additional source detail (audit)
- **Speaker and mission** ([0:01](https://youtu.be/ZZcE0HeO-Hc?t=1)–[1:15](https://youtu.be/ZZcE0HeO-Hc?t=75)): Armen, co-founder and CEO of Perceptron. The goal is intelligence wherever there is "a device, an instrument, a robot, a camera, a sensor". At FAIR he worked on scaling early-fusion multimodal recipes.
- **Model taxonomy** ([2:01](https://youtu.be/ZZcE0HeO-Hc?t=121)–[3:10](https://youtu.be/ZZcE0HeO-Hc?t=190)): VLMs (text out); ER models (grounding points); VLAs (actions out, still on VLM backbones); world and world-action models (video out, "nothing that's been super fruitful just yet" as action backbones); and "semantic world models", which output nothing and learn a useful representation.
- **Hard-coded percepts** ([5:01](https://youtu.be/ZZcE0HeO-Hc?t=301)–[5:30](https://youtu.be/ZZcE0HeO-Hc?t=330)): predicting gripper-tip positions (as AI2's Molmo work does) is still a hard-coded percept. Perceptron's automatic objective is withheld ("we're not going to share how we do it").
- **Learned routing in practice** ([7:50](https://youtu.be/ZZcE0HeO-Hc?t=470)–[8:30](https://youtu.be/ZZcE0HeO-Hc?t=510)): the visualization shows the model zooming on a chart inside a figure. A generic question spreads compute across the image, while "segment out all the fruit" concentrates tokens on fruit.
- **Training data breadth** ([9:05](https://youtu.be/ZZcE0HeO-Hc?t=545)–[9:35](https://youtu.be/ZZcE0HeO-Hc?t=575)): trajectories include desktop use and video-game play, as well as robotics.
- **Agentic detection demo** ([10:00](https://youtu.be/ZZcE0HeO-Hc?t=600)–[10:40](https://youtu.be/ZZcE0HeO-Hc?t=640)): on a hard find-the-object image (from a subreddit of such puzzles), the model tiles the image, raises contrast, proposes boxes and finds the bird.
- **Robotics annotation** ([12:00](https://youtu.be/ZZcE0HeO-Hc?t=720)–[12:30](https://youtu.be/ZZcE0HeO-Hc?t=750)): the model jumps around the video, clips it and self-verifies captions. Gemini would cost "a couple of dollars"; theirs is "probably in the sense" (likely "cents").
- **Policy demos** ([14:00](https://youtu.be/ZZcE0HeO-Hc?t=840)–[15:10](https://youtu.be/ZZcE0HeO-Hc?t=910)): a single model outputs control tokens. It's "a little bit jittery", and the book-sorting task works "zero shot relatively well". More scaling-law details were to come "probably on Twitter".
- **Robustness Q&A detail** ([18:03](https://youtu.be/ZZcE0HeO-Hc?t=1083)–[18:20](https://youtu.be/ZZcE0HeO-Hc?t=1100)): his example was fine-tuning "one of the Chinese" open VLAs, which fails when the table background changes.

## Numbers (speaker claims)
- About 1M visual tokens per hour of video; loss on "something like you know 2% of all the tokens" ([4:18](https://youtu.be/ZZcE0HeO-Hc?t=258)).
- Naive token averaging compresses "up up up to 10x" ([6:53](https://youtu.be/ZZcE0HeO-Hc?t=413)).
- About 15x cheaper than Gemini 3.1 Pro at frontier level; a 1 PB dataset ([8:48](https://youtu.be/ZZcE0HeO-Hc?t=528)).
- Teleop costs about "$100 per hour"; the trade-off is "10x uh less teleop data if you have 10x more video pre-training data", which has held at their compute ([13:26](https://youtu.be/ZZcE0HeO-Hc?t=806)).
- Robotics video annotation that would cost "a couple of dollars" on Gemini costs far less on their model; the exact figure is garbled in the captions.

## What failed / tried first
- Synthetic captions and transcripts, which give sparse or wrong signal.
- Full-pixel prediction, which allocates attention badly.
- Averaging patch tokens: "we started off doing the dumb things and it does work", but it is a hack ([6:15](https://youtu.be/ZZcE0HeO-Hc?t=375)).
- Key frames vs delta frames: "We we used to do this, but we got past this" ([17:03](https://youtu.be/ZZcE0HeO-Hc?t=1023)).

## Lessons
- Treat modalities differently; text is dense and video is sparse.
- Add light architectural priors (learned routing), not hard-coded percepts.
- Fix data distributions early, for example left/right spatial relations that internet data rarely labels.
- Joint perception and control training gives robustness to background and lighting changes (with "I'm not going to overclaim").

## Quotes
- "you can actually start thinking of doing classical CV tasks as being an agentic task" ([9:50](https://youtu.be/ZZcE0HeO-Hc?t=590))
- "embodied reasoning is actually very interesting and complex problem that is yet to be solved" ([11:21](https://youtu.be/ZZcE0HeO-Hc?t=681))
- "to be honest it's not nailed" on temporal understanding ([16:31](https://youtu.be/ZZcE0HeO-Hc?t=991))

## Tools and companies
Perceptron (Mark1 weights for partners; a smaller open-source model promised "sometime in July"), FAIR (his six years there), Gemini 3.1 Pro / Gemini ER, AI2 Molmo ("Momo" in the auto-caption), GDM (slide credited).

## Q&A
- **Temporal understanding:** not solved. Context management for high-FPS video within about 1M context; data choices help with spatial relations ("cardalities" in captions, likely cardinalities).
- **Robustness:** fine-tuned VLAs fail when the table background changes; joint modeling plus online augmentation is more robust, though a flashlight in the camera "it's probably not going to work" ([18:43](https://youtu.be/ZZcE0HeO-Hc?t=1123)).
- **Knowledge bases:** good at deep structured extraction and captioning. The APIs and benchmarks are public.

## Our analysis: layered context for Mahdi
- **Reliable AI:** learned token routing is the vision version of give the model only what matters, the same theme as MSA ([[Why AI Agents Need Million-Token Context - MiniMax M3]]) and context engines in this batch.
- **Software factory:** cheap agentic perception (zoom, recheck, self-verify) makes video or screen annotation pipelines affordable.
- **Personal brand:** the video-for-teleop trade (10x for 10x) is a strong data-economics talking point.
- **Founder:** physical-world sensing for a survival app (camera hazard detection) may become feasible on cheap embodied models.

## Key concepts
[[Embodied foundation models]] · [[Early fusion]] · [[Data-sparse mixture of experts]] · [[Natural perceptive objective]] · [[Embodied reasoning]] · [[Teleop data scaling]]

## Open questions
- How does the natural perceptive objective work? (withheld)
- Has the scaling law been reproduced independently? (shared as their internal result)

## References
- Talk: https://www.youtube.com/watch?v=ZZcE0HeO-Hc
- Perceptron data-sparse MoE paper (mentioned, not titled)
