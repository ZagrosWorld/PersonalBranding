---
title: "Claude Agent SDK [Full Workshop]"
speaker: ["Thariq Shihipar"]
company: Anthropic
date: 2026-01-05
url: https://www.youtube.com/watch?v=TqC1qOfiVcQ
batch: "Claude Agent SDK & Production Agents"
format: "workshop (~112 min, slides, Figma whiteboard, live prototyping, heavy Q&A)"
tags: [claude-agent-sdk, bash-is-all-you-need, agent-loop, code-generation, skills, subagents, verification, context-engineering]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Claude Agent SDK & Production Agents]]

# Claude Agent SDK [Full Workshop] — Thariq Shihipar (Anthropic)

The speaker's name comes from metadata. In the captions he gives only his Twitter handle, "TRQ212" ([104:39](https://youtu.be/TqC1qOfiVcQ?t=6279)). Captions write "Cloud Code" for Claude Code, "Google agent SDK" for the Claude Agent SDK, and "genetic search" for agentic search. **Coverage:** all 3,204 available caption segments read (0:13–112:16). Caption-free stretches: 32:27–32:53 (an audience question about skill.md vs CLAUDE.md, per the speaker's restatement), 51:43–52:57 (an audience thinking exercise he announced) and 54:04–54:22. Cause unknown, not audio-checked. Audience questions are mostly restated by the speaker. The prototyping section was cut short.

## TL;DR
- The plan for "we got 2" hours ([1:10](https://youtu.be/TqC1qOfiVcQ?t=70)) is collaborative and not canned.
- Evolution: single LLM features, then workflows, then agents (Claude Code), which build their own context.
- The SDK is built on Claude Code because Anthropic kept "rebuilding the same parts" ([4:15](https://youtu.be/TqC1qOfiVcQ?t=255)): tools, prompts, file system, skills, sub-agents, compaction, hooks, memory. Non-coding staff used Claude Code too.
- Opinions:
  - "the bash tool is the most powerful agent tool" ([8:23](https://youtu.be/TqC1qOfiVcQ?t=503)). Build on "Unix" primitives ([8:41](https://youtu.be/TqC1qOfiVcQ?t=521)).
  - Use code generation for non-coding tasks, e.g. the "weather" script example ([10:30](https://youtu.be/TqC1qOfiVcQ?t=630)).
  - Every agent gets a container or runs locally.
- Workflows are fine too: an internal bot "triages" issues ([12:11](https://youtu.be/TqC1qOfiVcQ?t=731)) by cloning the repo and testing in Docker, then returning "structured outputs" ([21:21](https://youtu.be/TqC1qOfiVcQ?t=1281)).
- Security is "Swiss cheese" defense ([13:05](https://youtu.be/TqC1qOfiVcQ?t=785)):
  - Model alignment (the "reward" hacking paper [13:40](https://youtu.be/TqC1qOfiVcQ?t=820)).
  - Harness permissions, including an "AST" parser on bash ([14:03](https://youtu.be/TqC1qOfiVcQ?t=843)).
  - Sandboxing network and file system against the "lethal trifecta" ([14:38](https://youtu.be/TqC1qOfiVcQ?t=878)); he admits he is paraphrasing it imprecisely.
- Bash as the "first code mode" ([16:12](https://youtu.be/TqC1qOfiVcQ?t=972)): save results to files, compose with grep and tail, use "FFmpeg" or LibreOffice ([16:28](https://youtu.be/TqC1qOfiVcQ?t=988)).
  - Email example: "ride sharing" spend ([18:10](https://youtu.be/TqC1qOfiVcQ?t=1090)) is easier to compute and check with grep and sums than by reading 100 emails.
  - Video example: find "quarterly" results moments ([20:15](https://youtu.be/TqC1qOfiVcQ?t=1215)).
  - "YOLO" mode stats ([19:17](https://youtu.be/TqC1qOfiVcQ?t=1157)): unknown.
- Meta-advice: "read the transcripts" ([22:00](https://youtu.be/TqC1qOfiVcQ?t=1320)).
- The loop: "gather context" ([22:26](https://youtu.be/TqC1qOfiVcQ?t=1346)), act, verify. Good agent candidates are tasks where you can "verify its work" ([23:39](https://youtu.be/TqC1qOfiVcQ?t=1419)). Plans sit between gathering and acting, at a latency cost. The SDK has "to-do" tools ([25:03](https://youtu.be/TqC1qOfiVcQ?t=1503)).
- Tools vs bash vs codegen:
  - Tools are reliable but heavy at "50 or 100 tools" ([26:13](https://youtu.be/TqC1qOfiVcQ?t=1573)). Use them for atomic, irreversible or approval actions, like the "write file tool" ([28:08](https://youtu.be/TqC1qOfiVcQ?t=1688)) or sending email.
  - Bash for composable actions and memory.
  - Codegen for dynamic logic.
  - Tip: save tool output to disk and return "the path" ([30:34](https://youtu.be/TqC1qOfiVcQ?t=1834)).
- Skills are progressive disclosure through folders, e.g. docx skills and the front-end design skill.
  - Rewrite agent code "every six months" ([35:01](https://youtu.be/TqC1qOfiVcQ?t=2101)). "we can write code 10 times faster" ([35:37](https://youtu.be/TqC1qOfiVcQ?t=2137)), so throw it out faster too.
  - The plugin "marketplace" ([38:03](https://youtu.be/TqC1qOfiVcQ?t=2283)) is v0, about discovery.
  - The SDK is like React vs "jQuery" ([39:44](https://youtu.be/TqC1qOfiVcQ?t=2384)): annoying but more powerful.
  - Give scripts "dash dash help" ([41:45](https://youtu.be/TqC1qOfiVcQ?t=2505)) for discovery.
- Q&A:
  - DB access: use a tool for masked, sensitive access; give bash or codegen with guardrails for SQL.
  - RBAC: scoped "temporary" API keys ([47:09](https://youtu.be/TqC1qOfiVcQ?t=2829)) or proxies.
  - Memory: a "memories" folder ([48:03](https://youtu.be/TqC1qOfiVcQ?t=2883)).
  - Agent-to-agent communication: existing HTTP and "named" pipes ([50:01](https://youtu.be/TqC1qOfiVcQ?t=3001)) are enough.
- Whiteboard: "spreadsheet agent" ([50:54](https://youtu.be/TqC1qOfiVcQ?t=3054)).
  - Search: headers, awk, "SQLite" over CSV ([55:27](https://youtu.be/TqC1qOfiVcQ?t=3327)), "B3" range syntax ([59:29](https://youtu.be/TqC1qOfiVcQ?t=3569)), "XML" queries ([60:14](https://youtu.be/TqC1qOfiVcQ?t=3614)). Make the problem "in-distribution" ([61:37](https://youtu.be/TqC1qOfiVcQ?t=3697)). "grown and not designed" ([57:05](https://youtu.be/TqC1qOfiVcQ?t=3425)).
  - The locked-room "Mr. Beast" analogy ([64:54](https://youtu.be/TqC1qOfiVcQ?t=3894)): give agents a computer, not papers.
  - Verification should be rule-based first, e.g. the read-before-write error. An adversarial sub-agent in a fresh context ("junior analyst at McKinsey" [69:26](https://youtu.be/TqC1qOfiVcQ?t=4166)).
  - Reversibility: code is reversible, while "doordash" computer use ([71:28](https://youtu.be/TqC1qOfiVcQ?t=4288)) is not, so add checkpoints.
  - Large data: scratch pads and sub-agents in parallel. He rarely compacts ("fifth compact" [75:57](https://youtu.be/TqC1qOfiVcQ?t=4557)) and clears context often. Credit to "Adam Wolfe" ([78:29](https://youtu.be/TqC1qOfiVcQ?t=4709)) for the bash tool at "QCon" ([78:27](https://youtu.be/TqC1qOfiVcQ?t=4707)).
- Prototyping: "simple is not easy" ([85:34](https://youtu.be/TqC1qOfiVcQ?t=5134)). A "Poké API" ([86:13](https://youtu.be/TqC1qOfiVcQ?t=5173)) agent.
  - Claude wrote a "TypeScript library" ([89:02](https://youtu.be/TqC1qOfiVcQ?t=5342)). A tools-only messages-API chat found Gen 2 water Pokémon ("Totodile" [92:25](https://youtu.be/TqC1qOfiVcQ?t=5545)).
  - In Claude Code it said "20 water" Pokémon ([94:41](https://youtu.be/TqC1qOfiVcQ?t=5681)), apparently from its own knowledge at first ("I think it just knows"), then wrote scripts.
  - "Smogon" data ([90:55](https://youtu.be/TqC1qOfiVcQ?t=5455)) for team-building around Venusaur via grep and scripts.
- Deployment: "local apps" may return ([101:03](https://youtu.be/TqC1qOfiVcQ?t=6063)), or a sandbox via "sandbox.start" ([101:37](https://youtu.be/TqC1qOfiVcQ?t=6097)). Adaptive UIs via an in-sandbox "dev server" ([102:43](https://youtu.be/TqC1qOfiVcQ?t=6163)).
- Pricing: "rate limits" then "usage-based" ([106:34](https://youtu.be/TqC1qOfiVcQ?t=6394), [106:36](https://youtu.be/TqC1qOfiVcQ?t=6396)).
- Hooks: "register them" ([107:20](https://youtu.be/TqC1qOfiVcQ?t=6440)) for deterministic checks and live context injection.
- "50 million" line codebases ([110:34](https://youtu.be/TqC1qOfiVcQ?t=6634)): "semantic search" ([111:07](https://youtu.be/TqC1qOfiVcQ?t=6667)) is brittle and not trained on; use good CLAUDE.md files and verification.

## Architecture
```mermaid
flowchart LR
  APP[Your app] --> SDK[Claude Agent SDK loop]
  SDK --> GC[Gather context grep SQL scripts]
  GC --> ACT[Act tools bash codegen]
  ACT --> VER[Verify rules hooks lint subagent]
  VER --> GC
  SDK --> FS[File system skills memories CLAUDE md]
  SDK --> SUB[Subagents protect context]
  SDK --> SBX[Container or local sandbox]
```

## Evidence
- Opinions from Anthropic practice. The live demos were partial: the Pokémon answers were partly from model knowledge. No benchmarks.

## Lessons
- Design agentic search interfaces by mapping data into formats the model knows (SQL, ranges). Verify deterministically wherever you can. Prefer reversible domains.

## Quotes
- "grown and not designed" ([57:05](https://youtu.be/TqC1qOfiVcQ?t=3425))
- "simple is not easy" ([85:34](https://youtu.be/TqC1qOfiVcQ?t=5134))

## Q&A
Integrated in the TL;DR. There were more than 25 questions throughout.

## Our analysis: layered context for Mahdi
- **Reliable AI:** the verification-first and reversibility heuristics are the most transferable ideas, and they align with the replay and evaluator talks in this batch. Bash-for-everything widens the attack surface, which his own Swiss-cheese answer acknowledges.
- **Library angle:** converting collections into query-friendly formats (SQL, XML) is exactly metadata work, and a natural framing for Mahdi.

## Key concepts (prospective pages)
[[Claude Agent SDK]] · [[Bash is all you need]] · [[Gather act verify loop]] · [[Agentic search interface]] · [[Progressive disclosure]] · [[Swiss cheese defense]] · [[Reversibility]] · [[Subagents]]

## Open questions
- How does the AST bash parser handle obfuscated commands? Did the Pokémon repo get pushed?

## References
- Talk: https://www.youtube.com/watch?v=TqC1qOfiVcQ
