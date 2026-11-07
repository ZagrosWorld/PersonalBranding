---
title: "I Gave an AI Agent the Keys to My Life (Here's What Happened)"
speaker: ["Radek Sienkiewicz"]
company: "@velvetshark-com (per title); OpenClaw maintainer (per captions)"
date: 2026-05-02
url: https://www.youtube.com/watch?v=sJ2jc7leKBk
batch: "Personal Agents & Agent Consistency"
format: talk (~19 min, no Q&A in captions)
tags: [personal-agents, openclaw, obsidian, knowledge-base, memory, automation, incremental-trust]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Personal Agents & Agent Consistency]]

# I Gave an AI Agent the Keys to My Life — Radek Sienkiewicz

Introduced as Radek; says he is one of the Open Claw "maintainers" ([0:24](https://youtu.be/sJ2jc7leKBk?t=24)). Caption issues: "Open Claw"/"OpenCL"/"Open Cog" = OpenClaw; "done files" ([16:17](https://youtu.be/sJ2jc7leKBk?t=977)) likely = markdown files; "noisy nodes" ([17:01](https://youtu.be/sJ2jc7leKBk?t=1021)) likely = noisy notes (unclear). **Coverage:** all 469 available caption segments (0:07–19:23) read; no caption-free stretches ≥10 s; slides/screenshots not seen. No Q&A captioned.

## TL;DR
- Agent now reaches his email, notes, files, calendar, tools and OS — granted step by step, not one leap. Started with "just WhatsApp" ([1:53](https://youtu.be/sJ2jc7leKBk?t=113)), then Telegram, now Discord ([1:56](https://youtu.be/sJ2jc7leKBk?t=116)). Each failure: step back, fix, prevent recurrence, step forward; he credits this for avoiding bricked updates. Submitting PRs while fixing errors made him a maintainer.
- Turning point: giving it his Obsidian vault, about "3,000" notes ([5:09](https://youtu.be/sJ2jc7leKBk?t=309)) — work, personal, tasks, research, a link inbox. Normal search, "QMD search for" Obsidian ([5:59](https://youtu.be/sJ2jc7leKBk?t=359)) and workspace memory, interlinked. He recognised his setup in "Andrej Karpathy's" LLM knowledge-base tweet ([6:23](https://youtu.be/sJ2jc7leKBk?t=383)).
- Inbox workflow: a dropped link (tweet, article, video) is analysed, tagged, connected to existing notes, and related forgotten notes are surfaced.
- Nightly ("4:00 a.m.", [8:59](https://youtu.be/sJ2jc7leKBk?t=539), roughly 3–6): index, back up (worst case lose a "couple" hours, [9:24](https://youtu.be/sJ2jc7leKBk?t=564)), refresh indexes, summarise email/calendar, update OpenClaw with scripts that verify before restarting the "gateway" ([10:09](https://youtu.be/sJ2jc7leKBk?t=609)).
- Five job types (he named these on screen; captions clearly give): "ambient operations" ([11:04](https://youtu.be/sJ2jc7leKBk?t=664)), "attention filtering" ([11:23](https://youtu.be/sJ2jc7leKBk?t=683)) — e.g. "Netflix" payment failure fixed within 5 min ([12:09](https://youtu.be/sJ2jc7leKBk?t=729)), "domain renewal" ([12:17](https://youtu.be/sJ2jc7leKBk?t=737)) renewed, replies drafted into the "draft uh folder" (as captioned, [12:49](https://youtu.be/sJ2jc7leKBk?t=769)) for his approval — plus execution support/drafting/synthesis (captions run these together, [13:00](https://youtu.be/sJ2jc7leKBk?t=780)).
- Discord channels per recurring conversation type: general, inbox, consulting, video research, briefing, Instagram, YouTube, OpenClaw, and a "playground channel" ([14:20](https://youtu.be/sJ2jc7leKBk?t=860)) for testing models/memory setups — "I promote it" if it works ([14:45](https://youtu.be/sJ2jc7leKBk?t=885)).
- System: LLMs for judgment; deterministic scripts where no judgment is needed so the LLM is "skipped" ([15:17](https://youtu.be/sJ2jc7leKBk?t=917)). A "critical rules MD" ([15:30](https://youtu.be/sJ2jc7leKBk?t=930)) placed high in agent MD because rules in soul/agent files were still forgotten; memory moved from one file to a folder with "dreaming" (memory promotion, [16:07](https://youtu.be/sJ2jc7leKBk?t=967)); everything "inspectable" ([16:17](https://youtu.be/sJ2jc7leKBk?t=977)).
- Gets harder: bad memory "compounds" ([16:32](https://youtu.be/sJ2jc7leKBk?t=992)); "Brittle automations" ([16:43](https://youtu.be/sJ2jc7leKBk?t=1003)) of ~10 steps — split or guardrail; noisy notes ([17:01](https://youtu.be/sJ2jc7leKBk?t=1021)); weak boundaries.
- Takeaways: "start with one recurring pain, grow" trust incrementally ([17:30](https://youtu.be/sJ2jc7leKBk?t=1050)), build a markdown knowledge base, keep it inspectable, optimise for the "future me" ([18:03](https://youtu.be/sJ2jc7leKBk?t=1083)–[18:43](https://youtu.be/sJ2jc7leKBk?t=1123)).

## Architecture
```mermaid
flowchart LR
  U[Radek via Discord channels] --> A[OpenClaw agent]
  A --> KB[Obsidian vault about 3000 notes]
  A --> M[Memory folder with dreaming]
  A --> T[Email, calendar, files, OS tools]
  S[Deterministic scripts] --> A
  N[Nightly jobs index, backup, update] --> A
  A --> D[Drafts and alerts for approval]
```

## Evidence
- Personal anecdotes only (Netflix, domain, drafts); no metrics. Scope of access is self-reported.

## Lessons
- Expand agent permissions one workflow at a time; promote from a playground; push non-judgment steps into scripts.

## Quotes
- "start with one recurring pain, grow" ([17:30](https://youtu.be/sJ2jc7leKBk?t=1050))
- "become friends with the future me" ([18:43](https://youtu.be/sJ2jc7leKBk?t=1123))

## Q&A
None in captions.

## Our analysis: layered context for Mahdi
- Librarian lens: the inbox-to-vault flow is automated cataloguing and linking; the 3,000-note vault parallels Mahdi's Obsidian knowledge work.
- Reliable AI: incremental trust, approval drafts and verify-before-restart are practical reliability patterns; the talk does not discuss security of broad access.

## Key concepts
[[OpenClaw]] · [[Personal agents]] · [[Incremental trust]] · [[LLM knowledge base]] · [[Agent memory]] · [[Attention filtering]] · [[Ambient operations]]

## Open questions
- How are credentials and destructive actions bounded given full OS access?

## References
- Talk: https://www.youtube.com/watch?v=sJ2jc7leKBk
