---
tags: [ai-engineer, agents, code-mode, vibe-coding, company-brain, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 20
parent: Agents in Production
videos: 8
notebook: 8663e1f4-1e98-49eb-a4cf-419b0d37bc56
updated: 2026-11-03
---

# Code Mode & Vibe Coding

## TL;DR
- Interactive real-time video is pitched as a new medium.
- Let a harness pick models instead of rationing tokens.
- Agentic workloads reshape inference stacks.
- A company brain compounds only with provenance and pruning.

## Key ideas
1. **Model routing.** Related: [[Enterprise Readiness & Agent Costs]], [[Open Models & Language Choice]].
2. **Company brain.** Related: [[Agent Memory Systems]].
3. **Inference.** Related: [[Inference Engines & KV Cache]].

```mermaid
flowchart LR
  T[Task] --> H[Harness scores task] -->|cheap| S[Small model]
  H -->|hard| F[Frontier model]
  S & F --> B[Company brain with provenance]
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Gemini covered only 4 of 8 videos; the Code Mode talk itself is not covered.

### [Code Mode: Let the Code do the Talking](https://www.youtube.com/watch?v=8txf05vVVl4)
- **Speaker:** Sunil Pai, Cloudflare · **Date:** 2026-04-19
- Not covered in the notebook answer.

### [500 people vibe-coded for 30 days. I was one of them.](https://www.youtube.com/watch?v=UcYoMg-8-L8)
- **Speaker:** Sanja Grbic, Automattic · **Date:** 2026-07-06
- Not covered in the notebook answer.

### [The Golden Age of AI Engineering](https://www.youtube.com/watch?v=pMggiOb18tc)
- **Speaker:** Alexander Embiricos & Romain Huet & Peter Steinberger, OpenAI · **Date:** 2026-07-09
- Not covered in the notebook answer.

### [Every company should have a Brain](https://www.youtube.com/watch?v=eBUyTS7SzV4)
- **Speaker:** Garry Tan, Y Combinator · **Date:** 2026-07-16
- YC as an AI-native institution: non-technical staff build tools with a company brain, cron jobs and skill files.
- The brain needs hygiene: provenance, contradiction checks and a human librarian.
- **Keywords:** company brain

### [Agents at Scale: Inside MiniMax's Model and the Infrastructure Behind It](https://www.youtube.com/watch?v=AVMr9PMINyo)
- **Speaker:** Dan Fu and Olive Song · **Date:** 2026-07-30
- Together AI and MiniMax co-optimize kernels, KV cache and attention when a model launches.
- MiniMax Sparse Attention handles long agentic contexts; agentic workloads need different inference routing than chat.
- **Keywords:** inference, sparse attention

### [The Next Medium: Why Real-Time Interactive Video Changes Everything](https://www.youtube.com/watch?v=5dCAmSDOAjI)
- **Speaker:** Ahmed Ahres, Reactor · **Date:** 2026-08-18
- Real-time world models turn video from a "slot machine" into a programmable, interactive medium.
- Needs memory windows for state and sub-100ms global latency; uses: interactive streams, medical sims.
- **Keywords:** world models

### [Stop Rationing Tokens: Let the Harness Pick the Model](https://www.youtube.com/watch?v=48YUYDjwfYY)
- **Speaker:** Kimchi by Cast AI · **Date:** 2026-10-02
- Token rationing hurts developers; a harness should route each task to the right model by cost/performance.
- Long-running tasks split into milestones with periodic human checkpoints.
- **Keywords:** model routing, token costs

### [Inside Arca's Long-Horizon Agents That Run the Business](https://www.youtube.com/watch?v=oP2WLFpMoDY)
- **Speaker:** Aman Singh, Arca · **Date:** 2026-10-23
- Not covered in the notebook answer.

## Shared themes and disagreements
- Shared: make intelligence abundant and cheap.
- Tension: token maxing vs. cost discipline.

## Glossary
| Term | Definition |
|---|---|
| Token maxing | Unbounded token spend without routing |
| Company brain | Shared external memory feeding agents |

## Background and context
- Cloudflare's "Code Mode" post describes converting MCP tools into a TypeScript API and having the LLM write code that calls it ([Cloudflare: Code Mode](https://blog.cloudflare.com/code-mode/)).

## References
- Videos: [8txf05vVVl4](https://www.youtube.com/watch?v=8txf05vVVl4) · [UcYoMg-8-L8](https://www.youtube.com/watch?v=UcYoMg-8-L8) · [pMggiOb18tc](https://www.youtube.com/watch?v=pMggiOb18tc) · [eBUyTS7SzV4](https://www.youtube.com/watch?v=eBUyTS7SzV4) · [AVMr9PMINyo](https://www.youtube.com/watch?v=AVMr9PMINyo) · [5dCAmSDOAjI](https://www.youtube.com/watch?v=5dCAmSDOAjI) · [48YUYDjwfYY](https://www.youtube.com/watch?v=48YUYDjwfYY) · [oP2WLFpMoDY](https://www.youtube.com/watch?v=oP2WLFpMoDY)
- https://blog.cloudflare.com/code-mode/
- Gemini notebook `8663e1f4-1e98-49eb-a4cf-419b0d37bc56`
- Index: [[README]]
