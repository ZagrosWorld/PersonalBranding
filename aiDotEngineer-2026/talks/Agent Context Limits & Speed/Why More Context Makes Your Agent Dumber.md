---
title: "Why More Context Makes Your Agent Dumber and What to Do About It"
speaker: [Nupur Sharma]
company: Qodo
date: 2026-06-08
url: https://www.youtube.com/watch?v=EcqMYoIV57A
batch: "Agent Context Limits & Speed"
format: talk + long Q&A (~26 min)
tags: [lost-in-the-middle, context-optimization, orchestration-paradox, 80-20-hybrid, judge-agent, code-review, multi-agent]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Context Limits & Speed]]

# Why More Context Makes Your Agent Dumber — Nupur Sharma (Qodo)

Coverage (audit 2026-11-07): all 602 caption segments, 0:14–26:14, read end to end from the saved JSON.

## TL;DR
- Models attend to the start and end of the context but drop the middle, which she calls a "U curve" ([2:52](https://youtu.be/EcqMYoIV57A?t=172)). Dumping more context in doesn't make results smarter.
- She compares context-optimization strategies by cost and effort: context engine (struggles past 600–700 repos), hierarchical summarization, knowledge graph, iterative retrieval ("library card") and self-correction with a critic node.
- **Orchestration paradox:** strong models spend tokens looking for the method instead of solving the task. Her fix is an **80/20 hybrid**: 80% free research with high-reasoning models, 20% deterministic hard gates (validation, summarization, critic) on cheaper models, plus counters and timeouts.
- **Single overloaded agent:** given four tasks, an agent does two and loses two. The fix is a mixture of specialist agents plus a **judge agent**.
- Qodo's PR-review architecture: context collector → specialist agents (security, code, Jira) → judge, which re-checks against the context engine and PR history.

## The problem
"the in between context is basically removed" ([2:52](https://youtu.be/EcqMYoIV57A?t=172)). Asked how she knows, she said Qodo benchmarks whether the context it provides is actually used in multi-agent code review ([3:23](https://youtu.be/EcqMYoIV57A?t=203)). Tool-using agentic loops "does not know where to stop" ([1:18](https://youtu.be/EcqMYoIV57A?t=78)).

## Solution architecture
```mermaid
flowchart LR
  PR[PR] --> CC[Context collector<br/>PRs, context engine, tools, Jira]
  CC -->|relevant slice only| SA[Security agent]
  CC -->|relevant slice only| CA[Code agent]
  CC -->|relevant slice only| JA[Jira/issue agent]
  SA --> J[Judge agent]
  CA --> J
  JA --> J
  J -->|re-check vs context engine,<br/>PR history, rules| OUT[Filtered review comments]
  OUT -->|accept / reject feedback| W[Suggestion weights]
  W --> J
```
Strategy trade-offs, as she describes them:
- **Context engine:** like a bouncer with ranking logic; scaling past 600–700 repos slows indexing ([5:25](https://youtu.be/EcqMYoIV57A?t=325)).
- **Hierarchical summarization:** a summary per file and folder; high upfront LLM processing on every change.
- **Knowledge graph:** high developer effort; "works wonder" for cross-file or cross-repo dependencies.
- **Iterative retrieval:** an index "like a library card"; low developer input, some cost. Her default for in-house agents ([6:59](https://youtu.be/EcqMYoIV57A?t=419)).
- **Self-correction:** a critic node checks against the original goal; adds latency.

## Additional source detail (audit)
- **Speaker** ([0:14](https://youtu.be/EcqMYoIV57A?t=14)–[0:40](https://youtu.be/EcqMYoIV57A?t=40)): Nupur, at Qodo (agentic code review), with a DevSecOps background: from deterministic pipelines that "crash... we fix them" to agents where "nothing is deterministic".
- **Evolution** ([1:03](https://youtu.be/EcqMYoIV57A?t=63)–[2:30](https://youtu.be/EcqMYoIV57A?t=150)): static 4K prompts, then tool loops where the tool "does not know where to stop", then multi-agent systems whose agents "clash in their understandings".
- **Which model where** ([11:00](https://youtu.be/EcqMYoIV57A?t=660)–[12:20](https://youtu.be/EcqMYoIV57A?t=740)): planning, discovery, tool choice and "next possible action" go to dynamic high-reasoning models. Final result shaping and critic checks go to cheaper models, which only compare goal and result.
- **Why calibration needs context** ([17:55](https://youtu.be/EcqMYoIV57A?t=1075)–[18:10](https://youtu.be/EcqMYoIV57A?t=1090)): healthcare, retail and finance teams can use the same Java framework differently, so the reviewer must learn what matters to each team.
- **Human analogy** ([21:01](https://youtu.be/EcqMYoIV57A?t=1261)–[22:00](https://youtu.be/EcqMYoIV57A?t=1320)): senior engineer, security reviewer (hard-coded API keys, SQL injection), and ISO or SOC 2 auditor ("sock to" in captions) asking about change logging.
- **Weighting detail** ([24:10](https://youtu.be/EcqMYoIV57A?t=1450)–[26:00](https://youtu.be/EcqMYoIV57A?t=1560)): findings are segmented (error vs recommendation). Weights rise or fall with acceptance and with whether past PRs implemented similar fixes. A **rule** is always highlighted. A **bug** finding the reviewer rejects repeatedly ("10 times") gets less weight. She recalls "a tough argument" with a developer who habitually hard-coded API keys.
- **Without uploaded rules** ([23:00](https://youtu.be/EcqMYoIV57A?t=1380)–[23:15](https://youtu.be/EcqMYoIV57A?t=1395)): the out-of-box mode relies on PR history, so organization-specific findings shouldn't be expected.

## Numbers
- 4K context windows in the static-prompt era.
- Context engines slow down at 600 or 700 repositories.
- 80/20 research-vs-deterministic split; counter stops after "four or five" iterations, or a 5-minute timeout ([10:10](https://youtu.be/EcqMYoIV57A?t=610)).
- No benchmark results were shown.

## What failed / tried first
- Dumping the whole codebase plus Jira and MCPs: the middle gets dropped ([3:53](https://youtu.be/EcqMYoIV57A?t=233)).
- Latest models (Opus named) researching methods in a loop: "most of the API tokens are wasted on finding a way to do it rather than doing it" ([8:34](https://youtu.be/EcqMYoIV57A?t=514)).
- One agent for testing plus review plus everything: it focuses on two of four tasks ([12:47](https://youtu.be/EcqMYoIV57A?t=767)).

## Lessons
- Give each agent only the context it needs, not everything.
- Bound exploration with counters and timeouts, then work with the last result.
- Use expensive models for open research and cheap ones for deterministic gates.
- A judge has to reconcile specialist outputs, as in her vacation example: hotel in Greece, flight to Portugal.
- Learn weights from whether developers accept suggestions. Explicit rules override history (bugs vs rules).

## Quotes
- "context engine is like a bouncer" ([4:54](https://youtu.be/EcqMYoIV57A?t=294))
- "It goes into a loop that instead of actually looking into solve the problem, they look for the method to solve the problem." ([8:34](https://youtu.be/EcqMYoIV57A?t=514))
- "we worked with 80/20 hybrid approach" ([9:04](https://youtu.be/EcqMYoIV57A?t=544))

## Tools and companies
Qodo ("Kodo" in the auto-caption; agentic code review), LangChain (inter-agent communication), Opus, Jira, MCP.

## Q&A
- **How do agents communicate?** Through LangChain: results are collected and a refined prompt is built for the next agent ([16:28](https://youtu.be/EcqMYoIV57A?t=988)).
- **Calibration?** Through PR history (similar past issues and how reviewers commented), given both to sub-agents and to the judge ([18:03](https://youtu.be/EcqMYoIV57A?t=1083)).
- **Doesn't slicing context lose the full picture for architecture decisions?** She compares it to specialist human reviewers. Architects and compliance staff can upload guidelines to a portal.
- **Isn't PR history a bad source?** It is one source. Weights grow when suggestions are accepted, and rules always surface ([24:15](https://youtu.be/EcqMYoIV57A?t=1455)).

## Our analysis: layered context for Mahdi
- **Reliable AI:** the 80/20 split is the same planner/deterministic-gate pattern as [[Brains vs Hands - How to Run AI Agents Safely in Production]].
- **Software factory:** cap exploration with counters and timeouts in every factory loop, and filter reviewer output with a judge.
- **Personal brand:** a clear phrase to cite: the orchestration paradox.
- **Founder:** iterative retrieval is the low-effort default before building any graph.
- **Caveat:** the audience challenge (sliced context hurts holistic architecture review) went unresolved.

## Key concepts
[[Lost in the middle]] · [[Orchestration paradox]] · [[80-20 hybrid agents]] · [[Judge agent]] · [[Iterative retrieval]] · [[Hierarchical summarization]]

## Open questions
- Where are Qodo's U-curve benchmarks? (mentioned, not shown)
- How are judge decisions evaluated?

## References
- Talk: https://www.youtube.com/watch?v=EcqMYoIV57A
