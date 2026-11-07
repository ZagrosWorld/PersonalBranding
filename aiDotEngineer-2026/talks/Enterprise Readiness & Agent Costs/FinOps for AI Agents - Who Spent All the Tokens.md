---
title: "FinOps for AI Agents: Who Spent All the Tokens?"
speaker: [Tisha Chawla, Susheem Koul]
company: Microsoft
date: 2026-08-22
url: https://www.youtube.com/watch?v=GJX19pNhmSw
batch: "Enterprise Readiness & Agent Costs"
format: talk + demo (~21 min)
tags: [finops, token-cost, attribution, run-level-governance, steer-vs-halt, cost-guard, control-plane, tokenops]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Enterprise Readiness & Agent Costs]]

# FinOps for AI Agents: Who Spent All the Tokens? — Tisha Chawla & Susheem Koul (Microsoft)

The captions render the co-presenter as "Sushil" or "Sachin"; the name here comes from the metadata.

## TL;DR
- Shift from "token maxing" to "value maxing". Spend must be attributable to a run, user or cohort and tied to value.
- Control has changed with each era: SaaS used seat caps, cloud used auto-scaling policies, and the agentic era has model calls without a proper **run-level** control plane. Gateways (LiteLLM, Portkey, Cloudflare, as captioned "light at a lamp port key") act only per request.
- Principles: the token is the unit of cost; cost is created at the model-call boundary; attribution is a must; **steer in place first** (compaction, caching, trimming tool output), and halt on a budget cap **only as a last resort**.
- **TokenOps** is an out-of-band plane with instrumentation (OTel, enrichment, attribution), an accounting ledger, and enforcement (steer or halt). The SDK pieces are a `boundary` annotation on any method (it records I/O and is a channel for downward actions), a **governor** (developer-declared allowed actions, applied non-destructively) and `wrap_complete` for model objects. The control plane (segments/cohorts, ledger, budgets, actions, policies) runs in your own tenant.
- Demo on a research-plus-summarizer workflow: preview mode (policies run without enforcement), halt (pre-call cost cap kills the run), and steer (a **cost guard** uses consumed budget and burn velocity to inject a "more succinct" instruction into system instructions).
- Claimed benchmark on browser-use and MetaGPT: average spend down "almost 78%" and completion from 67% (simple throttling) to "roughly 96%".
- Future work: a self-learning module mines the ledger for uncaught failure modes, then generates or tunes policies.

## The problem
Bills that "couldn't actually trace back where that bill was actually coming from" ([0:01](https://youtu.be/GJX19pNhmSw?t=1)). Runaway loops: the speakers cite news of Uber's AI budget "getting exhausted within 4 months" (a secondhand news citation, not verified here) ([3:11](https://youtu.be/GJX19pNhmSw?t=191)).

## Solution architecture
```mermaid
flowchart LR
  subgraph App[Your agent runtime]
    M[@boundary methods / wrap_complete] --> GOV[Governor<br/>allowed actions only]
  end
  M -->|I/O + attribution dims| BR[Bridge]
  BR --> CP
  subgraph CP[Control plane, in your tenant]
    SEG[Segments/cohorts] --> POL[Policies]
    LED[(Run ledger)] --> POL
    BUD[Budgets per window] --> POL
    POL --> ACT[Actions: steer allow/mutate/inject · halt kill]
  end
  ACT -->|push down| GOV
  LED -.future.-> SL[Self-learning: new/tuned policies]
```

## Numbers (speaker claims)
- Spend down ~78% average; completion 67% → ~96% vs throttling, on browser-use and MetaGPT across stress, simple and hard scenarios ([18:48](https://youtu.be/GJX19pNhmSw?t=1128)). Methodology not detailed.
- Example policy: trim RAG retrieval from 20 chunks to 5 when the chunks after 5 go unused.

## What failed / tried first
Request-level gateways can route or hard-cap but "you can't control the cost at the request layer" for loops, sub-agent spawning or context growth ([7:57](https://youtu.be/GJX19pNhmSw?t=477)). Simple throttling "is going to kill your agent runs, no matter what".

## Lessons
- Attribute every run to business dimensions so you can apply budgets to rolled-up cohorts.
- Roll out in preview mode first, then tune thresholds.
- Make steering safe: the developer whitelists what the controller may change.

## Quotes
- "the shift from token maxing to value maxing" ([1:04](https://youtu.be/GJX19pNhmSw?t=64))
- "We do not have a single directional highway." ([12:34](https://youtu.be/GJX19pNhmSw?t=754))

## Tools and companies
Microsoft, TokenOps (public wiki via QR code), OpenTelemetry, LiteLLM, Portkey, Cloudflare AI Gateway, LangChain, browser-use, MetaGPT, Uber (cited news).

## Q&A
None. There's a minor transcript truncation around 12:04 in our local view; the content resumes coherently.

## Our analysis: layered context for Mahdi
- **Reliable AI:** steer before halt works for reliability as well as cost; a budget-aware system prompt injection is easy to copy.
- **Software factory:** our subagent swarm needs per-run attribution (batch or category) and a cost guard. Relates to [[Harness Engineering & Agent Surfaces]].
- **Personal brand:** token maxing → value maxing is a quotable framing.
- **Founder:** add run attribution and cohort budgets before launching any free tier.

## Key concepts
[[Token attribution]] · [[Run-level governance]] · [[Steer vs halt]] · [[Cost guard]] · [[Preview mode policies]]

## Open questions
- Does the 78% saving come at a cost to quality? (only completion was reported)

## References
- Talk: https://www.youtube.com/watch?v=GJX19pNhmSw
