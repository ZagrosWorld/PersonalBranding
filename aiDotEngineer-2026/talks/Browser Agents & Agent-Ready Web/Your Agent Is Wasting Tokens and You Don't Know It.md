---
title: "Your Agent Is Wasting Tokens and You Don't Know It"
speaker: ["Erik Hanchett"]
company: AWS
date: 2026-06-28
url: https://www.youtube.com/watch?v=uiP88SpCi1Q
batch: "Browser Agents & Agent-Ready Web"
format: lightning talk (~6 min, solo, code slides)
tags: [token-cost, prompt-caching, model-routing, tool-result-offloading, agent-loop-limits, context-trimming, strands-agents]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Browser Agents & Agent-Ready Web]]

# Your Agent Is Wasting Tokens and You Don't Know It — Erik Hanchett (AWS)

He introduces himself as a senior developer advocate at AWS ([0:00](https://youtu.be/uiP88SpCi1Q?t=0)). The captions spell his name "Eric"; the spelling here comes from the metadata.

Coverage: all 144 caption segments, 0:00–5:50, read end to end before writing. No source gaps. The code shown is described as "a little bit of pseudo code" ([0:28](https://youtu.be/uiP88SpCi1Q?t=28)), and the captions don't capture what's on the slides.

## TL;DR
Five ways to cut agent token spend, shown with AWS **Strands Agents** (which "works with all different providers") ([0:28](https://youtu.be/uiP88SpCi1Q?t=28)):
1. **Cache the system prompt** with `cache prompt equals default` ([0:36](https://youtu.be/uiP88SpCi1Q?t=36)). The first call sends the full prompt and later calls send much less. You can also cache tool prompts and messages.
2. **Route by difficulty** ([1:01](https://youtu.be/uiP88SpCi1Q?t=61)–[1:46](https://youtu.be/uiP88SpCi1Q?t=106)): use a cheap model (Claude Haiku) for simple tasks and Claude Sonnet for harder ones, chosen by an if statement or by a very cheap router model. "don't use the most expensive model for everything".
3. **Offload tool results** ([1:51](https://youtu.be/uiP88SpCi1Q?t=111)–[2:40](https://youtu.be/uiP88SpCi1Q?t=160)): store large results locally or in the cloud and pass a summary, so they aren't re-sent on every loop.
4. **Cap tool loops** ([2:50](https://youtu.be/uiP88SpCi1Q?t=170)–[3:35](https://youtu.be/uiP88SpCi1Q?t=215)): he often sees an agent call the same tool again and again, possibly "10, 20 times" or into "an infinite loop". "always set a max iterations". Before you deploy, use observability tools to check each tool's duration and loop count.
5. **Trim history** ([3:35](https://youtu.be/uiP88SpCi1Q?t=215)–[4:50](https://youtu.be/uiP88SpCi1Q?t=290)): Strands' sliding window conversation manager sends only the last 10 messages (configurable).

## Problem
Multi-turn agents resend the whole conversation, tool results and prompts on every loop. That "can eat through hundreds, if not thousands, of tokens" ([3:56](https://youtu.be/uiP88SpCi1Q?t=236)–[4:00](https://youtu.be/uiP88SpCi1Q?t=240)).

## Solution architecture
```mermaid
flowchart LR
  U[User message] --> R{Router: difficulty}
  R -->|simple| H[Cheap model e.g. Haiku]
  R -->|hard| S[Stronger model e.g. Sonnet]
  H --> L[Agent loop with max iterations]
  S --> L
  L --> T[Tool call]
  T --> O[Large result stored locally or in cloud]
  O --> SUM[Summary back into context]
  SUM --> L
  C[Cached system and tool prompts] --> L
  W[Sliding window: last N messages plus summary] --> L
```

## Demos and evidence
Code slides only. There are no benchmarks or measured savings; the claims that each tip will "save a lot of tokens" are qualitative.

## Trade-offs and lessons
- A sliding window loses early history. To keep it, summarise the history and put the summary into context once the window is hit ([4:25](https://youtu.be/uiP88SpCi1Q?t=265)–[4:45](https://youtu.be/uiP88SpCi1Q?t=285)).
- Strands has "additional APIs" for offloading, beyond the manual approach shown ([1:56](https://youtu.be/uiP88SpCi1Q?t=116)–[2:05](https://youtu.be/uiP88SpCi1Q?t=125)).
- The close restates the five tips ([4:50](https://youtu.be/uiP88SpCi1Q?t=290)–[5:30](https://youtu.be/uiP88SpCi1Q?t=330)).

## Quotes
- "don't use the most expensive model for everything you're doing" ([1:38](https://youtu.be/uiP88SpCi1Q?t=98))
- "So always set a max iterations of how many times it will loop." ([3:10](https://youtu.be/uiP88SpCi1Q?t=190))

## Q&A
None. He points to LinkedIn and programwitheric.com ([5:40](https://youtu.be/uiP88SpCi1Q?t=340)–[5:46](https://youtu.be/uiP88SpCi1Q?t=346)).

## Our analysis: layered context for Mahdi
- **Beginner:** these are five dials in your agent's config. Turn on caching, put a limit on tool loops, and keep the conversation short.
- **Practitioner:** these combine well. Cache the stable prefix and window the variable tail. Note that a router model is itself a cost.
- **Reliable AI / software factory:** max iterations and per-tool observability are guardrails as much as cost controls. The talk measures none of this, so measure before you claim savings.
- **Personal brand:** a crisp five-item checklist works well as an explainer.

## Key concepts
[[Prompt caching]] · [[Model routing]] · [[Tool result offloading]] · [[Agent loop limits]] · [[Context window management]]

## Open questions
- What are the actual savings per technique? None were given.

## References
- Talk: https://www.youtube.com/watch?v=uiP88SpCi1Q
- Strands Agents (AWS), named in the talk
