---
title: "Agentic Engineering: Working With AI, Not Just Using It"
speaker: ["Brendan O'Leary"]
company: "Kilo Code (per captions; not in metadata title)"
date: 2026-04-07
url: https://www.youtube.com/watch?v=BEKc4P87XKo
batch: "Agentic Engineering Practice"
format: "recorded talk (~27 min, slides, no Q&A)"
tags: [agentic-engineering, context-engineering, research-plan-implement, agents-md, skills, mcp, vendor-talk]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agentic Engineering Practice]]

# Agentic Engineering: Working With AI, Not Just Using It — Brendan O'Leary (Kilo Code)

The speaker's name comes from metadata; the captions never say it. He says he works at "Kilocode" ([21:01](https://youtu.be/BEKc4P87XKo?t=1261)) and previously at "GitLab" ([16:27](https://youtu.be/BEKc4P87XKo?t=987)).
- **Coverage:** all 803 available caption segments read (0:00–27:01). No caption-free stretches of 10 s or more. No Q&A.

## TL;DR
- **Opening claim:** "90% of engineers" ([0:27](https://youtu.be/BEKc4P87XKo?t=27)) use or have used AI tools; maybe half use them regularly. Most can't explain their workflow.
- **Short history:** line completion → whole functions (2022, Copilot) → 2025 agents that execute and open PRs.
  - Quotes "Armin" (Flask creator, [2:21](https://youtu.be/BEKc4P87XKo?t=141)): "We're now working with them" ([2:30](https://youtu.be/BEKc4P87XKo?t=150)). Armin gained "30% of time" ([4:03](https://youtu.be/BEKc4P87XKo?t=243)) by knowing what to hand off.
- **Mental model:** an energetic, well-read, often confidently wrong junior developer. Fast and ego-free, but with no judgment or business context; code can be technically correct and contextually wrong.
- **Context engineering** (citing "Karpathy", [4:37](https://youtu.be/BEKc4P87XKo?t=277)):
  - Context is expensive: chat history is resent as input tokens.
  - Quality degrades past "50% full" ([5:30](https://youtu.be/BEKc4P87XKo?t=330)), the "dumb zone" ([5:50](https://youtu.be/BEKc4P87XKo?t=350)). Always-on MCP servers bloat it.
  - Bad context can "poison everything" ([6:02](https://youtu.be/BEKc4P87XKo?t=362)). Steering back after a wrong path lets negative patterns creep back in.
- **Four context tactics:**
  1. Persist: "scratch pads" ([7:24](https://youtu.be/BEKc4P87XKo?t=444)), memory files, agents.md.
  2. Select: @-mentions; disable unused MCPs.
  3. Compress: summarize after debugging.
  4. "isolate context" ([8:30](https://youtu.be/BEKc4P87XKo?t=510)): parallel agents and sessions.
  - Habits: one task per session; watch the context meter; if in doubt, start a "new session" ([10:54](https://youtu.be/BEKc4P87XKo?t=654)) seeded with an agent-written summary.
- **Anecdote:** a "Balsamiq" ([9:42](https://youtu.be/BEKc4P87XKo?t=582)) wireframe in "Comic Sans" ([9:50](https://youtu.be/BEKc4P87XKo?t=590)) came back from interns as a Comic Sans prototype. The context failure was the manager's fault.
- **"research plan implement"** loop ([11:41](https://youtu.be/BEKc4P87XKo?t=701)), cataloged at "path.kilo.ai" ([11:27](https://youtu.be/BEKc4P87XKo?t=687)):
  - "Dex Horthy" ([13:26](https://youtu.be/BEKc4P87XKo?t=806)): a bad line of research can be hundreds of lines of bad code.
  - **Research** in read-only "ask mode" ([13:51](https://youtu.be/BEKc4P87XKo?t=831)) produces a document the human reviews.
  - **Plan:** files to change, verification and tests, explicit scope, stored in a "plans" folder ([15:40](https://youtu.be/BEKc4P87XKo?t=940)). A precise enough plan lets a "cheaper model" implement it ([15:59](https://youtu.be/BEKc4P87XKo?t=959)).
  - **Implement** in a fresh session; commit often and treat local git as a first PR review.
  - AI can only "amplify" thinking ([17:25](https://youtu.be/BEKc4P87XKo?t=1045)).
- **Configuration buckets:**
  - Modes: ask, code, architect.
  - "agents.md" ([7:25](https://youtu.be/BEKc4P87XKo?t=445)) is always loaded: conventions, build and test commands, pre-commit requirements.
  - "skills" ([19:39](https://youtu.be/BEKc4P87XKo?t=1179)) are on-demand playbooks.
  - Also: rules, worktrees for parallel agents, auto-approve levels to tune over time.
- **Kilo power tips:** @-mentions, slash commands (new task, condense), "add to Kilocode" ([21:49](https://youtu.be/BEKc4P87XKo?t=1309)), autocomplete in prompts; surfaces in CLI, mobile, cloud and Slack.
- **MCP caution:** an unused "Postgres MCP" ([24:12](https://youtu.be/BEKc4P87XKo?t=1452)) wastes tokens and can confuse the agent.
- **Internal APIs, four options:** an OpenAPI/"Swagger" spec ([24:48](https://youtu.be/BEKc4P87XKo?t=1488)); convert to markdown; a reference URL for docs that change; a custom MCP for multi-system workflows.
- **Plug:** "Kiloclaw" ([26:00](https://youtu.be/BEKc4P87XKo?t=1560)) for safer OpenClaw. Advice: get "reps" ([26:20](https://youtu.be/BEKc4P87XKo?t=1580)).

## Architecture
```mermaid
flowchart LR
  R[Research ask mode read only] --> RD[Research doc human review]
  RD --> P[Plan file scope tests]
  P --> I[Implement fresh session code mode]
  I --> G[Local git commits as first review]
  G --> PR[Pull request]
  CTX[agents md always on] --> I
  SK[Skills on demand] --> I
```

## Evidence
- The 90% and 30% figures are cited without sources. The rest is practitioner advice. Vendor talk.

## Lessons
- Spend human time on research and plan. Reset context instead of steering a poisoned session. Prune MCPs.

## Quotes
- "We're now working with them." ([2:30](https://youtu.be/BEKc4P87XKo?t=150))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Software factories:** research→plan→implement, with reviewed artifacts at each gate, is a lightweight factory pipeline. Plans in a repo folder make it auditable.
- The 50% "dumb zone" is a heuristic, not a measured threshold.

## Key concepts (prospective pages)
[[Research plan implement]] · [[Context poisoning]] · [[Context isolation]] · [[agents.md]] · [[Agent modes]]

## Open questions
- Is there evidence for the 50% degradation threshold?

## References
- Talk: https://www.youtube.com/watch?v=BEKc4P87XKo
