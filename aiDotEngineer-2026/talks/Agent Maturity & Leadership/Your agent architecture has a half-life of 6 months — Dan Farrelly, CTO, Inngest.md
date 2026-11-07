---
title: "Your agent architecture has a half-life of 6 months"
speaker: ["Dan Farrelly"]
company: Inngest
date: 2026-07-20
url: https://www.youtube.com/watch?v=X1kp-ABIIxQ
batch: "Agent Maturity & Leadership"
format: talk (~19 min, slides with code snippets, no Q&A in captions)
tags: [execution-layer, durable-execution, architecture-layers, resumability, observability, loops, background-agents, inngest]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Maturity & Leadership]]

# Your agent architecture has a half-life of 6 months — Dan Farrelly (Inngest)

Self-identified as Dan, "CTO and co-founder at" Inngest ([0:36](https://youtu.be/X1kp-ABIIxQ?t=36); captioned "Ingest"); surname per metadata. Vendor talk (Inngest sells the execution layer he advocates). Half-life durations are his estimates. **Coverage:** all 535 available caption segments (0:06–19:19) read; caption-free 19:01–19:18 (closing music), cause unknown, audio not checked. Slides/code not seen. No Q&A captioned.

## TL;DR
- If you built agents more than six months ago you've rewritten something; what you "shipped 6 months ago" ([1:42](https://youtu.be/X1kp-ABIIxQ?t=102)) — did it survive by design?
- "three discrete layers" ([2:56](https://youtu.be/X1kp-ABIIxQ?t=176)): execution = "the brain" ([3:01](https://youtu.be/X1kp-ABIIxQ?t=181)) (flow, state, durability, retries); "the context layer" ([3:09](https://youtu.be/X1kp-ABIIxQ?t=189)) (models, prompts, tools, memory — changes most); compute = "the hands" ([3:25](https://youtu.be/X1kp-ABIIxQ?t=205)) (sandboxes, runtimes, browsers).
- Architecture "half-life" ([3:37](https://youtu.be/X1kp-ABIIxQ?t=217)): "prompts last weeks" ([3:55](https://youtu.be/X1kp-ABIIxQ?t=235)), models months, execution "years, if you do it right" ([4:06](https://youtu.be/X1kp-ABIIxQ?t=246)). Coupling lets fast decay leak — "technical debt by another name" ([4:21](https://youtu.be/X1kp-ABIIxQ?t=261)). Thesis: "think in layers" ([4:28](https://youtu.be/X1kp-ABIIxQ?t=268)); invest in execution as "the stable layer" ([5:38](https://youtu.be/X1kp-ABIIxQ?t=338)).
- Execution must provide: "resumability" ([6:48](https://youtu.be/X1kp-ABIIxQ?t=408)) — a failed step mid-run should retry, not restart; a "3-hour run" ([7:28](https://youtu.be/X1kp-ABIIxQ?t=448)) can't hold state in memory or disk, state must be external; mixed invocation — "crons" ([8:13](https://youtu.be/X1kp-ABIIxQ?t=493)), events, APIs, human-in-the-loop, sub-agents, sync/async/delayed; full-session "observability" ([9:06](https://youtu.be/X1kp-ABIIxQ?t=546)) beyond LLM calls.
- Sandboxes are ephemeral; using them for durability is "an anti-pattern" ([10:05](https://youtu.be/X1kp-ABIIxQ?t=605)); "the sandbox as the hands and execution as the brain" ([10:22](https://youtu.be/X1kp-ABIIxQ?t=622)–[10:26](https://youtu.be/X1kp-ABIIxQ?t=626)).
- Next six months: background agents (e.g. "200 tool calls", [11:50](https://youtu.be/X1kp-ABIIxQ?t=710), at least one failure), loops, agent factories — "the frameworks of 3 months ago" can't handle them ([13:00](https://youtu.be/X1kp-ABIIxQ?t=780)).
- Code sketch of a loop: cron health check "every 30 minutes" ([13:26](https://youtu.be/X1kp-ABIIxQ?t=806)) → LLM judges health → "triage agent" ([13:41](https://youtu.be/X1kp-ABIIxQ?t=821)) with sandbox/code analysis → weekly "reviewer function" ([14:27](https://youtu.be/X1kp-ABIIxQ?t=867)) that reads execution history to tune prompts/metrics. "three functions" ([15:24](https://youtu.be/X1kp-ABIIxQ?t=924)).
- Execution layer as the hub for scoring: attach outcome events (e.g. "did we open the PR", [18:03](https://youtu.be/X1kp-ABIIxQ?t=1083)) for "outcome-based scores" ([18:20](https://youtu.be/X1kp-ABIIxQ?t=1100)) instead of thumbs up/down. Inngest = "durable execution for AI agents" ([16:37](https://youtu.be/X1kp-ABIIxQ?t=997)).

## Architecture
```mermaid
flowchart TB
  CTX[Context layer models prompts tools memory, weeks to months] --> EX[Execution layer durable state retries triggers, years]
  EX --> CMP[Compute layer sandboxes browsers, ephemeral]
  CR[Cron health check] --> EX
  EX --> TR[Triage agent]
  EX --> RV[Weekly reviewer reads execution history]
  RV --> CTX
  OUT[Outcome events PR opened] --> EX
```

## Evidence
- Conceptual plus illustrative code; no metrics.

## Lessons
- Keep durable state and orchestration outside sandboxes and prompts so fast-changing layers can be swapped.

## Quotes
- "think in layers." ([4:28](https://youtu.be/X1kp-ABIIxQ?t=268))

## Q&A
None in captions.

## Our analysis: layered context for Mahdi
- Software factories: half-life framing gives a clean investment rule — spend design effort on the slowest-decaying layer.
- Reliable AI: outcome-linked scoring echoes the Mousepower argument (batch 13).

## Key concepts
[[Execution layer]] · [[Architecture half-life]] · [[Durable execution]] · [[Resumability]] · [[Outcome-based scoring]] · [[Agent loops]]

## Open questions
- How are outcome events attributed when many agents contribute?

## References
- Talk: https://www.youtube.com/watch?v=X1kp-ABIIxQ
