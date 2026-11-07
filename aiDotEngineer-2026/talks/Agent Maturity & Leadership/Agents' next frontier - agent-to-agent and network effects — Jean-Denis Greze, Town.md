---
title: "Agents' next frontier: agent-to-agent and network effects"
speaker: ["Jean-Denis Greze"]
company: Town
date: 2026-09-03
url: https://www.youtube.com/watch?v=REascnFlq_8
batch: "Agent Maturity & Leadership"
format: talk (~21 min, slides, no Q&A in captions)
tags: [agent-to-agent, information-silos, privacy, context-engineering, shared-wiki, policy-llm, auto-mode]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Maturity & Leadership]]

# Agents' next frontier: agent-to-agent and network effects — Jean-Denis Greze (Town)

Self-identified as Jean-Denis, CTO at Town, previously CTO at Plaid for 7 years and at Dropbox (see [0:30](https://youtu.be/REascnFlq_8?t=30)); surname per metadata. Builds assistant agents for non-engineers. "energetic search" ≈ agentic search; "claw land" ≈ OpenClaw-style personal agents (our gloss); "scale" ≈ skill. Forecasts (e.g. policy LLMs within 6 months) are his. **Coverage:** all 671 available caption segments read (0:01–21:16); caption-free 0:01–0:12 and 20:57–21:13 (music/applause), cause unknown, audio not checked. Slides not seen.

## TL;DR
- Reframe: most LLM systems are "just a search" problem ([1:22](https://youtu.be/REascnFlq_8?t=82)) — get the right information into the context window before the call that matters; evolution manual → RAG → "agentic search" ([2:04](https://youtu.be/REascnFlq_8?t=124)).
- Ideal: "one agent" ([2:39](https://youtu.be/REascnFlq_8?t=159)) with all the world's information. Like the "Coase theorem" ([3:21](https://youtu.be/REascnFlq_8?t=201)), privacy/security are the transaction costs. Test of a multi-agent system: how well it approximates that ideal.
- "five strategies" ([4:12](https://youtu.be/REascnFlq_8?t=252)):
  1. Access within a "trust boundary" ([4:26](https://youtu.be/REascnFlq_8?t=266)) — shared family agent over both spouses' email; HR-team agent. Popular with IT/security but just "a new silo" ([5:45](https://youtu.be/REascnFlq_8?t=345)); doesn't improve with models or need fewer humans.
  2. Privacy-trading tools — e.g. a tool over everyone's Gmail returning only a "relationship strength" score ([6:55](https://youtu.be/REascnFlq_8?t=415)) for who knows Acme's CFO; letting colleagues "draft emails" in your inbox ([7:55](https://youtu.be/REascnFlq_8?t=475)). Manual to design and explain.
  3. A "shared silo" ([8:52](https://youtu.be/REascnFlq_8?t=532)) — shared skills, wikis; best version a "sweeper AI" ([10:01](https://youtu.be/REascnFlq_8?t=601)) in each private silo that, per policy, pushes shareable info to shared spaces, either asking a human or with an LLM enforcing policy; expects this in "10, 50 person" high-trust companies ([11:28](https://youtu.be/REascnFlq_8?t=688)) soon, not Fortune 500.
  4. Humans as conduit (classic A2A) — spams e.g. a "100-person" company ([12:25](https://youtu.be/REascnFlq_8?t=745)).
  5. "black box" ([12:47](https://youtu.be/REascnFlq_8?t=767)) — an untraced LLM sees all silos, finds the "20 people" connected ([13:55](https://youtu.be/REascnFlq_8?t=835)), picks Bob, and asks only Bob to approve the disclosure. Risks: inference leaks like "connected to a recruiter" ([15:11](https://youtu.be/REascnFlq_8?t=911)).
- Bet with "immediate ROI" ([15:34](https://youtu.be/REascnFlq_8?t=934)): AI-maintained shared wiki. Problems: "prompt injection" in silos ([15:55](https://youtu.be/REascnFlq_8?t=955)); poisoned memory — his wiki still calls his agent "Apex" though renamed "Ivy" ([16:25](https://youtu.be/REascnFlq_8?t=985)–[16:29](https://youtu.be/REascnFlq_8?t=989)); wrong disclosures; it can't be a true black box — someone must "audit" ([17:17](https://youtu.be/REascnFlq_8?t=1037)).
- Frontier is auto, like coding's "auto mode" ([17:39](https://youtu.be/REascnFlq_8?t=1059)): define a "low sensitivity zone" ([18:56](https://youtu.be/REascnFlq_8?t=1136)) for LLM decisions, which grows with models. Open: cross-company agents, e.g. "investment banks" sharing for lending ([20:08](https://youtu.be/REascnFlq_8?t=1208)). Personal unease: "do I trust the future where agents make" all privacy decisions ([20:41](https://youtu.be/REascnFlq_8?t=1241)).

## Architecture
```mermaid
flowchart LR
  Q[User question] --> BB[Black box LLM across silos]
  S1[Private silo A] --> BB
  S2[Private silo B] --> BB
  SW[Sweeper AI with policy] --> SH[Shared wiki or skills]
  S1 --> SW
  SH --> BB
  BB --> AP[Ask only data owner to approve disclosure]
  AP --> ANS[Answer]
  AUD[Audit access] --> BB
```

## Evidence
- Thought experiments and anecdotes; no deployment metrics.

## Lessons
- Design for a growing auto-approved low-sensitivity zone; keep human approval at disclosure points; audit.

## Quotes
- "do I trust the future where agents make" all the decisions about privacy ([20:41](https://youtu.be/REascnFlq_8?t=1241)) — partial.

## Q&A
None in captions.

## Our analysis: layered context for Mahdi
- Reliable AI: strong framing of A2A as privacy/disclosure engineering; memory poisoning anecdote is memorable.
- Software factories: shared skills/wikis as organizational memory.

## Key concepts
[[Agent-to-agent]] · [[Information silos]] · [[Sweeper agent]] · [[Black box disclosure]] · [[Memory poisoning]] · [[Low sensitivity zone]]

## Open questions
- How is the "black box" audited without becoming a new silo of total access?

## References
- Talk: https://www.youtube.com/watch?v=REascnFlq_8
