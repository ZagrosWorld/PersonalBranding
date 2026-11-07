---
title: "The Factory That Dreams: 39 AI Agents, No Framework"
speaker: ["Rushabh Doshi"]
company: Machinecraft
date: 2026-07-11
url: https://www.youtube.com/watch?v=jtzh-GBXBWc
batch: "Managed Agents & Agent Factories"
format: scripted short talk (~10 min, recorded, no Q&A)
tags: [company-brain, memory-layers, dream-cycle, multi-agent-pantheon, sales-automation, human-sends, sme-ai]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Managed Agents & Agent Factories]]

# The Factory That Dreams — Rushabh Doshi (Machinecraft)

He self-identifies as Rushabh, who runs Machinecraft, a "100 people factory in India" ([0:09](https://youtu.be/jtzh-GBXBWc?t=9)). His surname comes from metadata. **Agent-count mismatch:** the title says 39 agents, but the captions say "36" ([0:16](https://youtu.be/jtzh-GBXBWc?t=16), [3:54](https://youtu.be/jtzh-GBXBWc?t=234)); the discrepancy is unresolved. The system's name is spelled Era/Ira/Eira in captions. Cost figures are his own. **Coverage:** I read all 259 available caption segments (0:00–9:51). There are no caption-free stretches of 10 s or more. No slides were seen.

## TL;DR
- Problem: three generations of customer and machine knowledge lived in "exactly three brains" ([0:50](https://youtu.be/jtzh-GBXBWc?t=50)), and staff turnover leaked it. The idea was "a twin of the company" ([1:44](https://youtu.be/jtzh-GBXBWc?t=104)).
- Domain: thermoforming machines serve "Seven totally different" buyer worlds ([2:10](https://youtu.be/jtzh-GBXBWc?t=130)).
- Ingest: "hundreds of gigabytes" of their own history ([2:35](https://youtu.be/jtzh-GBXBWc?t=155)). "We never trained a model" ([2:48](https://youtu.be/jtzh-GBXBWc?t=168)). Off-the-shelf models extract facts into chunks, vectors, and a relationship "graph" ([3:07](https://youtu.be/jtzh-GBXBWc?t=187)).
- Body modelled on "biology" ([3:29](https://youtu.be/jtzh-GBXBWc?t=209)): senses, gut, memory, dreams, and an immune system, since evolution spent "a billion years" on coherence ([3:45](https://youtu.be/jtzh-GBXBWc?t=225)).
- Why "36 agents" ([3:54](https://youtu.be/jtzh-GBXBWc?t=234)): one mega-prompt does everything badly, so the system is "a pantheon" ([4:08](https://youtu.be/jtzh-GBXBWc?t=248)).
  - Athena runs meetings, Prometheus handles sales, Plutus pricing, Hephaestus machine specs, and Vera fact-checks.
  - "Memnon" ([4:27](https://youtu.be/jtzh-GBXBWc?t=267)) guards corrections so a human fix stays fixed. The agents argue in meetings and one answer comes out.
- "Nine concrete jobs" daily ([5:13](https://youtu.be/jtzh-GBXBWc?t=313)): outbound email, account briefs, quotes, swipe outreach, dead-lead revival ("blast from the past", [5:31](https://youtu.be/jtzh-GBXBWc?t=331)), inbound replies, and fit triage.
- It all lives in "One cursor tab" ([5:47](https://youtu.be/jtzh-GBXBWc?t=347)). The stack has vector, graph and CRM databases, three model providers, and monitoring, exposed as "213 tools over one protocol" ([6:29](https://youtu.be/jtzh-GBXBWc?t=389)). Golden rule: "Eira drafts, human sends" ([6:34](https://youtu.be/jtzh-GBXBWc?t=394)).
- Memory: raw LLMs are a "goldfish" ([6:45](https://youtu.be/jtzh-GBXBWc?t=405)).
  - Layers: working memory, pinned facts, episodes, and relationship warmth.
  - A "salience gate" ([7:12](https://youtu.be/jtzh-GBXBWc?t=432)) decides what is worth remembering, and corrections win on conflict.
  - At night "it dreams" ([7:28](https://youtu.be/jtzh-GBXBWc?t=448)): it replays the day, finds contradictions, forgets stale items, and mints skills. A dream report waits each morning.
- Conscience: a "soul file" ([8:11](https://youtu.be/jtzh-GBXBWc?t=491)) built from "Jain" family-business principles ([8:13](https://youtu.be/jtzh-GBXBWc?t=493)). Cross-check sources, never speak absolutely, cite the document and date, do only your own job, report ugly truths, and nobody works alone.
- Cost: an agency quoted "230 grand" ([8:57](https://youtu.be/jtzh-GBXBWc?t=537)); they built it for "around 30" ([9:01](https://youtu.be/jtzh-GBXBWc?t=541)) and run it for "a couple of thousand" a month ([9:05](https://youtu.be/jtzh-GBXBWc?t=545)). Currency is unstated; probably USD.
- Released as "Brain OS" ([9:14](https://youtu.be/jtzh-GBXBWc?t=554)), an empty forkable skeleton, at "forkmybrain.org" ([9:46](https://youtu.be/jtzh-GBXBWc?t=586)).

## Architecture
```mermaid
flowchart LR
  H[Company history quotes emails drawings] --> G[Gut fact extraction]
  G --> VG[Vectors and relationship graph]
  VG --> M[Layered memory salience gate]
  M --> P[Pantheon of specialist agents]
  P --> AT[Athena meeting router]
  AT --> D[Draft]
  D --> HU[Human sends]
  M --> DR[Nightly dream cycle consolidate forget skills]
  DR --> M
  SO[Soul file principles] --> P
```

## Evidence
- Self-reported costs and scope. No outcome metrics such as conversion.

## Lessons
- For an SME, organised memory plus off-the-shelf models can beat training. Keep humans as the send gate.

## Quotes
- "Eira drafts, human sends." ([6:34](https://youtu.be/jtzh-GBXBWc?t=394))

## Q&A
None (recorded).

## Our analysis: layered context for Mahdi
- **Library/knowledge:** this is essentially institutional memory and knowledge organisation, close to librarianship. The salience gate and corrections-win rules are curation policies.
- **Reliable AI:** the cite-document-and-date and cross-check rules are concrete provenance norms. The 36-vs-39 mismatch is a reminder to verify claims.

## Key concepts (prospective pages)
[[Company brain]] · [[Memory layers]] · [[Dream cycle]] · [[Salience gate]] · [[Soul file]] · [[Human send gate]]

## Open questions
- How is "corrections win" enforced when a correction itself is wrong?

## References
- Talk: https://www.youtube.com/watch?v=jtzh-GBXBWc
