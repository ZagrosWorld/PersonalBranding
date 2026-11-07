---
title: "From Blind Spots to Merged PRs: Continuous Agentic Performance Optimization"
speaker: ["May Walter"]
company: Hud
date: 2026-07-19
url: https://www.youtube.com/watch?v=JJGbw4ggaFs
batch: "Agentic Engineering Practice"
format: "recorded talk (~23 min, slides, no Q&A)"
tags: [performance, runtime-context, prod-to-code, github-agentic-workflows, scoring, human-review, vendor-talk]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agentic Engineering Practice]]

# From Blind Spots to Merged PRs — May Walter (Hud)

Metadata names May Walter of Hud. The captions render the speaker's introduction as "I'm Mike, co-founder and CTO at Thundra" ([1:16](https://youtu.be/JJGbw4ggaFs?t=76)), probably a mishearing of "May" and "Hud"; the note follows metadata. "the HUD" ([12:35](https://youtu.be/JJGbw4ggaFs?t=755)) appears in context as the product.
- **Coverage:** all 596 available caption segments read (0:01–22:42). No caption-free stretches of 10 s or more. No Q&A.

## TL;DR
- **Problem:**
  - "Jenny" from product says the page is slow ([0:24](https://youtu.be/JJGbw4ggaFs?t=24)); "only Dave" knows the code ([0:40](https://youtu.be/JJGbw4ggaFs?t=40)).
  - Investigation time is a "black box" ([3:53](https://youtu.be/JJGbw4ggaFs?t=233)), so performance work is ignored until a crisis, a leaky bucket.
  - Google's 2026 "Dora metrics" ([2:22](https://youtu.be/JJGbw4ggaFs?t=142)): AI raised individual effectiveness but also delivery "instability" ([2:43](https://youtu.be/JJGbw4ggaFs?t=163)), with team throughput roughly flat.
- **Goal:** automate the investigation "weekly" ([4:16](https://youtu.be/JJGbw4ggaFs?t=256)) with production context, scored by ROI.
- **Infrastructure:**
  - "vendor neutral" ([4:58](https://youtu.be/JJGbw4ggaFs?t=298)) on compute, harness and model; secure tools and auth; triggers (schedules, SLO-breach webhooks); maintainable logic.
  - Chose "GitHub agent workflows" ([6:03](https://youtu.be/JJGbw4ggaFs?t=363)): weekly Actions → Claude Code → "runtime intelligence" via MCP ([6:45](https://youtu.be/JJGbw4ggaFs?t=405)) → Slack report.
- **Pipeline:**
  - Production traces, queries and latencies → score. Ignore saving "20 milliseconds" on something that runs every three weeks ([7:31](https://youtu.be/JJGbw4ggaFs?t=451)).
  - Fix → rerun tests → measure impact → human review gate. Flows running "7,000 times" a week ([8:17](https://youtu.be/JJGbw4ggaFs?t=497)).
- **Hurdles:**
  - "plausible unverified" fixes ([8:33](https://youtu.be/JJGbw4ggaFs?t=513)).
  - Complex "ClickHouse" queries ([9:00](https://youtu.be/JJGbw4ggaFs?t=540)).
  - The "lazy fix" ([9:10](https://youtu.be/JJGbw4ggaFs?t=550)): catching exceptions instead of finding the root cause.
  - Context is either "too much of it" or too little ([10:07](https://youtu.be/JJGbw4ggaFs?t=607)), often both. Service-level "P90" metrics ([10:50](https://youtu.be/JJGbw4ggaFs?t=650)) don't map to functions.
- **"prod-to-code"** ([11:18](https://youtu.be/JJGbw4ggaFs?t=678)):
  - Function-level context tied to the triggering endpoint, consumer or cron, e.g. an endpoint that sometimes takes "7 seconds" ([11:48](https://youtu.be/JJGbw4ggaFs?t=708)).
  - Forensics captured only for requests over "P99" ([12:17](https://youtu.be/JJGbw4ggaFs?t=737)) or a threshold.
  - A query language over ClickHouse, plus "skills" ([13:09](https://youtu.be/JJGbw4ggaFs?t=789)) to reduce eval variance: HTTP 500 tracing, memory spikes compared to a "baseline" ([13:47](https://youtu.be/JJGbw4ggaFs?t=827)).
- **Automations:**
  - Dead code unused for "60 days" ([14:16](https://youtu.be/JJGbw4ggaFs?t=856)).
  - Performance patterns: timeouts and "sleeps" ([14:36](https://youtu.be/JJGbw4ggaFs?t=876)), N+1 queries, missing indexes.
- **Human factor:**
  - Nobody wants a rain of "80 pull requests" ([15:58](https://youtu.be/JJGbw4ggaFs?t=958)). Start one at a time; prioritize by hot path, business impact (payments, sign-up) and risk, for best ROI.
  - Human-readable gists: an endpoint usually ~200 ms sometimes takes "45 seconds" ([17:36](https://youtu.be/JJGbw4ggaFs?t=1056)) because it uses distinct instead of the search index in "Mongo" ([17:40](https://youtu.be/JJGbw4ggaFs?t=1060)). A flat graph after the fix is "satisfying" ([18:36](https://youtu.be/JJGbw4ggaFs?t=1116)).
- **Lessons:**
  1. Define what matters, or you just create "slop" ([18:58](https://youtu.be/JJGbw4ggaFs?t=1138)).
  2. Automate a phase that "did not happen" before ([19:39](https://youtu.be/JJGbw4ggaFs?t=1179)).
  3. "context over cleverness" ([20:06](https://youtu.be/JJGbw4ggaFs?t=1206)).
  4. Autonomy needs much higher trust: "80% of the time" is fine in the IDE ([21:08](https://youtu.be/JJGbw4ggaFs?t=1268)), but automation needs "80-90%" trust ([22:12](https://youtu.be/JJGbw4ggaFs?t=1332)).

## Architecture
```mermaid
flowchart LR
  SCH[Weekly or SLO webhook trigger] --> WF[GitHub agentic workflow]
  WF --> AG[Coding agent]
  AG --> MCP[Runtime MCP function level context]
  MCP --> CH[ClickHouse query language plus skills]
  AG --> SC[Score hot path impact risk]
  SC --> FX[Fix and rerun tests verify impact]
  FX --> RP[Readable report to Slack]
  RP --> HR[Human review gate]
```

## Evidence
- Vendor examples (7,000 per week, 45 s). No aggregate outcome metrics. The DORA claim is paraphrased with no figures shown.

## Lessons
- Verify fixes against runtime, not plausibility. Ration human attention by ROI.

## Quotes
- "context over cleverness" ([20:06](https://youtu.be/JJGbw4ggaFs?t=1206))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Reliable AI:** "plausible unverified" is an apt name for a key factory failure mode. Runtime-verified evidence before review is a strong gate design.

## Key concepts (prospective pages)
[[Runtime context]] · [[Prod-to-code]] · [[Plausible unverified fixes]] · [[ROI scoring]] · [[Continuous performance optimization]]

## Open questions
- What is the acceptance rate of the weekly reports?

## References
- Talk: https://www.youtube.com/watch?v=JJGbw4ggaFs
