---
title: "TLMs: Tiny LLMs and Agents on Edge Devices with LiteRT-LM"
speaker: Cormac Brick
company: Google (AI Edge)
date: 2026-05-03
url: https://www.youtube.com/watch?v=BKWpYIWvAo4
batch: "Agents at Scale (Google & Edge)"
format: talk + workshop (~80 min)
tags: [on-device, edge, litert, gemma, function-gemma, lora, skills, npu]
transcript: youtube-transcript-api (2003 segments)
---
Up: [[Agents at Scale (Google & Edge)]]

# TLMs: Tiny LLMs and Agents on Edge Devices — Cormac Brick (Google)

## TL;DR
On-device GenAI comes in two forms:
1. **System GenAI:** one OS-provided model "in the kind of two to five billion parameter range", shared by every app. Gemma 4's small variants fit here.
2. **In-app tiny LLMs:** "really reliable performance from models in the like 100 to 500 million parameter range" **if you fine-tune for one task**.

The proof point is **FunctionGemma**, a "270 million parameter model that was dedicated for function calling". Fine-tuning took it from "40 something%" to **86%** on a 10-function task.

Agent **skills** work on device only if you keep the context small. Load a skill's details only when it is called, because a "more condensed context window" will "up your batting average".

For robotics and IoT, use one base model plus **hot-swapped LoRAs** of "8 to 100 megabytes".

All of this runs on **LiteRT-LM**, the same stack that ships on "all Android phones today". One artifact covers CPU and GPU; NPUs need a separate AOT-compiled file.

## Speaker & context
Cormac Brick led architecture for "the NPU that goes into all of their laptops" at Intel ([1:02](https://youtu.be/BKWpYIWvAo4?t=62)). Three years ago he moved to Google as tech lead on Edge AI. The talk came a week after the Gemma 4 launch, for which his team built the Android and iOS apps ([1:54](https://youtu.be/BKWpYIWvAo4?t=114)).

## The problem
- **Latency/UX:** "Being able to do that offline and on the edge is key to be able to meet latency or user experience requirements."
- **Privacy and cost:** local inference keeps personal data on the phone and avoids per-token cloud bills for background agents. *(framing partly Gemini-sourced)*
- **Device budgets:** if every app ships its own model, the OS runs into storage and RAM limits. Apps would "download a four billion parameter model … just to help you find a good restaurant" ([7:24](https://youtu.be/BKWpYIWvAo4?t=444)).
- **Small models reason poorly over huge prompts.** If you load every skill into the prompt, quality drops.

## Solution architecture
```mermaid
flowchart TB
  subgraph Device
    App[App / web page] --> RT[LiteRT-LM runtime<br/>tokenize · generate loop · constrained decoding]
    RT --> HW{Backend}
    HW --> CPU[CPU]
    HW --> GPU[GPU]
    HW --> NPU[NPU - AOT compiled file]
    Sys[(System model 2-5B<br/>shared via OS / AI Core)] --> RT
    Tiny[(In-app tiny model 100-500M<br/>fine-tuned per task)] --> RT
    LoRA[(LoRA adapters 8-100 MB<br/>hot-swapped)] --> RT
    Skills[skill.md + JS tools<br/>loaded on demand] --> RT
  end
```

## Implementation details
- **One file for CPU and GPU.** "that same file deploys on CPU and GPU. For NPU, we need to do some special compilation and you end up with a special NPU file" ([6:19](https://youtu.be/BKWpYIWvAo4?t=379)).
- **Reach:** "we run this on like all Android phones today … as part of system services" ([5:39](https://youtu.be/BKWpYIWvAo4?t=339)). The same stack also runs on iOS, desktop and web.
- **Fine-tuning tiny models.** "if you fine-tune for a single task we've seen really really strong performance on … summarization transcription or kind of voice to action" ([9:28](https://youtu.be/BKWpYIWvAo4?t=568)). Below about 500M parameters, use a model for one task; above 500M it can handle more general tasks ([11:08](https://youtu.be/BKWpYIWvAo4?t=668)).
- **Constrained decoding** is built into the runtime. It is tuned to apply only while the model emits function calls ([28:02](https://youtu.be/BKWpYIWvAo4?t=1682)).
- **On-device skills.**
  - A skill is a `skill.md` file holding a persona or scenario, plus "a little bit of JavaScript that the u that the model can call". It is "isn't a kind of custom fine tune" ([21:07](https://youtu.be/BKWpYIWvAo4?t=1267)).
  - Skills can call Android intents exposed to JavaScript ([32:15](https://youtu.be/BKWpYIWvAo4?t=1935)).
- **Footprint.** An example feature "only requires an extra maybe 250 or 260 megabytes in your app" ([48:59](https://youtu.be/BKWpYIWvAo4?t=2939)).
- **Fine-tuning and control.** Starting from a base model, "you can do all of your own instruction fine tuning. you can fully control the model's personality" ([51:45](https://youtu.be/BKWpYIWvAo4?t=3105)).

## Numbers
| Metric | Value | Source |
|---|---|---|
| System model size | 2–5B params | 7:44 |
| Reliable tiny-model range | 100–500M params | 9:46 |
| FunctionGemma | 270M params, launched December | 9:56 |
| Fine-tune gain (10 functions) | ~40-something% → 86% | 64:59 |
| LoRA adapter size | 16–100 MB, "even smaller like 8" | 80:19 |
| App size overhead (example) | ~250–260 MB | 48:59 |

## What failed first
- **Stuffing all skills into the prompt.** Loading every skill's full details gives a small model too much context to reason over. This led to on-demand loading ([25:12](https://youtu.be/BKWpYIWvAo4?t=1512)).
- **General-purpose tiny models.** Without task-specific fine-tuning, function-calling accuracy stayed around 40%.

## Lessons
1. Decide early between the **system model** (no download, shared) and an **in-app model** (works on every device, tuned for the task).
2. Below 500M parameters, use one model per task and fine-tune it.
3. Keep context small. Load skills only when needed.
4. Use constrained decoding for tool-call syntax.
5. Use LoRA hot-swapping instead of loading many models.

## Q&A
- **How big was the fine-tune gain?** "40ome percent to 86% … we had 10 functions" ([64:59](https://youtu.be/BKWpYIWvAo4?t=3899)).
- **Robotics/IoT strategy?** "you should fine-tune Lauras [LoRAs] for each of your things for each of your tasks and then like our runtime supports loading the model and like hot swapping Loras so you don't even need to kind of load and unload the model" ([80:06](https://youtu.be/BKWpYIWvAo4?t=4806)).

## Verified quotes
> "have a more condensed context window that'll kind of uh up your batting average in terms of kind of quality metrics" — 25:12

> "we launched function Gemma um in December and that's a was a 270 million parameter model that was dedicated for function calling" — 9:56

> "maybe 16 to 100 megabytes depend or actually even smaller like 8 to 100 megabytes" — 80:26

## Tools / papers / people
LiteRT (ex-TensorFlow Lite), LiteRT-LM, MediaPipe, AI Core, Gemma 4, FunctionGemma, EmbeddingGemma, PyTorch → LiteRT Torch converter, Qualcomm/MediaTek NPUs.

## Open questions
- How do you combine several skills on a 2B model without the context growing again?
- Will NPU AOT compilation become a single portable artifact?

## Related
[[Building Conversational Agents]] · [[How Google DeepMind Runs Agents at Scale]] · [[Agent Speedrun]]
