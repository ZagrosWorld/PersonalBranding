---
title: "FinOps for AI Agents: Who Spent All the Tokens?"
speaker: [Tisha Chawla, Susheem Koul]
company: Microsoft
date: 2026-08-22
url: https://www.youtube.com/watch?v=GJX19pNhmSw
batch: "Enterprise Readiness & Agent Costs"
format: talk + demo (~21 min; principles by Tisha 0:13–10:53, design, code and demo by the co-presenter 10:57–21:07)
tags: [finops, token-cost, attribution, run-level-governance, steer-vs-halt, cost-guard, control-plane, tokenops]
transcript: transcribeyoutube.com (timestamped, 563 segments, 0:01–21:07)
coverage: full transcript read end to end in the saved JSON (audit 2026-11-07); no source gaps
---
Up: [[Enterprise Readiness & Agent Costs]]

# FinOps for AI Agents: Who Spent All the Tokens? — Tisha Chawla & Susheem Koul (Microsoft)

Speaker names come from the video metadata. The captions call the co-presenter "Sushil" ([0:16](https://youtu.be/GJX19pNhmSw?t=16)) and "Sachin" ([10:51](https://youtu.be/GJX19pNhmSw?t=651)); the talk never states his name clearly.

## TL;DR
- The industry is in a "token maxing" phase ("token millionaires"); the talk argues for "value maxing": every token spent must be attributable to a run and tied to value ([0:45](https://youtu.be/GJX19pNhmSw?t=45)–[1:25](https://youtu.be/GJX19pNhmSw?t=85)).
- Each era moved the control surface: SaaS used usage caps (seat limits, tiers), cloud used auto-provisioning and auto-scaling, and the agentic era bills per model call but only has request-level gateways (hard caps, routing to a cheaper model) ([1:47](https://youtu.be/GJX19pNhmSw?t=107)–[2:58](https://youtu.be/GJX19pNhmSw?t=178)).
- Four first principles: the token is the unit of cost; cost is created at the model-call boundary; without per-run attribution you cannot control it; fix in place first (compaction, caching), and halt on a budget cap only as the last resort ([4:09](https://youtu.be/GJX19pNhmSw?t=249)–[5:42](https://youtu.be/GJX19pNhmSw?t=342)).
- **TokenOps** ("runaway token governance for AI agents") is an out-of-band plane with three modules: instrumentation (OpenTelemetry, cost, enrichment, attribution), accounting (a run ledger) and enforcement (steer, then halt) ([8:46](https://youtu.be/GJX19pNhmSw?t=526)–[10:16](https://youtu.be/GJX19pNhmSw?t=616)).
- SDK: `boundary` annotation on any method (records I/O into the ledger and is the channel for actions pushed down), a **governor** that only applies developer-allowed actions non-destructively, and `wrap_complete` for model objects. Control plane: segments, ledger, budgets, actions, policies, running in your own tenant ([11:14](https://youtu.be/GJX19pNhmSw?t=674)–[15:56](https://youtu.be/GJX19pNhmSw?t=956)).
- Demo of three modes (preview, halt, steer via a **cost guard**) and a claimed benchmark on browser-use and MetaGPT: average spend down "almost 78%", completion up from 67% (simple throttling) to "roughly 96%" ([16:23](https://youtu.be/GJX19pNhmSw?t=983)–[19:25](https://youtu.be/GJX19pNhmSw?t=1165)).
- Roadmap: a self-learning module that mines the ledger for failure modes it still misses and generates new policies or retunes parameters ([20:04](https://youtu.be/GJX19pNhmSw?t=1204)).

## The problem
- Teams open an AI bill and "couldn't actually trace back where that bill was actually coming from" ([0:35](https://youtu.be/GJX19pNhmSw?t=35)).
- Unbounded consumption: the speaker cites news that Uber's AI budget was "getting exhausted within 4 months", and companies that ran into "hundreds of millions of dollars within just months or days" through runaway loops with no mechanism to stop them ([3:11](https://youtu.be/GJX19pNhmSw?t=191)–[3:43](https://youtu.be/GJX19pNhmSw?t=223)). Secondhand news, not sourced in the talk.
- Rather than looking for "a tool or ... a product to save us", the talk starts from first principles ([3:47](https://youtu.be/GJX19pNhmSw?t=227)).

## Why request-level gateways are not enough
- Existing token-management frameworks mostly monitor the model request: routing and hard budget caps ([6:04](https://youtu.be/GJX19pNhmSw?t=364)).
- What is needed acts on the **run**: the loop between agent and tool, the spawning of sub-agents from one main agent, and context growth ([6:30](https://youtu.be/GJX19pNhmSw?t=390)–[7:03](https://youtu.be/GJX19pNhmSw?t=423)).
- Proposal: a cumulative budget across attributed runs, enforcement in the call path, in-place compaction or caching first, and the budget cap "at the very last" ([7:10](https://youtu.be/GJX19pNhmSw?t=430)–[7:57](https://youtu.be/GJX19pNhmSw?t=477)).
- LiteLLM, Portkey and Cloudflare (captioned "light at a lamp port key, cloud flare") halt or route at the request level, and "you can't control the cost at the request layer" ([8:03](https://youtu.be/GJX19pNhmSw?t=483)–[8:29](https://youtu.be/GJX19pNhmSw?t=509)).

## Solution architecture
Intentional design decision: an out-of-band plane, so "it doesn't interfere with your code at all" ([9:01](https://youtu.be/GJX19pNhmSw?t=541)). Three layers, left to right: your agent runtime, the **bridge** (moves data between agent and control plane), and the **control plane** ("where the mind of the system lies") ([11:14](https://youtu.be/GJX19pNhmSw?t=674)).

```mermaid
flowchart LR
  subgraph App[Your agent runtime]
    ATT[Attribution dims<br/>e.g. cohort=AIA 2026]
    M[@boundary methods / wrap_complete] --> GOV[Governor<br/>developer-allowed actions only]
  end
  M -->|I/O + run id + dims| BR[Bridge]
  ATT --> BR
  BR --> CP
  subgraph CP[Control plane, in your own tenant]
    SEG[Segments / cohorts] --> POL[Policies]
    LED[(Ledger: all traces of a run)] --> POL
    BUD[Budgets: static thresholds per time window] --> POL
    POL --> ACT[Actions<br/>steer: allow / mutate / inject<br/>halt: kill]
  end
  ACT -->|pushed down via boundary| GOV
  LED -.roadmap.-> SL[Self-learning: new or retuned policies]
```

### Bridge components ([11:40](https://youtu.be/GJX19pNhmSw?t=700)–[13:48](https://youtu.be/GJX19pNhmSw?t=828))
1. **Attribution:** every agent run is attributed to user dimensions, so every run is accounted to some usage.
2. **`boundary` annotation** ("the heart and soul of this middle layer"): framework-agnostic (LangChain or anything else). It tracks input and output and sends them to the control plane as a ledger entry tagged with the run ID and attributes. It is also the channel through which the control plane pushes actions down: "We do not have a single directional highway." The goal is to "squeeze in more runs inside our budget cap".
3. **Governor:** knows which actions the developer allows on the agent and applies received actions "in a non-destructive way".
4. **`wrap_complete`:** a helper that applies `boundary` to model objects, since providers expose objects rather than methods.

Worked example: a RAG tool returns 20 chunks per call, sorted by relevance, and the LLM never uses chunks after the fifth. The control plane observes this and pushes down an action limiting output to 5 chunks; `boundary` receives it and the governor executes it ([12:53](https://youtu.be/GJX19pNhmSw?t=773)–[13:31](https://youtu.be/GJX19pNhmSw?t=811)).

### Control plane components ([13:51](https://youtu.be/GJX19pNhmSw?t=831)–[15:16](https://youtu.be/GJX19pNhmSw?t=916))
- **Segments:** cohorts built from attribution dimensions. Example: a preview agent shared with the room floats `cohort = AIA 2026`, and budgets apply to that cohort, so you can do roll-ups and fine- or coarse-grained control instead of only per agent or per run.
- **Ledger:** all traces of one agent run in one place.
- **Budgets:** static thresholds over a time window against a segment or an agent run.
- **Actions:** halt-type (kill the agent when it exceeds a budget) and steer-type (do not kill, change the behaviour of the agent or its components to fit the run in budget).
- **Policies:** group budgets and actions and bind them to segments or runs.

### What changes in your code ([15:18](https://youtu.be/GJX19pNhmSw?t=918)–[15:56](https://youtu.be/GJX19pNhmSw?t=956))
- Add the `boundary` annotation to existing methods; otherwise "you do not have to change your code".
- The control plane lies in your own tenant, "so, you do not need to worry about any data leaks".
- Create a governor instance with your configs declaring allowed actions, so the control plane "cannot just willingly do any random things" on your agents.

## Demo ([15:58](https://youtu.be/GJX19pNhmSw?t=958)–[18:41](https://youtu.be/GJX19pNhmSw?t=1121))
Test bench: two agents. A research agent with a search tool may search the web as many times as it wants, then passes findings to a summarizer that writes a research report.
1. **Preview mode:** policies run but enforcement doesn't. The run completed with "Governance is off", and the dashboard still shows the policies firing (cost budget, cost guard). Purpose: safely put it in production, test and tweak guardrails, then finalize thresholds.
2. **Halt:** governance on; the dashboard shows the pre-call cost cap exceeded and the run "was killed immediately", a simple circuit breaker.
3. **Steer:** a slightly higher budget that is still too low. The **cost guard** looks at how much of the budget is consumed and the velocity of token use. If it predicts the run will run out of budget, it injects into the system instructions something like "Hey, you're running running out of budget, so make sure that the LLM outputs are more succinct" (caption stutter kept).

## Numbers (speaker claims)
| Claim | Context | Time |
|---|---|---|
| Uber's AI budget exhausted "within 4 months" | news cited by the speaker | [3:11](https://youtu.be/GJX19pNhmSw?t=191) |
| "hundreds of millions of dollars within just months or days" | other companies, news | [3:26](https://youtu.be/GJX19pNhmSw?t=206) |
| 20 chunks → 5 chunks | illustrative RAG steer action | [12:56](https://youtu.be/GJX19pNhmSw?t=776) |
| average spend down "almost 78%" | browser-use and MetaGPT, multiple iterations, stress, simple and hard scenarios, full policy suite | [19:00](https://youtu.be/GJX19pNhmSw?t=1140) |
| completion 67% → "roughly 96%" | versus simple throttling | [19:18](https://youtu.be/GJX19pNhmSw?t=1158) |

No baselines, task counts, cost per run or quality metrics were given; the benchmark methodology is not detailed.

## Policy catalog ([19:27](https://youtu.be/GJX19pNhmSw?t=1167)–[20:01](https://youtu.be/GJX19pNhmSw?t=1201))
Built from researching failure modes "out in the wild":
- spend management
- context management: context compaction, tool output reduction
- loop detection and progress detection
- actions: steer (allow, mutate, inject, and so on) and halt (kill)

## What failed / tried first
- Request-level gateways can route or cap, but not control loops, sub-agent spawning or context growth.
- Simple throttling "is going to kill your agent runs, no matter what" ([19:13](https://youtu.be/GJX19pNhmSw?t=1153)).

## Lessons
- Attribute every run to business dimensions, then budget at cohort level.
- Enforce in the call path; exhaust in-place fixes before a hard stop.
- Roll out in preview mode, then tune thresholds.
- Bound the controller: the developer allowlists what it may change.

## Quotes
- "the shift from token maxing to value maxing" ([1:01](https://youtu.be/GJX19pNhmSw?t=61))
- "you can't control the cost at the request layer" ([8:23](https://youtu.be/GJX19pNhmSw?t=503))
- "it doesn't interfere with your code at all" ([9:06](https://youtu.be/GJX19pNhmSw?t=546))
- "We do not have a single directional highway." ([12:38](https://youtu.be/GJX19pNhmSw?t=758))
- "your simple throttling is going to kill your agent runs, no matter what" ([19:13](https://youtu.be/GJX19pNhmSw?t=1153))

## Tools and companies
Microsoft, TokenOps (public wiki via QR code, "updating it almost regularly"), OpenTelemetry, LiteLLM, Portkey, Cloudflare AI Gateway, LangChain, browser-use, MetaGPT, Uber (cited news).

## Q&A
None recorded; the speakers invite questions offline after the talk ([20:57](https://youtu.be/GJX19pNhmSw?t=1257)).

## Our analysis: layered context for Mahdi
- **Reliable AI:** steer before halt works for reliability as well as cost; a budget-aware system-prompt injection is easy to copy.
- **Software factory:** our subagent swarm needs per-run attribution (batch or category), a ledger, and a cost guard on burn velocity. Relates to [[Harness Engineering & Agent Surfaces]].
- **Personal brand:** token maxing → value maxing is a quotable framing.
- **Founder:** add run attribution and cohort budgets before launching any free tier.

## Key concepts
[[Token attribution]] · [[Run-level governance]] · [[Steer vs halt]] · [[Cost guard]] · [[Preview mode policies]]

## Open questions
- Does the 78% saving cost answer quality? Only completion was reported.
- How the cost guard's burn-velocity prediction is computed was not explained.

## References
- Talk: https://www.youtube.com/watch?v=GJX19pNhmSw
