---
title: "How AI Agents Let GTM Teams Scale"
speaker: [Justin Joyce]
company: Cloudflare
date: 2026-08-26
url: https://www.youtube.com/watch?v=Qw_tC68KKes
batch: "GTM & Event-Driven Agents"
format: talk (~19 min)
tags: [gtm, revops, skills, semantic-layer, multi-agent-review, self-service, cloudflare-workers, durable-objects, mcp, ai-gateway]
transcript: youtube-transcript-api (timestamped)
---
Up: [[GTM & Event-Driven Agents]]

# How AI Agents Let GTM Teams Scale — Justin Joyce (Cloudflare)

Coverage (audit 2026-11-07): all 534 caption segments, 0:01–19:14, read end to end from the saved JSON.

## TL;DR
- "traditional go-to-market does not scale". Back-office analysis is manual (spreadsheets, dashboards), and sellers face a **context gap** (switching between calls) and an **expert gap** (new reps versus experts).
- There are three pillars:
  1. **Scale analysis**: role-specific skill files that tie business context to data, so non-SQL users can query.
  2. **Scale insight**: push a weekly story through a draft → veracity-reviewer → tone-agent pipeline.
  3. **Self-service**: "Cloudflare OS", an agentic workspace on Workers and Durable Objects with curated skills, MCP and AI Gateway.
- Skill curation is the base of everything. Claimed result: "2x our efficiency".

## The problem
Analysis "gets exponentially long" as projects pile up ([2:06](https://youtu.be/Qw_tC68KKes?t=126)). Sellers "have to constantly switch contexts", and messaging is inconsistent between experts and ramping reps ([3:08](https://youtu.be/Qw_tC68KKes?t=188)).

## Solution architecture
```mermaid
flowchart TD
  D[(Sales data)] --> PP[Pre-processing: time x business slice x metric<br/>wide/long, logic engineered up front]
  SK[Role-specific skill files<br/>business semantics + columns + typical questions] --> Q[Ad hoc questions, apps]
  PP --> A1[Agent 1: draft via MCP]
  A1 --> A2[Agent 2: veracity reviewer]
  A2 --> A3[Agent 3: tone, multi-shot]
  A3 --> WS[Weekly summary: pacing, trends, standouts, watches]
  OBS[Per-LLM-call observability] -.-> A1 & A2 & A3
  subgraph CFOS[Cloudflare OS agentic workspace]
    W[Per-user compute + persistent env<br/>Workers + Durable Objects]
    CS[Central curated skill repo, reviewed]
    MCP[MCP + AI Gateway]
  end
  CS --> W
  MCP --> W
  W --> U[Forecast brief, QBR deck, account plan, renewal prep]
```
- Skill files include the kinds of questions the business asks (close-date changes, amount changes) so they cover "80% or or more of the questions" ([7:18](https://youtu.be/Qw_tC68KKes?t=438)).
- The weekly pipeline was tested "for about 2-3 months", looking at every run ([11:26](https://youtu.be/Qw_tC68KKes?t=686)).
- Skills sit in a central repository, curated by GTM and ops, and are reviewed "so we can make sure that we're not having a proliferation of skills" ([13:30](https://youtu.be/Qw_tC68KKes?t=810)).

## Additional source detail (audit)
- **Speaker role** ([0:40](https://youtu.be/Qw_tC68KKes?t=40)–[1:50](https://youtu.be/Qw_tC68KKes?t=110)): principal sales operations and strategy manager in Cloudflare's revenue operations. He supports the lead-generating teams and the post-sale customer-experience team. He moved from sales ops into ML at Grainger to learn prescriptive analysis, then returned to sales ops about six months ago.
- **Origin** ([5:22](https://youtu.be/Qw_tC68KKes?t=322)–[5:50](https://youtu.be/Qw_tC68KKes?t=350)): in January, after joining, he built the first skills and asked the data questions directly while doing other work, which freed time for the strategy part of his job.
- **Skills reused for apps** ([8:20](https://youtu.be/Qw_tC68KKes?t=500)–[8:50](https://youtu.be/Qw_tC68KKes?t=530)): the same skill files (business semantics plus columns and tables) let ops build applications quickly that would otherwise queue in IT.
- **Push-insight analogy** ([9:10](https://youtu.be/Qw_tC68KKes?t=550)–[9:40](https://youtu.be/Qw_tC68KKes?t=580)): like opening Gemini on your phone to see the day's notes, the weekly summary brings the story to reps, who can still drill into dashboards. It uses synthetic data in the demo. The pre-processing slices data by time, then by business slice ("manager, theater"), then by metric. Trend data is long-format.
- **Cloudflare OS use cases** ([12:15](https://youtu.be/Qw_tC68KKes?t=735)–[14:30](https://youtu.be/Qw_tC68KKes?t=870)): forecast briefs, QBR decks, a purchase deck for an onboarding customer, account planning, general data queries and renewal prep. Durable Objects are described as "basically a storage sort of like S3" (speaker's simplification). Demo screens show a prescriptive daily plan and a custom slide deck for a customer call.
- **Future integration** ([17:20](https://youtu.be/Qw_tC68KKes?t=1040)–[18:00](https://youtu.be/Qw_tC68KKes?t=1080)): auto-schedule meetings with artifacts attached, and capture meeting notes. Both need security and system setup.
- **"Cambrian stage"** ([18:20](https://youtu.be/Qw_tC68KKes?t=1100)–[19:00](https://youtu.be/Qw_tC68KKes?t=1140)): an explosion of skills and excitement. As integration grows, a more strategic approach is needed so sources of truth stay aligned across systems.

## Numbers (speaker claims)
| Claim | Value | Source |
|---|---|---|
| Analysis time goal | "2 hours to do down to 5 minutes" | [5:22](https://youtu.be/Qw_tC68KKes?t=322) |
| Question coverage by skills / pre-processing | "80% or or more" / "80 or plus percent" | [7:18](https://youtu.be/Qw_tC68KKes?t=438), [10:24](https://youtu.be/Qw_tC68KKes?t=624) |
| Pipeline testing period | "about 2-3 months" | [11:26](https://youtu.be/Qw_tC68KKes?t=686) |
| Efficiency | "2x our efficiency" | [16:38](https://youtu.be/Qw_tC68KKes?t=998) |
| Speaker tenure | about 6 months at Cloudflare; ML work at Grainger for "the last 7 years" | [1:02](https://youtu.be/Qw_tC68KKes?t=62) |
The 2x figure has no stated baseline.

## What failed / tried first
- Spreadsheets and dashboards only: adoption of dashboards varies ("people are never going to look at them").
- Requests bottlenecked on people who can write SQL.

## Lessons
- Embed the business logic in skills and pre-shaped data so agents analyse "in a very consistent and clean way".
- Push insight to people instead of making them search: "There's story in the data".
- Add a reviewer agent for data veracity and a separate tone agent.
- Treat internal teams like customers and keep a feedback loop.
- Next steps they name: CRM writes (Salesforce), quoting and approvals, and auto-attaching artifacts to meetings. These need security work and workflow guardrails.

## Quotes
- "The general problem is that traditional go-to-market does not scale." ([1:35](https://youtu.be/Qw_tC68KKes?t=95))
- "skill curation is the basis for all of this agentic workforce" ([15:37](https://youtu.be/Qw_tC68KKes?t=937))
- "we're sort of reached the Cambrian stage of using Agenty systems" ([18:11](https://youtu.be/Qw_tC68KKes?t=1091))

## Tools and companies
Cloudflare Workers, Durable Objects, AI Gateway, MCP, Cloudflare OS (internal), Salesforce, Gemini (analogy), Grainger.

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Reliable AI:** the draft → verify → tone chain with per-call observability is a simple multi-agent reliability pattern.
- **Software factory:** semantic skill files are the data-layer counterpart of code skills; compare [[Agent Skills]].
- **Personal brand:** a pull / push / self-serve framing for internal agents.
- **Founder:** for a startup's GTM, one curated skill per motion (demo, renewal) closes the expert gap early.

## Key concepts
[[Context gap]] · [[Expert gap]] · [[Semantic skill files]] · [[Push insights]] · [[Agentic workspace]] · [[Skill curation]]

## Open questions
- How is the veracity reviewer evaluated? (not stated)
- How is "2x" measured? (not stated)

## References
- Talk: https://www.youtube.com/watch?v=Qw_tC68KKes
