---
title: "OpenClaw in Your Hand: Building a Physical AI Terminal"
speaker: ["Lech Kalinowski"]
company: Callstack
date: 2026-06-28
url: https://www.youtube.com/watch?v=akk6KRlcwW4
batch: "Self-Improving Agents"
format: talk with recorded device demo video (~24.5 min, no Q&A)
tags: [hardware, openclaw, esp32, e-paper, oled, local-llm, dgx-spark, rpg, maker]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Self-Improving Agents]]

# OpenClaw in Your Hand: Building a Physical AI Terminal — Lech Kalinowski (Callstack)

**Identity:**
- Self-stated: "My name is Lech Kalinowski" ([1:58](https://youtu.be/akk6KRlcwW4?t=118)). He holds "a PhD in physics" ([2:01](https://youtu.be/akk6KRlcwW4?t=121)).
- He says he works at "Kostak" (captioned), in a "technological incubator" ([24:19](https://youtu.be/akk6KRlcwW4?t=1459)–[24:22](https://youtu.be/akk6KRlcwW4?t=1462)). The metadata gives Callstack.

**Caption problems,** flagged and not corrected:
- DJX park / DGX Park means DGX Spark.
- open claw / open close means OpenClaw.
- "GPT 120 billion" ([9:10](https://youtu.be/akk6KRlcwW4?t=550)) is likely gpt-oss-120b.
- "130 comments" ([16:35](https://youtu.be/akk6KRlcwW4?t=995)) likely means commits.
- "Two deep displays" ([16:41](https://youtu.be/akk6KRlcwW4?t=1001)) is unclear, likely "two displays".
- "For worlds" means four worlds.

**Batch fit:** the talk isn't about self-improving agents. It's a hardware and agent-terminal project, and the note records that rather than forcing the theme.

**Coverage:** all 499 available caption segments (0:02–24:32) were read.
- From 18:14 to 23:10 the captions are sparse, with nine caption-free stretches of 10 s or more, e.g. 18:14–18:41 and 20:12–20:40. That's during the device demo video. The captions don't show what happens there; we didn't check the audio or video.
- The hardware photos and architecture diagram are on slides only.

## TL;DR
- **Hook:** a fictional story of finding an '80s-style device in his "basement" ([0:11](https://youtu.be/akk6KRlcwW4?t=11)) that answers "Who am I?" ([1:20](https://youtu.be/akk6KRlcwW4?t=80)) in natural language. The real goal was a physical, AI-native device.
- **Origin:** a "remote controller" for his OpenClaw instance on a DGX Spark ([2:19](https://youtu.be/akk6KRlcwW4?t=139)). Text first.
- **Dual-display design:**
  - "electronic paper" ([3:08](https://youtu.be/akk6KRlcwW4?t=188)) is good for reading but slow to update.
  - A small one-colour "OLED" ([3:37](https://youtu.be/akk6KRlcwW4?t=217)) acts as the live typing surface. Pressing enter renders to the bistable e-paper.
- **System with "four classes"** ([4:55](https://youtu.be/akk6KRlcwW4?t=295)): an internal shell (settings, Wi-Fi), assist control, and "RPG mode" ([5:22](https://youtu.be/akk6KRlcwW4?t=322)).
  - **Rendering:** "fixed static buffers" of one-bit images ([6:50](https://youtu.be/akk6KRlcwW4?t=410)). Pages live in pre-allocated memory, with no markdown engine and "no malloc" on the MCU ([7:09](https://youtu.be/akk6KRlcwW4?t=429)).
  - **Hardware:** an "ESP32 dual-core microcontroller" ([7:59](https://youtu.be/akk6KRlcwW4?t=479)), OLED, keyboard, encoder and power supply. A careful power-management design was needed after he managed to "blow up" two displays ([7:39](https://youtu.be/akk6KRlcwW4?t=459)).
- **Backend:**
  - "vault firmware" on the terminal ([8:40](https://youtu.be/akk6KRlcwW4?t=520)) plus a large backend that handles OpenClaw agent work and the LLM.
  - The model is an open-source "GPT 120 billion" ([9:10](https://youtu.be/akk6KRlcwW4?t=550)) served with "TensorRT" ([9:22](https://youtu.be/akk6KRlcwW4?t=562)) behind an "OpenAI style" proxy ([9:28](https://youtu.be/akk6KRlcwW4?t=568)). Not all open models match the OpenAI API style.
  - Example: "write a Java example" ([10:13](https://youtu.be/akk6KRlcwW4?t=613)) and store it locally, done by OpenClaw.
- **Field notes and lessons:**
  - Software "I2C" ([10:37](https://youtu.be/akk6KRlcwW4?t=637)) can work without extra pull-ups ([10:54](https://youtu.be/akk6KRlcwW4?t=654)).
  - "GPIO 13" ([11:01](https://youtu.be/akk6KRlcwW4?t=661)) failed silently, so he moved ports.
  - The "regulator" ([11:28](https://youtu.be/akk6KRlcwW4?t=688)) killed display parts, and replacements took weeks.
  - A cheap encoder gave "rotational noise" ([11:55](https://youtu.be/akk6KRlcwW4?t=715)), fixed with pull-ups and capacitors.
- **RPG mode (his favourite):**
  - He had "never played" tabletop RPGs ([12:28](https://youtu.be/akk6KRlcwW4?t=748)), so he built text RPGs with NPCs, memory and mood.
  - "four different worlds" ([13:42](https://youtu.be/akk6KRlcwW4?t=822)): cyberpunk, a "Witcher"-like fantasy ([13:51](https://youtu.be/akk6KRlcwW4?t=831)) and deep-space "void". Generated images are converted to one-bit matrices.
- **Robustness:** "bulletproof" ([14:50](https://youtu.be/akk6KRlcwW4?t=890)). If the OLED fails, the e-paper still works. If the keyboard fails, there's the encoder. If Wi-Fi fails, there's the local shell.
- **Market:** he sees a niche ([4:23](https://youtu.be/akk6KRlcwW4?t=263)) for quiet, distraction-free devices, and filed a provisional patent ([16:14](https://youtu.be/akk6KRlcwW4?t=974)).
- **Numbers:**
  - "130 comments" (commits) over "around 3 months" ([16:35](https://youtu.be/akk6KRlcwW4?t=995))
  - two displays, four modes, four worlds
  - "16 classes" ([16:51](https://youtu.be/akk6KRlcwW4?t=1011))
  - a single "Lithium polymer cell" ([17:11](https://youtu.be/akk6KRlcwW4?t=1031))
- **Takeaways:** "Keep the model of the metal" ([17:29](https://youtu.be/akk6KRlcwW4?t=1049)), i.e. off the MCU, since no LLMs run on tiny MCUs yet. "try narrative" ([17:42](https://youtu.be/akk6KRlcwW4?t=1062)): context matters.
- **Demo video (captions sparse):** boot, Wi-Fi, help and tutorial, an OpenClaw query of DGX Spark "disk space" ([19:55](https://youtu.be/akk6KRlcwW4?t=1195)), then world and character selection with generated content.
- **Punchline:** the quiet text game uses "the most advanced Nvidia" chip ([23:24](https://youtu.be/akk6KRlcwW4?t=1404)). It's really "about the Game Boy" ([24:03](https://youtu.be/akk6KRlcwW4?t=1443)), a device to play with LLMs.

## Architecture
```mermaid
flowchart LR
  KB[Keyboard and encoder] --> MCU[ESP32 dual core, static 1-bit buffers]
  MCU --> OLED[OLED live surface]
  MCU --> EP[E-paper bistable output]
  MCU -->|Wi-Fi| BE[Backend]
  BE --> OC[OpenClaw agent]
  BE --> PX[OpenAI style proxy]
  PX --> LLM[Open 120B model on TensorRT, DGX Spark]
```

## Evidence
- A working prototype is shown in photos and a recorded video.
- There are no performance numbers beyond the hardware counts.

## Lessons
- Keep the model off the device. Thin, robust clients with fallbacks win.
- Hardware-level failure modes (silent GPIO, regulators) dominate hobby AI devices.

## Quotes
- "Keep the model of the metal" ([17:29](https://youtu.be/akk6KRlcwW4?t=1049))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Beginner:** a homemade pocket terminal that talks to a big AI running on a desktop.
- **Relevance:** the link to self-improving agents is weak. It's included here because the category mapping puts it here.

## Key concepts
[[OpenClaw]] · [[E-paper interfaces]] · [[ESP32]] · [[Local LLM serving]] · [[AI-native devices]] · [[Generative games]]

## Open questions
- Battery life and latency figures weren't given.

## References
- Talk: https://www.youtube.com/watch?v=akk6KRlcwW4
