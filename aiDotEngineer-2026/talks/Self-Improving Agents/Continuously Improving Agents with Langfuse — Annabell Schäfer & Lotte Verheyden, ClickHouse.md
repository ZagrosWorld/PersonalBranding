---
title: "Continuously Improving Agents with Langfuse"
speaker: ["Annabell Schäfer", "Lotte Verheyden"]
company: ClickHouse
date: 2026-10-11
url: https://www.youtube.com/watch?v=BOCjybvJYM4
batch: "Self-Improving Agents"
format: hands-on workshop (~44 min, live demo, Q&A mentioned but not captured)
tags: [langfuse, ai-engineering-loop, tracing, monitoring, online-evals, llm-as-judge, code-evaluators, coding-agent-skills, workshop]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Self-Improving Agents]]

# Continuously Improving Agents with Langfuse — Annabell Schäfer & Lotte Verheyden

**Identity:**
- The metadata lists the company as ClickHouse. In the captions, the speakers present Langfuse only. Their relationship to ClickHouse isn't stated in the captions and isn't asserted here.
- The workshop "is given by Annabelle and me" ([2:27](https://youtu.be/BOCjybvJYM4?t=147)): the first speaker is presumably Lotte, and the hand-off at about 8:00 is as L[otte] already mentioned. This attribution is inferred.
- "Mark, our founder" is present ([2:29](https://youtu.be/BOCjybvJYM4?t=149)).

**Caption problems:**
- lenfuse / lengthy / languis mean Langfuse.
- "LLM as a Dutch" ([16:48](https://youtu.be/BOCjybvJYM4?t=1008)) means LLM-as-a-judge.
- "seat" means seed.
- cudex / codeex mean Codex.

**Coverage:** all 1,062 available caption segments (0:13–44:20) were read.
- There are no caption segments at 12:13–12:28, 23:10–23:22, 32:41–32:57, 39:23–39:34 and 44:00–44:20. The cause is unknown (possibly hands-on pauses) and the audio wasn't checked.
- Questions are invited at [36:24](https://youtu.be/BOCjybvJYM4?t=2184)-ish and at the end, but no audience Q&A is captioned.
- The UI is on screen only.

## TL;DR
- **AI engineering loop:** we "really like loops" in SF ([1:02](https://youtu.be/BOCjybvJYM4?t=62)). Agents are non-"deterministic" ([1:24](https://youtu.be/BOCjybvJYM4?t=84)): the system looks healthy while the answers are wrong.
  - There are "five steps" ([3:02](https://youtu.be/BOCjybvJYM4?t=182)). Online: tracing and monitoring. Offline: datasets, experiments, evals.
  - Teams "not in high risk industries" ([4:13](https://youtu.be/BOCjybvJYM4?t=253)) can start with the online part alone. Add offline structured testing as you mature or if risk is high.
- **Tracing:** "Everything starts with your trace" ([5:20](https://youtu.be/BOCjybvJYM4?t=320)). A trace is made of nested "observations" ([5:45](https://youtu.be/BOCjybvJYM4?t=345)): LLM calls carry cost, tokens, model and prompt version; tool calls carry e.g. search queries.
- **Monitoring has three functions:**
  - aggregate metrics (cost and quality over time)
  - signal detection via user feedback
  - evals plus human annotation
  - Automatic evaluators scale, but are less likely to catch "very new or nuanced" cases ([7:40](https://youtu.be/BOCjybvJYM4?t=460)). Human feedback finds those.
- **Sample app:** "Specs, the dad IT support agent" ([8:37](https://youtu.be/BOCjybvJYM4?t=517)). Annabell built it "for my dad" ([8:43](https://youtu.be/BOCjybvJYM4?t=523)), who uses WhatsApp. Tools: support context and "search help library". Built on the OpenAI "agent SDK" ([12:37](https://youtu.be/BOCjybvJYM4?t=757)) in TypeScript. A workshop OpenAI key was shared and promised to be rotated ([11:54](https://youtu.be/BOCjybvJYM4?t=714)).
- **Evaluators built live** (after a git checkout checkpoint (as captioned), [15:55](https://youtu.be/BOCjybvJYM4?t=955)):
  - User disagreement: an LLM-as-judge template on the root agent observation, mapped via "JSON path" ([19:28](https://youtu.be/BOCjybvJYM4?t=1168)) to the message history and last user message. You'd expect only a handful of hits in "the first 500 questions" ([20:46](https://youtu.be/BOCjybvJYM4?t=1246)).
  - All-caps frustration: a "codebased" Python evaluator ([16:42](https://youtu.be/BOCjybvJYM4?t=1002)) returning a boolean ([21:08](https://youtu.be/BOCjybvJYM4?t=1268)). Variants could catch cuss words or a misspelled "brand name" ([23:33](https://youtu.be/BOCjybvJYM4?t=1413)).
  - Out-of-scope request ([27:57](https://youtu.be/BOCjybvJYM4?t=1677)): compares the system prompt with the last user message, on generations.
  - A test conversation got tagged "user disagreement true" ([27:07](https://youtu.be/BOCjybvJYM4?t=1627)). The point: design for your own failure modes, don't "copy paste" ([31:14](https://youtu.be/BOCjybvJYM4?t=1874)).
- **Coding agent analysis:**
  - Seed production traces ([32:08](https://youtu.be/BOCjybvJYM4?t=1928)), install the "lenfuse skill" and CLI ([34:00](https://youtu.be/BOCjybvJYM4?t=2040)), which expose "all APIs that we have" ([34:48](https://youtu.be/BOCjybvJYM4?t=2088)). Ask Codex to find issues, including where it's silently f[ailing] ([36:24](https://youtu.be/BOCjybvJYM4?t=2184)).
  - The report was prepared beforehand ("I'm not p hacking", [36:55](https://youtu.be/BOCjybvJYM4?t=2215)); she said "around 120 traces or it was 70" ([37:07](https://youtu.be/BOCjybvJYM4?t=2227)).
  - Findings:
    - a "silent retrieval quality failure" in search help library ([37:31](https://youtu.be/BOCjybvJYM4?t=2251)) that nobody had an eval for
    - retrieval misses raising "latency and cost" ([38:00](https://youtu.be/BOCjybvJYM4?t=2280))
    - an eval "coverage gap" ([38:10](https://youtu.be/BOCjybvJYM4?t=2290))
    - an off "prompt version" ([38:32](https://youtu.be/BOCjybvJYM4?t=2312))
  - They then asked the agent to remove the useless tool ([39:14](https://youtu.be/BOCjybvJYM4?t=2354)).
- **Wrap-up:** maintain the evaluation criteria and the dataset; "this is not a one-off" ([42:03](https://youtu.be/BOCjybvJYM4?t=2523)). The full workshop has "eight" steps ([42:43](https://youtu.be/BOCjybvJYM4?t=2563)).
  - If you "start tomorrow" ([43:15](https://youtu.be/BOCjybvJYM4?t=2595)): add tracing via the skill, review traces manually, add online evals, then move to offline optimization.

## Architecture
```mermaid
flowchart LR
  APP[Specs dad support agent] --> TR[Langfuse traces]
  TR --> EV1[LLM judge user disagreement]
  TR --> EV2[Code eval all caps]
  TR --> EV3[LLM judge out of scope]
  EV1 --> SC[Scores on traces]
  EV2 --> SC
  EV3 --> SC
  SC --> CA[Codex with Langfuse skill and CLI]
  CA --> REP[Issue report]
  REP --> FIX[Code fix in repo]
  SC --> DS[Datasets for offline experiments]
```

## Evidence
- A live workshop demo on seeded data. The findings report was pre-prepared, which was disclosed.

## Lessons
- Design evaluators from your app's own failure modes.
- Coding agents with observability skills find issues you didn't evaluate for.

## Quotes
- "starts with your trace" ([5:20](https://youtu.be/BOCjybvJYM4?t=320))
- "this is not a one-off" ([42:03](https://youtu.be/BOCjybvJYM4?t=2523))

## Q&A
Questions were invited, but none are captioned.

## Our analysis: layered context for Mahdi
- **Beginner:** a gentle hands-on path: trace, then add three simple checks, then let an agent summarize the problems.
- **Librarian lens:** out-of-scope detection is like a collection-scope policy. It tells you whether to expand the collection or clarify it to patrons.

## Key concepts
[[AI engineering loop]] · [[Tracing]] · [[Online evals]] · [[LLM as judge]] · [[Code-based evaluators]] · [[User feedback signals]] · [[Agent skills]] · [[Langfuse]]

## Open questions
- What is the ClickHouse affiliation in the metadata? It isn't stated in the captions.

## References
- Talk: https://www.youtube.com/watch?v=BOCjybvJYM4
