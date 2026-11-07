---
title: "We Kept Rebuilding Our AI Agent. Here's What Survived"
speaker: ["Fuad Ali"]
company: Arize AI
date: 2026-10-27
url: https://www.youtube.com/watch?v=YIhvrvHtonk
batch: "Managed Agents & Agent Factories"
format: talk (~20 min, slides, no Q&A in captions)
tags: [harness-engineering, planning, turn-ending, memory, single-vs-multi-agent, production-traces-as-tests, arize-alex]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Managed Agents & Agent Factories]]

# We Kept Rebuilding Our AI Agent. Here's What Survived — Fuad Ali (Arize AI)

He introduces himself as Fuad, "an AI PM" ([0:32](https://youtu.be/YIhvrvHtonk?t=32)) at Arize; captions render the company as "Our Eyes" and "Aux". The surname comes from metadata. Caption issues: "3.5 error models" likely means 3.5-era models; "Sonar 4.5" likely Sonnet 4.5; "Astra" is unclear; "all graph" means a knowledge graph. This is a vendor talk, and its timeline dates are his own. **Coverage:** I read all 596 available caption segments (0:01–19:59). There is one caption-free stretch of 0:01–0:12 (music); the cause is unknown and the audio was not checked. Slides were not seen.

## TL;DR
- He covers "two years" ([0:38](https://youtu.be/YIhvrvHtonk?t=38)) of their in-product agent, Alex ("cursor for AI engineering"). Signal is a "trace reading agent" ([1:13](https://youtu.be/YIhvrvHtonk?t=73)), and they "use Alex to debug Alex" ([1:26](https://youtu.be/YIhvrvHtonk?t=86)).
- Timeline:
  - Prototype in "late 2023" ([3:20](https://youtu.be/YIhvrvHtonk?t=200)), at roughly "50% hallucination" per a staff engineer ([3:25](https://youtu.be/YIhvrvHtonk?t=205)).
  - Moved "math out of the model" into harness code ([4:29](https://youtu.be/YIhvrvHtonk?t=269)).
  - Launched as a copilot: a router over skills.
  - Rewrote much of it in "August 2025" ([4:53](https://youtu.be/YIhvrvHtonk?t=293)), adding iterative tool calls and a to-do tool.
  - Alex 2.0 in "February 2026" ([5:05](https://youtu.be/YIhvrvHtonk?t=305)), with Sonnet 4.5 as the default.
  - "One Alex" in "June" ([5:13](https://youtu.be/YIhvrvHtonk?t=313)): a single agent that loads skills on demand.
  - Long-term memory added. No model training: "We don't use an agent framework" ([6:05](https://youtu.be/YIhvrvHtonk?t=365)); the loop, plan, stopping rule and memory are all theirs.
- Planning: the model with a to-do tool spent most of its time "checking off the to do list" ([7:07](https://youtu.be/YIhvrvHtonk?t=427)), with "20 plus iterations" on the to-do tools ([7:23](https://youtu.be/YIhvrvHtonk?t=443)). They moved the plan into the harness step by step:
  - added an in-progress marker, then dropped it;
  - rendered the plan as a message each call;
  - now testing "without a to-do tool at all" ([8:11](https://youtu.be/YIhvrvHtonk?t=491)). The harness keeps state and checks completion.
- Ending a turn: treating text without tool calls as done broke on models that announce a step and call it next turn. Because users can bring any provider, they now use an "explicit finish" call ([9:31](https://youtu.be/YIhvrvHtonk?t=571)) that bounces back while plan items are open, "up to three times" ([9:35](https://youtu.be/YIhvrvHtonk?t=575)). A warning comes one step before the iteration limit, then a "force finish" ([9:39](https://youtu.be/YIhvrvHtonk?t=579)).
- Memory (books-on-a-desk analogy):
  - Large tool results are stored behind a "sticky note" pointer ([10:39](https://youtu.be/YIhvrvHtonk?t=639)). JSON is truncated, and the agent uses "JQ" for the full content ([11:21](https://youtu.be/YIhvrvHtonk?t=681)).
  - When the trajectory overflows, the model writes a "checkpoint" ([11:42](https://youtu.be/YIhvrvHtonk?t=702)) that replaces old history, within a fixed token budget.
  - Long-term memory is one markdown file per user, "capped at 8,000 characters" ([12:34](https://youtu.be/YIhvrvHtonk?t=754)). It is written by a single background job after each session and loaded on every request. It is auditable by humans and safe against cross-user leaks.
  - It beat the alternatives they tried: vector retrieval, episodic and semantic stores, and temporal knowledge graphs.
- Specialists: they went from one trace agent to "10 specialists" ([13:39](https://youtu.be/YIhvrvHtonk?t=819)) and back to one agent with skills on demand.
- Models: "fast and good enough" by default; the "newest" model is not automatically best ([14:16](https://youtu.be/YIhvrvHtonk?t=856)). They are exploring "auto routing" ([14:48](https://youtu.be/YIhvrvHtonk?t=888)) and small post-trained models. Some features, such as filter generation, need no loop at all.
- Testing: production sessions become regression sets, or "living fixtures" ([16:09](https://youtu.be/YIhvrvHtonk?t=969)); whole sessions can be replayed turn by turn; harness changes are A/B tested with experiments. Agent bugs rarely show up as "explicit" errors ([16:37](https://youtu.be/YIhvrvHtonk?t=997)). For example, "43 identical tool calls" ([16:52](https://youtu.be/YIhvrvHtonk?t=1012)) under status OK, or "227 seconds" latency ([17:00](https://youtu.be/YIhvrvHtonk?t=1020)). Signal now automates this review.
- Human role: "gold labels" and golden datasets for judges ([17:50](https://youtu.be/YIhvrvHtonk?t=1070)), and speed-vs-quality calls.
- "six things" survived ([18:31](https://youtu.be/YIhvrvHtonk?t=1111)):
  1. Tracing.
  2. Math and data in code, exposed as tools.
  3. Golden datasets in CI.
  4. Errors with an obvious fix.
  5. Streaming and persistence.
  6. Skills as capabilities around external systems.

## Architecture
```mermaid
flowchart LR
  U[User request] --> H[Harness owns plan and finish gate]
  H --> M[Model any provider]
  M --> SK[Skills and tools on demand]
  SK --> BIG[Large results stored with pointer jq]
  H --> CP[Checkpoint summary token budget]
  MEM[Per user memory md 8000 chars] --> H
  JOB[Post session memory job] --> MEM
  TR[Prod traces] --> SIG[Signal trace agent]
  SIG --> REG[Regression datasets in CI]
  REG --> H
```

## Evidence
- Self-reported design history. The specific failure signatures (43 calls, 227 s) are concrete.

## Lessons
- Move the plan and stop conditions into the harness. Keep memory small and auditable. Turn production traces into fixtures.

## Quotes
- "We don't use an agent framework." ([6:05](https://youtu.be/YIhvrvHtonk?t=365))

## Q&A
None in captions.

## Our analysis: layered context for Mahdi
- **Reliable AI:** a model-agnostic finish gate is a robust pattern when customers bring their own models.
- **Library angle:** the capped, auditable per-user memory file is a curation policy, a small, inspectable record over opaque stores.

## Key concepts (prospective pages)
[[Harness-owned planning]] · [[Finish gate]] · [[Result pointers]] · [[Per-user memory file]] · [[Production traces as tests]] · [[Single agent with skills]]

## Open questions
- How does the 8,000-character cap decide what gets evicted?

## References
- Talk: https://www.youtube.com/watch?v=YIhvrvHtonk
