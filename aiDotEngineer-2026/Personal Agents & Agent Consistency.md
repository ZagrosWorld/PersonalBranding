---
tags: [ai-engineer, agents, personal-agents, credentials, consistency, memory, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 12
parent: Agents in Production
videos: 11
notebook: d1bc1625-638b-48c2-b8ab-5c968ed40df5
updated: 2026-11-07
---

# Personal Agents & Agent Consistency

## TL;DR
- Agents disagree with themselves; episodic + semantic memory and active learning help.
- Autonomy should be earned by hill-climbing with policies.
- A valid key let an agent delete production; effective permission = credential ∩ agent policy ∩ owner policy.
- Agents should hold zero credentials; a sandbox + MCP gateway injects them.
- Unstructured data needs a data harness (Gemini: ~21% accuracy without one).

## Talk notes

| Date | Talk |
|---|---|
| 2026-05-02 | [[I Gave an AI Agent the Keys to My Life (Here's What Happened) — Radek Sienkiewicz (@velvetshark-com)]] |
| 2026-07-08 | [[Running a Chess YouTube Channel entirely by AI — Stephan Steinfurt, TNG]] |
| 2026-07-19 | [[Why Your Agent Disagrees With Itself (And What To Do About It) - Diane Lin, Datadog]] |
| 2026-07-19 | [[When Agents Meet Physical Data - The Other Physics of Agent Harnesses - Dmitry Petrov, DataChain]] |
| 2026-08-09 | [[Always-on agents run production without the on-call tax — Justin Smith, Resolve AI]] |
| 2026-10-03 | [[I Built a Personal AI Agent on a Raspberry Pi — Jeremy Adams, Neo4j]] |
| 2026-10-06 | [[How Many Credentials Should Your AI Agent Have? Zero. — Jim Clark, Docker]] |
| 2026-10-08 | [[Your AI Agent Has No Nervous System — Matt Gibiec, Dynatrace]] |
| 2026-10-10 | [[Zero Cold Starts - Serverless AI Agents on Akamai Functions — Thorsten Hans]] |
| 2026-10-19 | [[How to Know When an AI Agent Can Work Unsupervised — Evan Kormos, Coinbase]] |
| 2026-11-02 | [[A Valid Key Let an AI Agent Delete Production - Sagar Batchu, Speakeasy]] |

## Key ideas
1. **Credentials.** Related: [[Identity & AI UX]], [[Agent Sandboxes & Harnesses]].
2. **Earned autonomy.** Related: [[Agent Maturity & Leadership]].
3. **Memory.** Related: [[Agent Memory Systems]].

```mermaid
flowchart LR
  A[Agent, no secrets] --> G[MCP gateway in sandbox]
  G -->|credential ∩ agent policy ∩ owner policy| T[Tools / prod]
  T --> O[Observability: nervous system]
  O --> A
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Mapped by content.

### [I Gave an AI Agent the Keys to My Life (Here's What Happened)](https://www.youtube.com/watch?v=sJ2jc7leKBk)
- **Speaker:** Radek Sienkiewicz (@velvetshark-com) · **Date:** 2026-05-02
- Not covered in the notebook answer.

### [Running a Chess YouTube Channel entirely by AI — Stephan Steinfurt, TNG](https://www.youtube.com/watch?v=BqZrTdgBaPw)
- **Speaker:** not named in metadata · **Date:** 2026-07-08
- Not covered in the notebook answer.

### [Why Your Agent Disagrees With Itself (And What To Do About It)](https://www.youtube.com/watch?v=wEc9aG7cRQc)
- **Speaker:** Diane Lin, Datadog · **Date:** 2026-07-19
- Inconsistency fixed with episodic + semantic memory and active learning.
- **Keywords:** consistency, memory

### [When Agents Meet Physical Data: The Other Physics of Agent Harnesses](https://www.youtube.com/watch?v=bUJgirn4_yc)
- **Speaker:** Dmitry Petrov, DataChain · **Date:** 2026-07-19
- Physical/unstructured data needs a data harness; Gemini cites ~21% accuracy without.
- **Keywords:** data harness

### [Always-on agents run production without the on-call tax](https://www.youtube.com/watch?v=vSx5IULvBns)
- **Speaker:** Justin Smith, Resolve AI · **Date:** 2026-08-09
- Always-on background agents handle production without on-call load.
- **Keywords:** background agents

### [I Built a Personal AI Agent on a Raspberry Pi](https://www.youtube.com/watch?v=oUZEt4EiPbk)
- **Speaker:** Jeremy Adams, Neo4j · **Date:** 2026-10-03
- Not covered in the notebook answer.

### [How Many Credentials Should Your AI Agent Have? Zero.](https://www.youtube.com/watch?v=ZUZVNKFSmTM)
- **Speaker:** Jim Clark, Docker · **Date:** 2026-10-06
- Harness + sandbox + MCP gateway so the agent holds zero credentials.
- **Keywords:** zero credentials

### [Your AI Agent Has No Nervous System](https://www.youtube.com/watch?v=YNT7Plf9KIg)
- **Speaker:** Matt Gibiec, Dynatrace · **Date:** 2026-10-08
- Context and telemetry as an agent's nervous system.
- **Keywords:** observability

### [Zero Cold Starts: Serverless AI Agents on Akamai Functions](https://www.youtube.com/watch?v=Zf_e45GiNCE)
- **Speaker:** Thorsten Hans · **Date:** 2026-10-10
- Not covered in the notebook answer.

### [How to Know When an AI Agent Can Work Unsupervised](https://www.youtube.com/watch?v=_4Ph2dhmUFI)
- **Speaker:** Evan Kormos, Coinbase · **Date:** 2026-10-19
- Policies, separating build vs. run state, DAGs; hill-climb toward unsupervised work.
- **Keywords:** earned autonomy

### [A Valid Key Let an AI Agent Delete Production](https://www.youtube.com/watch?v=JxNCuXkSWyQ)
- **Speaker:** Sagar Batchu, Speakeasy · **Date:** 2026-11-02
- Gemini cites 82% running agents vs 32% with governance; intersect credential, agent and owner policy.
- **Keywords:** governance

## Shared themes and disagreements
- Shared: autonomy follows from scoped identity plus observability.

## Glossary
| Term | Definition |
|---|---|
| Token exchange | Swapping a token for a narrower delegated one (RFC 8693) |

## Background and context
- RFC 8693 defines OAuth token exchange via a security token service, including delegation with the `act` claim and narrowed scope/lifetime ([RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html)).
- Docker describes its MCP Gateway as secure, centralized orchestration of AI tools through containerized MCP servers ([Docker docs](https://docs.docker.com/ai/mcp-catalog-and-toolkit/mcp-gateway/)).

## References
- Videos: [sJ2jc7leKBk](https://www.youtube.com/watch?v=sJ2jc7leKBk) · [BqZrTdgBaPw](https://www.youtube.com/watch?v=BqZrTdgBaPw) · [wEc9aG7cRQc](https://www.youtube.com/watch?v=wEc9aG7cRQc) · [bUJgirn4_yc](https://www.youtube.com/watch?v=bUJgirn4_yc) · [vSx5IULvBns](https://www.youtube.com/watch?v=vSx5IULvBns) · [oUZEt4EiPbk](https://www.youtube.com/watch?v=oUZEt4EiPbk) · [ZUZVNKFSmTM](https://www.youtube.com/watch?v=ZUZVNKFSmTM) · [YNT7Plf9KIg](https://www.youtube.com/watch?v=YNT7Plf9KIg) · [Zf_e45GiNCE](https://www.youtube.com/watch?v=Zf_e45GiNCE) · [_4Ph2dhmUFI](https://www.youtube.com/watch?v=_4Ph2dhmUFI) · [JxNCuXkSWyQ](https://www.youtube.com/watch?v=JxNCuXkSWyQ)
- https://www.rfc-editor.org/rfc/rfc8693.html
- https://docs.docker.com/ai/mcp-catalog-and-toolkit/mcp-gateway/
- Gemini notebook `d1bc1625-638b-48c2-b8ab-5c968ed40df5`
- Index: [[README]]
