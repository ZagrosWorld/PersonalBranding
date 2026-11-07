---
title: "Tethered: Our Agents Are Us"
speaker: [Shu Fang]
company: Two Sigma
date: 2026-09-03
url: https://www.youtube.com/watch?v=wCIYViPd4SU
batch: "Enterprise Readiness & Agent Costs"
format: talk (~15 min) + Q&A (~5 min)
tags: [agent-identity, user-identity, kubernetes-namespaces, attribution-header, provenance, web-grounding, exfiltration, regulated-finance]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Enterprise Readiness & Agent Costs]]

# Tethered: Our Agents Are Us — Shu Fang (Two Sigma)

Coverage (audit 2026-11-07): all 496 caption segments, 0:01–20:53, read end to end from the saved JSON.

## TL;DR
- Two Sigma (25 years old, regulated) gives **everyone a cloud agent running as their own identity**, usable from mobile, Slack or a browser, not only the CLI. (Personal views; legal disclaimer given.)
- Separate machine identities per user (captioned "shoe agent") collapsed: permissions drift out of sync, licences double, some systems (Google Workspace, email) don't allow multiple identities on the same data, and public/private boundaries get messy.
- Existing infrastructure: per-user Kubernetes namespaces in every region (already used for jobs, containers and notebooks). A controller spins up pods, and an identity sidecar mounts the user's identity.
- Risks: (1) telling human from agent actions, (2) web access, which brings exfiltration, prompt injection, malware and licensed-content risk (the "golden scissors").
- Fix 1: an **attribution header** appended by every agent and forced via HTTP clients, MCPs and skills, propagated like trace IDs. It gives human vs agent attribution plus full **provenance** and replay. The actor remains the user and can't be spoofed, because identity comes from the identity chain.
- Fix 2: **Google web grounding for enterprise**, which offers search and fetch over a cached index inside the VPC. Native WebSearch and WebFetch are denied in the harness and redirected through MCP, CLI or skills. Freshness is "within 24 hours" (6 h for frequently updated sites).
- The framing is a Sharpe-like ratio: keep the value, cut the risk. "we actually believe we didn't lose expected value while huge hugely reducing the risk".

## The problem
How do you let agents act with full user capability remotely while keeping attribution and avoiding external egress?

## Solution architecture
```mermaid
flowchart LR
  T[Trigger: Slack/mobile/browser/CLI] --> C[Controller]
  C --> NS[User namespace pod]
  ID[Identity service] --> SC[Sidecar] --> NS
  NS -->|calls + X-agent header + trace id| SYS[Internal systems]
  SYS --> OBS[Attribution + provenance replay]
  NS -.WebSearch/WebFetch denied.-x NET[Open web]
  NS --> WG[Web grounding for enterprise<br/>cached index in VPC]
```

## Additional source detail (audit)
- **Speaker and framing** ([0:01](https://youtu.be/wCIYViPd4SU?t=1)–[1:00](https://youtu.be/wCIYViPd4SU?t=60)): Shu Fang (as captioned) of Two Sigma, "a little quant fund". He explains the name as coming from small and large volatility sigmas, not two co-founders. The talk's title riffs on the horror film "Us": doubles called "tethered", and untethered ones with "golden scissors".
- **Why remote** ([2:01](https://youtu.be/wCIYViPd4SU?t=121)–[2:50](https://youtu.be/wCIYViPd4SU?t=170)): local Claude Code (GA June 2025) was CLI-bound and machine-bound, and "many many people technical or not are not comfortable fully operating within a CLI".
- **Attribution motive** ([5:01](https://youtu.be/wCIYViPd4SU?t=301)–[5:40](https://youtu.be/wCIYViPd4SU?t=340)): "That's why I grew this mustache so you could tell the difference between us". Some agent actions need auditing or blocking, not just tracing.
- **Why web access is needed** ([6:00](https://youtu.be/wCIYViPd4SU?t=360)–[6:15](https://youtu.be/wCIYViPd4SU?t=375)): models "are point in time mathematical functions" and can't update on current data.
- **Enterprise message** ([13:03](https://youtu.be/wCIYViPd4SU?t=783)–[14:00](https://youtu.be/wCIYViPd4SU?t=840)): rather than running risky tools like a fully permissioned local OpenClaw, use enterprise resources to cut the risk. They also shipped a managed fleet of cloud agents for every user. Recruiting close: "everything I talked about actually happened last year... We are hiring".
- **Header-spoofing Q&A detail** ([16:05](https://youtu.be/wCIYViPd4SU?t=965)–[17:20](https://youtu.be/wCIYViPd4SU?t=1040)): anyone could write the header (captioned as "XSLm agent"), but the originating identity can't be mimicked. All RPC entry points can populate the header, and it propagates in spans like trace IDs.
- **Injection Q&A detail** ([17:20](https://youtu.be/wCIYViPd4SU?t=1040)–[18:10](https://youtu.be/wCIYViPd4SU?t=1090)): Google curates the index for regulated industries. That curation "could fail" ("probably done using Gen AI"), but the risk is "much far reduced because everything still remains internal".
- **Behavioural data** ([18:10](https://youtu.be/wCIYViPd4SU?t=1090)–[19:20](https://youtu.be/wCIYViPd4SU?t=1160)): session data is kept private from colleagues because it may be privileged, but usage patterns drive per-user configuration "not just based on someone's like hierarchical persona".

## Numbers (speaker claims)
- Company is 25 years old. Index freshness 24 h / 6 h ([10:57](https://youtu.be/wCIYViPd4SU?t=657)). He says everything "actually happened last year" (2025), starting from the Claude Code GA in June 2025.

## What failed / tried first
Per-user machine (agent) identities, as above ([3:09](https://youtu.be/wCIYViPd4SU?t=189)).

## Lessons
- Reuse identity infrastructure you already have; agents as the user removes whole classes of permission bugs.
- Enforce headers through harness primitives; "You have a lot more deterministic control over agents ... than you may" think.
- Remove dangerous native tools rather than only blocking their network access, for better UX.
- Q&A: personally favours self-managed or open-weight inference long-term, given cost, deprecations and regressions in new frontier models. Session data stays private but informs per-user configuration.

## Quotes
- "everyone at the company has a cloud agent. And not only that, but these agents run as their own identity" ([1:05](https://youtu.be/wCIYViPd4SU?t=65))
- "completely removes this external egress vulnerability vector" ([10:57](https://youtu.be/wCIYViPd4SU?t=657))

## Tools and companies
Two Sigma, Claude Code (deny WebSearch/WebFetch), Brave index, Google web grounding for enterprise, Kubernetes, MCP, OpenClaw (cited as risky to run locally).

## Q&A
Covered: local LLMs, header spoofing, how grounding reduces injection risk (a curated internal index), behavioural data, and agent proliferation (standard production-readiness review).

## Our analysis: layered context for Mahdi
- **Reliable AI:** header-based provenance is cheap and powerful. It complements the immutable ledger in [[Why Your Enterprise Tech Stack Isn't Ready for AI Agents]].
- **Software factory:** run cloud agents as the user, with a curated web layer.
- **Personal brand:** the "Us" horror-film metaphor is memorable.
- **Founder:** for a small team, per-user namespaces plus an egress allowlist is the minimum.

## Key concepts
[[Agent as user identity]] · [[Attribution header]] · [[Provenance tracing]] · [[Enterprise web grounding]] · [[Exfiltration risk]]

## Open questions
- The grounding index is itself curated, possibly by GenAI; residual injection risk is acknowledged.

## References
- Talk: https://www.youtube.com/watch?v=wCIYViPd4SU
