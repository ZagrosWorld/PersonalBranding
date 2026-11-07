---
title: "We Built an AI Support Agent That Resolves 80% of Tickets"
speaker: ["Matt Lawler"]
company: AssemblyAI
date: 2026-10-04
url: https://www.youtube.com/watch?v=pyvRID_CZZU
batch: "Claude Agent SDK & Production Agents"
format: "talk with live voice demo (~16 min, no Q&A)"
tags: [support-agent, claude-agent-sdk, forward-deployed-engineering, voice-agents, dogfooding]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Claude Agent SDK & Production Agents]]

# We Built an AI Support Agent That Resolves 80% of Tickets — Matt Lawler (AssemblyAI)

The name comes from the captions ("my name is Matt Lawler" [0:35](https://youtu.be/pyvRID_CZZU?t=35)); metadata lists only AssemblyAI. He is a "forward deployed" engineer ([0:37](https://youtu.be/pyvRID_CZZU?t=37)). Captions write "FTE" for FDE. **Coverage:** all 510 available caption segments read (0:00–16:16). Caption-free stretches: 0:00–0:13, 12:51–13:06 (during the demo, between the question and the agent's "One sec" reply) and 16:00–16:16. Cause unknown, not audio-checked. No Q&A.

## TL;DR
- AssemblyAI trains speech-to-text models (e.g. it powers "Fireflies" transcripts [1:28](https://youtu.be/pyvRID_CZZU?t=88)) and has a voice-agent API. It sees about a "thousand API" signups a day ([2:14](https://youtu.be/pyvRID_CZZU?t=134)), and he says he was until recently the only onboarding engineer. Advice: "automate yourself out of a job" ([4:00](https://youtu.be/pyvRID_CZZU?t=240)).
- Off-the-shelf docs bot: about "10%" resolution ([4:41](https://youtu.be/pyvRID_CZZU?t=281)), still "900" tickets a day ([4:50](https://youtu.be/pyvRID_CZZU?t=290)). No access to prompt, tools or RAG; the vendor said "it's on the road map" ([5:12](https://youtu.be/pyvRID_CZZU?t=312)).
- "Joey" ([5:22](https://youtu.be/pyvRID_CZZU?t=322)) handles chat, contact-sales and the support alias. Metrics are tracked in "Pylon" ([5:45](https://youtu.be/pyvRID_CZZU?t=345)). Built on the Claude "agent SDK" ([5:53](https://youtu.be/pyvRID_CZZU?t=353)): file system, code, tools.
  - Docs synced as local markdown, "Voyage" embeddings ([6:57](https://youtu.be/pyvRID_CZZU?t=417)) plus agentic file search, deployed on "railway" ([7:22](https://youtu.be/pyvRID_CZZU?t=442)).
  - A fix is live "within 30 seconds" ([7:37](https://youtu.be/pyvRID_CZZU?t=457)), even mid-conversation.
  - A "30,000 line" CLAUDE.md of guardrails ([11:37](https://youtu.be/pyvRID_CZZU?t=697)), updated after bad conversations, in a "Docker" container ([11:55](https://youtu.be/pyvRID_CZZU?t=715)).
- Results (self-reported): "10% to 80%" end-to-end resolution in the first week ([8:09](https://youtu.be/pyvRID_CZZU?t=489)) for about "$700 a month" ([8:17](https://youtu.be/pyvRID_CZZU?t=497)). It covers "100%" of inbound ([8:40](https://youtu.be/pyvRID_CZZU?t=520)), since humans are reachable only through Joey, and "escalates 20%" ([8:42](https://youtu.be/pyvRID_CZZU?t=522)) for rate changes, opt-outs, agreements and legal.
  - Escalations become an automation backlog, e.g. "BAA" links ([9:05](https://youtu.be/pyvRID_CZZU?t=545)); you can "negotiate" pricing ([9:12](https://youtu.be/pyvRID_CZZU?t=552)).
- "dog food" ([9:33](https://youtu.be/pyvRID_CZZU?t=573)): voice mode over one "websocket" ([10:24](https://youtu.be/pyvRID_CZZU?t=624)) chaining STT, LLM and TTS. Demo: a medical-scribe BAA question answered by voice, mentioning a "HIPPA" BAA ([13:11](https://youtu.be/pyvRID_CZZU?t=791)) and the training opt-out. "24/7" ([14:05](https://youtu.be/pyvRID_CZZU?t=845)).

## Architecture
```mermaid
flowchart LR
  U[Customer chat email voice] --> J[Joey on Claude Agent SDK]
  DOCS[Docs repo synced to markdown] --> J
  V[Voyage embeddings retrieval] --> J
  MD[30000 line CLAUDE md guardrails] --> J
  J --> P[Pylon tickets and memory]
  J --> ESC[Escalate 20 percent to humans]
  BAD[Bad conversation in Slack] --> PRX[PR then Railway deploy 30 s]
  PRX --> J
  VA[Voice agent API STT LLM TTS] --> J
```

## Evidence
- The headline metric is self-reported with no definition of "resolved", although he argues it is not a filtered subset. One simulated local voice demo.

## Lessons
- Owning prompt, tools and retrieval allows fast iteration. Treat escalations as a backlog. Dogfood the product you sell.

## Quotes
- "automate yourself out of a job" ([4:00](https://youtu.be/pyvRID_CZZU?t=240))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Reliable AI:** "resolved" without a human may include wrong answers the customer didn't contest. A 30,000-line instruction file is a maintenance risk. Still a strong small-team case study with real costs.
- **Library angle:** maps directly onto reference-desk triage with docs as the collection.

## Key concepts (prospective pages)
[[Support agent]] · [[Forward deployed engineering]] · [[Escalation as backlog]] · [[Docs as local markdown]] · [[Dogfooding]] · [[Voice agent pipeline]]

## Open questions
- How is resolution measured, and how often do the 80% reopen?

## References
- Talk: https://www.youtube.com/watch?v=pyvRID_CZZU
