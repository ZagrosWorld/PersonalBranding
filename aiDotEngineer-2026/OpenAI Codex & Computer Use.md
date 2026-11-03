---
tags: [ai-engineer, agents, codex, computer-use, gtm, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 27
parent: Agents in Production
videos: 11
notebook: 76973890-6926-4e94-9a69-19cb82718384
updated: 2026-11-03
---

# OpenAI Codex & Computer Use

## TL;DR
- Codex adds computer use, handoff, compaction, heartbeats.
- Fast models make validation cheap; don't skip it.
- GTM becomes systems engineering.

## Key ideas
1. **Harness.** Related: [[Harness Engineering & Agent Surfaces]].
2. **GTM.** Related: [[GTM & Event-Driven Agents]].

```mermaid
flowchart LR
  Ctx[Slack/Linear/Notion] --> Codex --> Comp[Compaction] --> HB[Heartbeat wake] --> Codex
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Gemini wrote "Sarah Chang" for Sarah Chieng; two mappings inferred.

### [OpenAI Codex Masterclass](https://www.youtube.com/watch?v=MhHEGMFCEB0)
- **Speaker:** Vaibhav Srivastav & Katia Gil Guzman · **Date:** 2026-04-29
- *Matched to this video by inference.*
- Compaction keeps long threads coherent; heartbeats wake threads for recurring tasks.
- **Keywords:** compaction, heartbeats

### [Fast Models Need Slow Developers](https://www.youtube.com/watch?v=TeGsFFNqRLA)
- **Speaker:** Sarah Chieng, Cerebras · **Date:** 2026-05-22
- Huge parallel swarms without validation create debt; at ~1,200 tok/s validation becomes nearly free.
- **Keywords:** fast inference

### [GTM Is You](https://www.youtube.com/watch?v=G6IlDzj8OjA)
- **Speaker:** Victoria Melnikova, Evil Martians · **Date:** 2026-07-07
- *Matched to this video by inference.*
- Founders should lean into quirks; audiences crave human craft amid AI content.
- **Keywords:** founder brand

### [Computer-Use 2.0: Agents Just Got Multi-Cursor](https://www.youtube.com/watch?v=ZSQb5fzRFPw)
- **Speaker:** Francesco Bonacci, Cua · **Date:** 2026-07-15
- Not covered in the notebook answer.

### [Recursive Model Improvement](https://www.youtube.com/watch?v=q4Tr-DknG2M)
- **Speaker:** Lee Robinson, Cursor, SpaceXAI · **Date:** 2026-07-15
- Inner/outer training loops, online metrics and evals; serial training is slow, needs ambitious tasks and rubrics.
- **Keywords:** model training

### [Full Workshop: Setting Yourself Up for Success —Jason Liu, OpenAI Codex](https://www.youtube.com/watch?v=il1c1a2FufU)
- **Speaker:** not named in metadata · **Date:** 2026-07-24
- Not covered in the notebook answer.

### [We Vetted 2000 AI Skills Before They Reached Developers](https://www.youtube.com/watch?v=iKQ78wyJEXU)
- **Speaker:** Lucas Palma, Nubank · **Date:** 2026-07-29
- Not covered in the notebook answer.

### [How Codex Works](https://www.youtube.com/watch?v=shRR1e2HXMk)
- **Speaker:** Dominik Kundel, OpenAI · **Date:** 2026-08-10
- Not covered in the notebook answer.

### [AI in GTM at Notion](https://www.youtube.com/watch?v=L4I7WgiEquo)
- **Speaker:** Flora Liu · **Date:** 2026-08-26
- GTM as a distributed systems problem; Notion as shared brain for humans and agents.
- **Keywords:** GTM

### [Cooking with Codex](https://www.youtube.com/watch?v=FwiS44-xyYw)
- **Speaker:** Charlie Guo & Gabriel Chua, OpenAI · **Date:** 2026-10-06
- Record-and-replay computer use, cross-device handoff, mobile app; feed rich context from Slack, Linear, Notion.
- **Keywords:** Codex workflows

### [Building on the Codex Harness](https://www.youtube.com/watch?v=9WiBJRO84yY)
- **Speaker:** Dominik Kundel, OpenAI · **Date:** 2026-10-09
- Encourages custom harnesses; Codex app server as a primitive.
- **Keywords:** Codex harness

### Notebook sections not matched to a video
- "OpenAI community milestones" section (mini models for parallel fixes, code review/security).

## Shared themes and disagreements
- Tension: speed of swarms vs. validation.

## Glossary
| Term | Definition |
|---|---|
| Compaction | Summarizing a thread to keep context |
| Heartbeat | Periodic wake-up of an agent thread |

## Background and context
- MCP is an open-source standard for connecting AI applications to external systems, which Codex-style agents use for context ([MCP intro](https://modelcontextprotocol.io/docs/getting-started/intro)).

## References
- Videos: [MhHEGMFCEB0](https://www.youtube.com/watch?v=MhHEGMFCEB0) · [TeGsFFNqRLA](https://www.youtube.com/watch?v=TeGsFFNqRLA) · [G6IlDzj8OjA](https://www.youtube.com/watch?v=G6IlDzj8OjA) · [ZSQb5fzRFPw](https://www.youtube.com/watch?v=ZSQb5fzRFPw) · [q4Tr-DknG2M](https://www.youtube.com/watch?v=q4Tr-DknG2M) · [il1c1a2FufU](https://www.youtube.com/watch?v=il1c1a2FufU) · [iKQ78wyJEXU](https://www.youtube.com/watch?v=iKQ78wyJEXU) · [shRR1e2HXMk](https://www.youtube.com/watch?v=shRR1e2HXMk) · [L4I7WgiEquo](https://www.youtube.com/watch?v=L4I7WgiEquo) · [FwiS44-xyYw](https://www.youtube.com/watch?v=FwiS44-xyYw) · [9WiBJRO84yY](https://www.youtube.com/watch?v=9WiBJRO84yY)
- https://modelcontextprotocol.io/docs/getting-started/intro
- Gemini notebook `76973890-6926-4e94-9a69-19cb82718384`
- Index: [[README]]
