---
title: "Wearing the Agent: From Group Chats to Glasses"
speaker: ["Sai Krishna Rallabandi"]
company: "unknown (not stated in metadata or captions)"
date: 2026-07-29
url: https://www.youtube.com/watch?v=s67bE2Ur3bY
batch: "Agent Context Management & Simulation"
format: "talk (~19 min, slides, no Q&A)"
tags: [group-agents, wearables, prompt-injection, memory-curation, privacy, lora-adapters]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Context Management & Simulation]]

# Wearing the Agent: From Group Chats to Glasses — Sai Krishna Rallabandi

Captions say "I'm Sai Krishna" ([0:16](https://youtu.be/s67bE2Ur3bY?t=16)); the surname comes from metadata. Affiliation unknown. Caption uncertainties:
- "jetou" ([6:00](https://youtu.be/s67bE2Ur3bY?t=360)), a figure from Indian mythology; exact name unknown.
- "regax" means regex, "auto rators" autoraters, "Laura" LoRA, "robata" probably RoBERTa.
- Paper titles are as captioned, unverified.

**Coverage:** all 447 available caption segments read (0:01–19:06). Caption-free stretches: 0:01–0:13 and 18:46–19:06 (music in the surrounding captions); cause unknown, not audio-checked. No Q&A.

## TL;DR
- Single-user agents can be built "in an afternoon" ([1:10](https://youtu.be/s67bE2Ur3bY?t=70)). Today's agents serve a customer of "size one" ([1:35](https://youtu.be/s67bE2Ur3bY?t=95)); the next will serve groups, run on "glasses" ([2:10](https://youtu.be/s67bE2Ur3bY?t=130)), and be always on.
- His agent "Judith" ([2:48](https://youtu.be/s67bE2Ur3bY?t=168)) ran with friends and family for "8 months" ([2:57](https://youtu.be/s67bE2Ur3bY?t=177)). Examples:
  - It chose to "DM" instead of answering in a group, for privacy ([3:18](https://youtu.be/s67bE2Ur3bY?t=198)).
  - Syncing "calendars" ([3:29](https://youtu.be/s67bE2Ur3bY?t=209)).
  - Noticing "light sleep" ([3:44](https://youtu.be/s67bE2Ur3bY?t=224)).
  - Speaking through the glasses rather than the "car" speakers ([4:04](https://youtu.be/s67bE2Ur3bY?t=244)).
  - Curating long threads.
  - Tutoring his "three-year-old" ([4:34](https://youtu.be/s67bE2Ur3bY?t=274)).
  - He cites group-agent trials over the last "6 to 8 months" ([5:06](https://youtu.be/s67bE2Ur3bY?t=306)).
- **Security ("jetou")**: "we can't secure an agentic system" like an LLM ([6:06](https://youtu.be/s67bE2Ur3bY?t=366)). The surface includes web pages, group screenshots ([7:02](https://youtu.be/s67bE2Ur3bY?t=422)), GitHub issues and emails.
  - Papers cited: a "runtime skill audit" ([8:14](https://youtu.be/s67bE2Ur3bY?t=494)) and skills that "collide" ([8:24](https://youtu.be/s67bE2Ur3bY?t=504)). An "OCR" plus reporting skill pair ([8:01](https://youtu.be/s67bE2Ur3bY?t=481)) leaks "PII" ([8:52](https://youtu.be/s67bE2Ur3bY?t=532)). He claims about "90%" of attacks show this ([9:08](https://youtu.be/s67bE2Ur3bY?t=548)).
  - Defense:
    - Guard at the action boundary deterministically ([9:30](https://youtu.be/s67bE2Ur3bY?t=570)), with a "three class" scheme ([9:58](https://youtu.be/s67bE2Ur3bY?t=598)): allow, needs approval, block.
    - Then a "Lora" fine-tuned SLM ([10:21](https://youtu.be/s67bE2Ur3bY?t=621)) separating the data channel from instructions. Benchmarked on "inspect agent" ([11:01](https://youtu.be/s67bE2Ur3bY?t=661)): the naive approach is about a "coin flip" ([11:10](https://youtu.be/s67bE2Ur3bY?t=670)). Dotted-letter obfuscation ([11:24](https://youtu.be/s67bE2Ur3bY?t=684)) beats regex.
    - "hill climbing" on a model ([12:07](https://youtu.be/s67bE2Ur3bY?t=727)).
- **Memory**: "memory is what the agent becomes" ([12:47](https://youtu.be/s67bE2Ur3bY?t=767)).
  - Extract "atomic" facts ([13:56](https://youtu.be/s67bE2Ur3bY?t=836)) instead of compacting everything. "auto rators" ([14:12](https://youtu.be/s67bE2Ur3bY?t=852)) for extraction, hierarchy, "temporal" relevance ([14:30](https://youtu.be/s67bE2Ur3bY?t=870)) and retrieval.
  - A relevance scorer per the paper "learning what not to forget" ([15:18](https://youtu.be/s67bE2Ur3bY?t=918)), scoring "continually" ([15:23](https://youtu.be/s67bE2Ur3bY?t=923)).
  - Injection must respect "KV caches" ([16:01](https://youtu.be/s67bE2Ur3bY?t=961)).
- **Privacy and routing**: a shared assistant is "a new social" contract ([16:44](https://youtu.be/s67bE2Ur3bY?t=1004)). Groceries are benign, "salary" or health is private ([17:01](https://youtu.be/s67bE2Ur3bY?t=1021)).
  - A shared memory with per-user LoRA "adapters" ([17:29](https://youtu.be/s67bE2Ur3bY?t=1049)) bakes in permissions (cites a "user as an engram" paper, [17:43](https://youtu.be/s67bE2Ur3bY?t=1063)).
  - Agents are "over proact" (overproactive) ([17:56](https://youtu.be/s67bE2Ur3bY?t=1076)); a "robata" classifier ([18:12](https://youtu.be/s67bE2Ur3bY?t=1092)) for when to speak is in progress.

## Architecture
```mermaid
flowchart LR
  IN[Group messages web email screenshots] --> AG[Group agent Judith]
  AG --> GUARD[Action boundary guard rules plus LoRA SLM]
  GUARD --> ACT[Allowed actions]
  AG --> MEM[Atomic fact memory relevance scorer]
  MEM --> ADP[Per user LoRA adapters permissions]
  AG --> ROUTE[Speak or DM classifier]
  ROUTE --> OUT[Group chat DM or glasses]
```

## Evidence
- Personal deployment anecdotes. The security figures come from cited papers and his own benchmark, without detail.

## Lessons
- Guard at action time, not input time. Curate group memory as atomic facts. Context determines privacy.

## Quotes
- "memory is what the agent becomes" ([12:47](https://youtu.be/s67bE2Ur3bY?t=767))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Reliable AI:** Baking permissions into per-user adapters is unconventional and hard to audit compared with explicit access control. Treat it as research.
- **Library angle:** contextual-integrity privacy (same data, different room) is core to library ethics.

## Key concepts (prospective pages)
[[Group agents]] · [[Action-boundary guard]] · [[Data-instruction channel separation]] · [[Atomic fact memory]] · [[Contextual privacy]] · [[When to speak]]

## Open questions
- What are the exact paper references, and the numbers on the inspect benchmark?

## References
- Talk: https://www.youtube.com/watch?v=s67bE2Ur3bY
