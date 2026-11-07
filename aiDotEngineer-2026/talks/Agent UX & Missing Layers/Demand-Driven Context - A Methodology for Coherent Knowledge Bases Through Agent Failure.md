---
title: "Demand-Driven Context: A Methodology for Coherent Knowledge Bases Through Agent Failure"
speaker: ["Raj (surname not stated in captions or title)"]
company: IKEA (per captions; title metadata lists no speaker or company)
date: 2026-05-05
url: https://www.youtube.com/watch?v=_QAVExf_1uw
batch: "Agent UX & Missing Layers"
format: workshop (~68 min, terminal demos, extended audience Q&A)
tags: [institutional-knowledge, context-engineering, knowledge-management, demand-driven-context, gap-analysis, mcp, rag, workshop]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent UX & Missing Layers]]

# Demand-Driven Context: A Methodology for Coherent Knowledge Bases Through Agent Failure

**Speaker:** the title metadata names no speaker. In the captions he introduces himself: "I'm Raj" ([0:49](https://youtu.be/_QAVExf_1uw?t=49)), staff software engineer "at IKEA" ([0:53](https://youtu.be/_QAVExf_1uw?t=53)) in delivery and services, "more than 100 engineers" ([0:59](https://youtu.be/_QAVExf_1uw?t=59)). Held in London (audience pulse check). Caption issues: "RXP" ([12:46](https://youtu.be/_QAVExf_1uw?t=766)) likely = arXiv preprint (published "in the March", as captioned); "Pedics" ≈ product teams (unclear); MCB/rack = MCP/RAG; "AS" in Q&A = an unnamed paper/approach, unclear. Statistics he cites — McKinsey "88%" adoption vs "6%" value ([5:16](https://youtu.be/_QAVExf_1uw?t=316)–[5:21](https://youtu.be/_QAVExf_1uw?t=321)), the 40/20/20/10/10 knowledge pie, "9 billion" retrieval market ([11:50](https://youtu.be/_QAVExf_1uw?t=710)) — are his attributions, unverified. **Coverage:** all 1,789 available caption segments (0:15–67:58) read. No caption segments, cause unknown, audio not checked: 5:21–5:33, 18:52–19:12, 21:39–21:49, 25:29–25:41, 32:57–33:09, 42:17–42:30, 43:23–43:33, 61:52–62:11, 66:03–66:30, 66:52–67:04 (several during demo typing and Q&A, where some audience questions are only partly captioned). Terminal UI and slides not seen.

## TL;DR
- "Memento" ([2:51](https://youtu.be/_QAVExf_1uw?t=171)): agents are brilliant but can't hold memory beyond "15 minutes" ([3:03](https://youtu.be/_QAVExf_1uw?t=183)); their gap is "institutional knowledge" ([6:18](https://youtu.be/_QAVExf_1uw?t=378)). Even "using Replit" a full-stack app takes minutes ([4:14](https://youtu.be/_QAVExf_1uw?t=254)), yet enterprises ask why "Jira epics are not moving" ([5:06](https://youtu.be/_QAVExf_1uw?t=306)).
- Ticket analysis: green (general knowledge), orange (teachable via skills), red (institutional). He predicts "the first AGI will be a coding agent" ([6:47](https://youtu.be/_QAVExf_1uw?t=407)). Industry answer: retrieval layer; he says ~"40%" factual accuracy via RAG/graphs with documented knowledge ([7:35](https://youtu.be/_QAVExf_1uw?t=455)).
- He built "more than 20 MCPs" ([8:09](https://youtu.be/_QAVExf_1uw?t=489)); outputs are "undeterministic" ([8:50](https://youtu.be/_QAVExf_1uw?t=530)) and "nobody does e-vals" ([8:56](https://youtu.be/_QAVExf_1uw?t=536)); he ended up doing a "data entry job" for agents ([9:44](https://youtu.be/_QAVExf_1uw?t=584)), even "handwritten" context ([10:01](https://youtu.be/_QAVExf_1uw?t=601)). Enterprise knowledge: 20% outdated, 20% unreliable, 10% duplicated, "40%" "tribal knowledge" ([10:32](https://youtu.be/_QAVExf_1uw?t=632)–[10:35](https://youtu.be/_QAVExf_1uw?t=635)) — a "monolith" ([10:49](https://youtu.be/_QAVExf_1uw?t=649)) that must be broken into context blocks like microservices; vendors won't fix your knowledge base.
- Demand-driven context (preprint, [12:46](https://youtu.be/_QAVExf_1uw?t=766)): pull not push — like a "new joiner" ([13:21](https://youtu.be/_QAVExf_1uw?t=801)) given work, the agent attempts a task, fails, emits a "checklist" of missing knowledge ([15:13](https://youtu.be/_QAVExf_1uw?t=913)), the expert fills it, and the agent curates/documents it; analogous to "TDD" ([15:49](https://youtu.be/_QAVExf_1uw?t=949)). Agents "pull the information" ([14:18](https://youtu.be/_QAVExf_1uw?t=858)).
- Demo (Claude Code; Copilot at work): "skills, rules, agents and hooks" ([18:11](https://youtu.be/_QAVExf_1uw?t=1091)); an incident RCA surfaced undocumented terms; knowledge grew from "56 entities" ([23:29](https://youtu.be/_QAVExf_1uw?t=1409)) by ~6 new ones. Over "14 incidents" ([24:12](https://youtu.be/_QAVExf_1uw?t=1452)) confidence rose from ~1.5 to "4.4" ([24:53](https://youtu.be/_QAVExf_1uw?t=1493)); the agent moves from consumer to "knowledge manager" ([25:22](https://youtu.be/_QAVExf_1uw?t=1522)).
- Automation: archived work items (Jira, incidents, support) drive a gap scanner — "generates probes" ([28:19](https://youtu.be/_QAVExf_1uw?t=1699)), runs them, flags docs e.g. "1 year old" ([29:32](https://youtu.be/_QAVExf_1uw?t=1772)), classifies clean/stale/incomplete/missing/tribal, prioritizes critical/high/medium, and creates a "Kanban" board ([31:46](https://youtu.be/_QAVExf_1uw?t=1906)) of documentation tasks.
- Storage: prefer a "GitHub repository" ([33:40](https://youtu.be/_QAVExf_1uw?t=2020)) for PR review and conflict resolution; add a "meta model" ([34:48](https://youtu.be/_QAVExf_1uw?t=2088)–[35:25](https://youtu.be/_QAVExf_1uw?t=2125)) mapping business processes ↔ systems ↔ APIs ↔ jargon as a navigation map.
- Value: "knowing the unknown" ([36:51](https://youtu.be/_QAVExf_1uw?t=2211)); not being the "knowledge manager" yourself ([37:32](https://youtu.be/_QAVExf_1uw?t=2252)). Drawbacks: less useful for small teams with good docs; manual cycles painful; approach very early. Curated blocks act as a cache — "80/20" rule ([39:41](https://youtu.be/_QAVExf_1uw?t=2381)). Takeaways: repo + starter guide, live gap scanner funded with "$20" of credits ([40:53](https://youtu.be/_QAVExf_1uw?t=2453)), and a simple prompt.

## Q&A (questions partly captioned)
1. "toy examples" — used at scale? ([43:45](https://youtu.be/_QAVExf_1uw?t=2625)) Not at enterprise scale; scoped to the smallest team works best.
2. Could it "denial of service attack" team members with questions; tickets are often incomplete ([44:52](https://youtu.be/_QAVExf_1uw?t=2692))? Agreed; expects enterprise focus to shift to the knowledge gap and the "Kanban board" to become real ([46:32](https://youtu.be/_QAVExf_1uw?t=2792)).
3. Code as "source of truth" ([46:45](https://youtu.be/_QAVExf_1uw?t=2805))? Mixed results combining code and Confluence — conflicts need ranking rules ([47:26](https://youtu.be/_QAVExf_1uw?t=2846)).
4. Evolve the skill on failure? Calls it an "evolving skill" ([48:47](https://youtu.be/_QAVExf_1uw?t=2927)), untried; prefers fixing context "before retrieval" ([49:06](https://youtu.be/_QAVExf_1uw?t=2946)); a team could reach "60, 70, 80%" quality in weeks ([49:51](https://youtu.be/_QAVExf_1uw?t=2991)).
5. Retrieval cost across many docs? Per domain "around 96K tokens" ([50:50](https://youtu.be/_QAVExf_1uw?t=3050)), fits after Claude Code's "million of tokens" window ([50:37](https://youtu.be/_QAVExf_1uw?t=3037)); whole-context beat his "graph rag" trials ([51:01](https://youtu.be/_QAVExf_1uw?t=3061)).
6. Paper comparison (memory-from-conversation approaches vs documented domain knowledge).
7. Stale remote docs? Confluence dates/owners with thresholds; curated items tagged "stale, active, and clean" ([54:25](https://youtu.be/_QAVExf_1uw?t=3265)); human decides.
8. "permissions" ([54:39](https://youtu.be/_QAVExf_1uw?t=3279))? GitHub access controls; presets used to avoid taking attendees' "IP data" ([55:24](https://youtu.be/_QAVExf_1uw?t=3324)).
9. Gaps in internal tooling? Could be extended via business-process documentation.
10. "maintenance" ([58:29](https://youtu.be/_QAVExf_1uw?t=3509)) and changing truth? Flags "duplication" ([59:04](https://youtu.be/_QAVExf_1uw?t=3544)); latest human edit is source of truth; wrong-but-current docs are a human problem too; no domain over "100 K" tokens ([62:29](https://youtu.be/_QAVExf_1uw?t=3749)).
11. Using meeting "transcripts" ([66:33](https://youtu.be/_QAVExf_1uw?t=3993)) as source? Possible, institution-dependent; many meetings are noisy.

## Architecture
```mermaid
flowchart LR
  WI[Archived work items, incidents, Jira] --> AG[Agent attempts task]
  KB[Monolith knowledge base, Confluence, Slack, GitHub] --> AG
  AG -->|fails| CL[Checklist of missing knowledge]
  CL --> EXP[Domain expert answers]
  EXP --> CUR[Agent curates context blocks]
  CUR --> REPO[GitHub repo with meta model, PR review]
  REPO --> AG
  WI --> SCAN[Gap scanner probes]
  SCAN --> KAN[Kanban of documentation gaps]
```

## Evidence
- Demo on synthetic flat files; confidence scores are the agent's self-ratings (1.5 → 4.4). Preprint cited but not independently checked here.

## Lessons
- Let agent failures discover undocumented knowledge; prioritize by recurrence across work items.

## Quotes
- "knowing the unknown" ([36:51](https://youtu.be/_QAVExf_1uw?t=2211))
- "nobody does e-vals" ([8:56](https://youtu.be/_QAVExf_1uw?t=536))

## Our analysis: layered context for Mahdi
- Librarian lens: this is knowledge-gap auditing and collection development driven by patron demand — essentially reference-question analysis turned into an agent loop. Very close to Mahdi's professional identity.
- Reliable AI: self-rated confidence is weak evidence; real evals would strengthen the claim.

## Key concepts
[[Demand-driven context]] · [[Institutional knowledge]] · [[Tribal knowledge]] · [[Context engineering]] · [[Knowledge gap analysis]] · [[Meta model]] · [[MCP]] · [[Knowledge management]]

## Open questions
- Does knowledge curated this way stay accurate as systems change?

## References
- Talk: https://www.youtube.com/watch?v=_QAVExf_1uw
