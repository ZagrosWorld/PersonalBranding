---
title: "Why Large? Tiny LMs & Agents on Edge/Robotics"
speaker: ["Cormac Brick"]
company: Google
date: 2026-07-25
url: https://www.youtube.com/watch?v=hacEQHHhu2Q
batch: "Browser Agents & Agent-Ready Web"
format: talk (~21.5 min, solo, slides and videos; one audience question)
tags: [tiny-models, edge-ai, on-device, quantization, gemma, function-calling, fine-tuning, synthetic-data, robotics, litert]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Browser Agents & Agent-Ready Web]]

# Why Large? Tiny LMs & Agents on Edge/Robotics — Cormac Brick (Google)

He is a tech lead on the AI Edge team at Google ([1:17](https://youtu.be/hacEQHHhu2Q?t=77)). The host calls him "Corman" at the end; the name is from the metadata.

The team builds open-source tools captioned "lighter TLM, lighter t, mediapipe" ([1:26](https://youtu.be/hacEQHHhu2Q?t=86)), most likely LiteRT-LM, LiteRT and MediaPipe (inference). It also delivers edge AI to Google products and works with the Gemma team.

Coverage: all 546 caption segments, 0:01–21:30, read end to end. No source gaps. The device tables and benchmark charts are on slides; only the numbers he says aloud are recorded here.

Caption problems, flagged and not corrected:
- "DAM" means DRAM.
- "Raspberry Pi 36 gigabytes" ([3:47](https://youtu.be/hacEQHHhu2Q?t=227)) is garbled.
- Tiny models "as small as kind of 50 billion parameters" ([12:44](https://youtu.be/hacEQHHhu2Q?t=764)) is almost certainly 50 *million*, given the stated range up to 500 million.
- "Laura" means LoRA, and the booth is captioned "Jeep mind".

## TL;DR
- **Why edge** ([2:38](https://youtu.be/hacEQHHhu2Q?t=158)–[3:20](https://youtu.be/hacEQHHhu2Q?t=200)): latency, privacy, offline use, and savings on calls that would be multiplied across huge user bases.
- **Challenges** ([3:29](https://youtu.be/hacEQHHhu2Q?t=209)–[4:40](https://youtu.be/hacEQHHhu2Q?t=280)):
  - DRAM cost is new and significant. Some phone makers ship less DRAM this year, and a Raspberry Pi model's price has risen by "like 2.5x" ([3:50](https://youtu.be/hacEQHHhu2Q?t=230)). So quantization and the smallest viable model dominate.
  - A wide pool of target devices.
  - The low end of LLMs is "a lot less studied" ([4:36](https://youtu.be/hacEQHHhu2Q?t=276)).
- **Small models (1–4B)** ([4:46](https://youtu.be/hacEQHHhu2Q?t=286)–[11:40](https://youtu.be/hacEQHHhu2Q?t=700)):
  - They ship in OSes (Android AICore, Apple Intelligence) and in apps. They need about 4–8 GB DRAM.
  - Approach: zero-shot prompting plus LoRA ([5:57](https://youtu.be/hacEQHHhu2Q?t=357)). They are fairly robust at function calling and skills.
  - The Gemma E2B model ([6:13](https://youtu.be/hacEQHHhu2Q?t=373)) reasons on par with a much larger Gemma 3 model from "12 months ago" ([6:23](https://youtu.be/hacEQHHhu2Q?t=383)).
  - Footprint tricks: mixed 2-, 4- and 8-bit quantization averaging "2.9 bits per weight" ([6:48](https://youtu.be/hacEQHHhu2Q?t=408)), plus per-layer embeddings. That gives 841 MB of weights ([6:59](https://youtu.be/hacEQHHhu2Q?t=419)), about 2 GB of active RAM with runtime and KV cache ([7:12](https://youtu.be/hacEQHHhu2Q?t=432)), so a 4 GB+ device is the rule of thumb.
  - Speeds:

    | Device | Prefill | Decode |
    |---|---|---|
    | Raspberry Pi ([7:46](https://youtu.be/hacEQHHhu2Q?t=466)) | — | 7.6 tok/s (MTP adds ~2×) |
    | Jetson Orin Nano (captioned "RN Nano", [7:58](https://youtu.be/hacEQHHhu2Q?t=478)) | — | up to ~24 tok/s with their toolchain |
    | Qualcomm IoT board NPU ([8:10](https://youtu.be/hacEQHHhu2Q?t=490)–[8:22](https://youtu.be/hacEQHHhu2Q?t=502)) | almost 4,000 tok/s | 31 tok/s |

  - Gemma 4 images take about 500 tokens at medium resolution and 1,120 at high ([8:38](https://youtu.be/hacEQHHhu2Q?t=518)–[8:41](https://youtu.be/hacEQHHhu2Q?t=521)). That allows about three high-res frames a second.
  - Tools: the AI Edge Gallery app for iOS and Android ([9:52](https://youtu.be/hacEQHHhu2Q?t=592)), fully open source.
  - Robot demo video: an Open Duck Mini v2 robot (captioned "open doc mini v2", [10:26](https://youtu.be/hacEQHHhu2Q?t=626)) built by a DeepMind engineer captioned "Zavier". The Jetson version is real-time; the Raspberry Pi version works but is much slower.
- **Why tiny** ([11:40](https://youtu.be/hacEQHHhu2Q?t=700)–[12:50](https://youtu.be/hacEQHHhu2Q?t=770)): small models are still too big for older laptops and consumer edge devices, and for responsiveness. Often the model is "one tiny thing in a corner", and they also need a tiny model "for system health" ([12:35](https://youtu.be/hacEQHHhu2Q?t=755)). Tiny means roughly 50M–500M parameters ([12:44](https://youtu.be/hacEQHHhu2Q?t=764)–[12:48](https://youtu.be/hacEQHHhu2Q?t=768)), under 2 GB of RAM.
- **Tiny playbook:**
  - Off-the-shelf fixed-task models for ASR, vision and embeddings, e.g. Apple FastVLM at 0.5B running fast on Android ([13:39](https://youtu.be/hacEQHHhu2Q?t=819)).
  - Or fine-tune: Gemma 3 from 270M ([14:37](https://youtu.be/hacEQHHhu2Q?t=877)) and FunctionGemma with extra function-calling pre-training ([14:42](https://youtu.be/hacEQHHhu2Q?t=882)–[14:44](https://youtu.be/hacEQHHhu2Q?t=884)). On a Raspberry Pi this jumps to "45 tokens per second" ([15:01](https://youtu.be/hacEQHHhu2Q?t=901)).
  - **Mobile actions** demo ([15:13](https://youtu.be/hacEQHHhu2Q?t=913)–[16:00](https://youtu.be/hacEQHHhu2Q?t=960)): text in, function calls out, across about 10 functions at over 86% reliability ([15:19](https://youtu.be/hacEQHHhu2Q?t=919)–[15:25](https://youtu.be/hacEQHHhu2Q?t=925)). Put ASR in front and you get **voice-to-function-calling**, which suits devices with hard settings menus.
  - Recipe: pick a base model, check performance and footprint, then generate synthetic data. The Mobile Actions dataset is on Hugging Face ([16:41](https://youtu.be/hacEQHHhu2Q?t=1001)). In his experience, 10,000 to 10 million synthetic samples ([16:52](https://youtu.be/hacEQHHhu2Q?t=1012)) suffice for very high reliability.
  - Summarization and proofreading fine-tunes match or beat 2–4B models while being smaller and faster ([17:09](https://youtu.be/hacEQHHhu2Q?t=1029)–[17:38](https://youtu.be/hacEQHHhu2Q?t=1058)).
- **In production:**
  - A subscription-free voice dictation app ([17:56](https://youtu.be/hacEQHHhu2Q?t=1076)): all local, with filler-word cleanup and personal word biasing. It runs an ASR engine plus a text "policing" (likely polishing) engine ([18:27](https://youtu.be/hacEQHHhu2Q?t=1107)), both fine-tuned tiny Gemma models of a few hundred million parameters. It's on iOS.
  - Chrome built-in summarization and proofreading APIs in developer preview, delivered by tiny models for wider reach ([19:08](https://youtu.be/hacEQHHhu2Q?t=1148)–[19:09](https://youtu.be/hacEQHHhu2Q?t=1149)).
- **Takeaways** ([19:20](https://youtu.be/hacEQHHhu2Q?t=1160)–[20:00](https://youtu.be/hacEQHHhu2Q?t=1200)): small LLMs are easy, especially on NPUs. Tiny models reach far more devices, and voice-to-function-calling is now robust with enough synthetic data.

## Architecture
```mermaid
flowchart LR
  V[Voice] --> ASR[Tiny ASR model]
  ASR --> TXT[Text]
  TXT --> FG[Fine-tuned FunctionGemma 270M]
  FG --> FC[Function call e.g. Wi-Fi off, calendar]
  SYN[Synthetic data 10k to 10M samples] --> FT[Fine-tune]
  BASE[Base tiny model] --> FT --> FG
  Q[Mixed 2, 4, 8 bit quantization] --> FG
```

## Q&A
- One question ([20:26](https://youtu.be/hacEQHHhu2Q?t=1226)), on the broader ambitions for tiny models. He wants to generalize voice-to-function-calling, have agents generate the synthetic data so the journey is easier, and build faster vision models (e.g. segmentation, [21:08](https://youtu.be/hacEQHHhu2Q?t=1268)).
- The host cuts further Q&A for time. He will be at the DeepMind booth, 4–5 (captioned).

## Evidence
These are speed and memory figures from Google's own runtime, plus one reliability figure (86%). No eval methodology is described for the 86%.

## Lessons
- DRAM cost now drives model choice.
- Fine-tuning a single-task tiny model on synthetic data beats prompting a bigger one for scale and reach.
- Measure prefill and decode per target device.

## Quotes
- "we are going to need tiny models" ([0:26](https://youtu.be/hacEQHHhu2Q?t=26))
- "the lower end of the LLM spectrum is a lot less studied" ([4:33](https://youtu.be/hacEQHHhu2Q?t=273))

## Our analysis: layered context for Mahdi
- **Beginner:** small, specialised AI can run on a phone or a robot without the internet, if you train it for one job.
- **Practitioner:** the synthetic-data range (10k–10M) and the 2.9-bit mixed quantization are concrete planning anchors.
- **Reliable AI:** single-task fine-tunes trade generality for predictability, which is a reliability strategy in itself.
- **Batch fit:** the agents angle is function calling on device. It isn't really a browser talk.

## Key concepts
[[Tiny language models]] · [[Edge AI]] · [[Quantization]] · [[Function calling]] · [[Synthetic data fine-tuning]] · [[Gemma]]

## Open questions
- How was the 86% measured, and how does it vary with ASR errors?

## References
- Talk: https://www.youtube.com/watch?v=hacEQHHhu2Q
- AI Edge Gallery app, Mobile Actions dataset (Hugging Face), FunctionGemma (named)
