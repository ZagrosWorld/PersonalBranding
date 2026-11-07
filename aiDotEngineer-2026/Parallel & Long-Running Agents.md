---
tags: [ai-engineer, agents, parallel-agents, long-running-agents, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 01
parent: Agents in Production
videos: 7
notebook: 14e84e61-f27e-4ed6-ac2b-362594801b45
updated: 2026-11-07
---

# Parallel & Long-Running Agents

## TL;DR
- One-shot LLM calls don't hold up on big tasks. Long-running work needs harnesses, task decomposition and loops.
- Parallel sub-agents run in isolated spaces (git worktrees, Docker sandboxes, browser runtimes) so they don't collide.
- Verifiers and test suites ("ship on evidence, not vibes") decide whether agent output is correct.
- Context is managed with hierarchical docs and recursive language models (RLM).
- The developer's role shifts from coder to supervisor of an automated system.

## Talk notes
> 7 talks · all 7 transcripts fetched; each talk has a deep note in `talks/Parallel & Long-Running Agents/`.

| Talk | Speaker | Note |
|---|---|---|
| Automating Large Scale Refactors with Parallel Agents | Robert Brennan, OpenHands | [[Automating Large Scale Refactors with Parallel Agents]] |
| What the Best Agents Share | Mardu Swanepoel, Flinn AI | [[What the Best Agents Share]] |
| RLM: Recursive Language Models for Large Codebases | Shashi, Superagentic AI | [[RLM - Recursive Language Models for Large Codebases]] |
| Autonomous Agents for Scientific Tasks | Sina Shahandeh, Radicait | [[Autonomous Agents for Scientific Tasks]] |
| Your Finance Agent's Bottleneck Is You | Ramana Siddanth Emani, Auditoria AI | [[Your Finance Agent's Bottleneck Is You]] |
| How to Build Financial Agents That Work Across the Web | Jay Sahnan & Arik Bird, Browserbase | [[How to Build Financial Agents That Work Across the Web]] |
| How to Test Your Agents on Real Tasks With Harbor | Xander Song, Arize AI | [[How to Test Your Agents on Real Tasks With Harbor]] |

## Key ideas

### 1. Decompose, then parallelize
Split large work (e.g. refactors across hundreds of files) into PR-sized batches that one agent can one-shot, then fan out sub-agents. The goal is ~90% automation with human checkpoints, not 100%. See [[Multi-Agent Architectures]] and [[Coding Agents in Practice]]-family batches.

### 2. Isolation and sandboxing
Docker sandboxes (Harbor), git worktrees (finance agents, OpenHands) and browser runtimes (Stagehand) keep agents from conflicting or causing unintended side effects.

### 3. Verification over vibes
Verifiers are scripts run after a task that check its side effects and return pass/fail. Keep tasks and verifiers fixed while changing the harness. Related: [[Agent Observability]]-family batches.

### 4. Context management for long horizons
Hierarchical, Obsidian-style linked Markdown maps of a codebase, and RLMs that recursively call sub-models or spawn sub-agents. Related: [[Agent Context Management & Simulation]]-family batches.

### 5. How much human?
- **Remove the human:** "Goals" (set-and-forget objectives) and "Dreaming" (background compaction of sessions), from the finance-agent talk.
- **Keep the human:** OpenHands and Harbor stress review of intermediate trajectories and CI-style gates.

### 6. APIs vs. browsers
MCP and APIs make clean integrations, but legacy portals behind logins and anti-bot walls need browser agents. Related: [[Building & Securing MCP Servers]]-family batches.

```mermaid
flowchart LR
  T[Big task] --> D[Decompose into PR-sized units]
  D --> P{Parallel sub-agents}
  P --> W[Git worktrees]
  P --> S[Docker sandboxes - Harbor]
  P --> B[Browser runtime - Stagehand]
  W & S & B --> V[Verifiers: pass / fail]
  V -->|fail| D
  V -->|pass| H[Human checkpoint ~10%]
  H --> M[Merge / ship]
  C[Context: hierarchical docs + RLM] -.-> P
```

```mermaid
flowchart TB
  subgraph Oversight
    A[Goals & Dreaming: fewer humans] --- B[Trajectory review & CI gates: humans stay]
  end
```

## Per-video notes
> Speakers and dates come from the YouTube metadata. Gemini's answer mixed up some speaker names, so the metadata wins.

### [Automating Large Scale Refactors with Parallel Agents](https://www.youtube.com/watch?v=rcsliSIy_YU)
- **Speaker:** Robert Brennan (OpenHands) · **Date:** 2026-01-08
- Maintenance, tech-debt cleanup and refactors across hundreds of files, using OpenHands and dependency-graph views.
- Split the codebase into human-sized, PR-sized batches that one agent can one-shot.
- Agent trajectories are made of actions and observations, tracked with the OpenHands agent SDK.
- Aim for ~90% automation, with human review at intermediate checkpoints.
- **Keywords:** refactoring, OpenHands, task decomposition, trajectories

### [What the Best Agents Share](https://www.youtube.com/watch?v=7CrPrHgoEYk)
- **Speaker:** Mardu Swanepoel (Flinn AI) · **Date:** 2026-05-26
- Gemini summarized this as "Patterns for Long-Running Agents"; the mapping is inferred.
- Focus modes (e.g. planning or research) narrow the agent's action and input space and improve quality and eval metrics.
- "Speed to understanding" beats speed to outcome: grasp user intent before producing output.
- Personalization and organizational playbooks (e.g. Harvey's legal playbooks) copy expert workflows.
- Visible task progress and structured steps keep users aligned with the agent.
- **Keywords:** focus modes, speed to understanding, playbooks, personalization

### [RLM: Recursive Language Models for Large Codebases](https://www.youtube.com/watch?v=8oyalrfwgjw)
- **Speaker:** Shashi (Superagentic AI) · **Date:** 2026-07-12
- Demo of an RLM terminal UI for large-context repositories and sub-agent logic.
- A primary agent spawns sandboxed sub-agents to parallelize multi-file tasks.
- Says major coding platforms use recursive or parallel context patterns.
- **Keywords:** RLM, recursion, sub-agents, large codebases

### [Autonomous Agents for Scientific Tasks](https://www.youtube.com/watch?v=XLEYtv3cMlw)
- **Speaker:** Sina Shahandeh (Radicait) · **Date:** 2026-07-18
- Coding agents plateau on open-ended science because they run out of ideas ("research taste").
- Hierarchical code-component maps (Obsidian-style linked Markdown) help agents break down codebases and find what to improve.
- Implement-and-simulate loops are largely solved. Multimodal observation, such as judging subtle findings in medical images, is still the bottleneck.
- References Andrej Karpathy's auto-research repo.
- **Keywords:** scientific discovery, research taste, hierarchical docs, multimodal

### [Your Finance Agent's Bottleneck Is You](https://www.youtube.com/watch?v=z0sh8HyTrDo)
- **Speaker:** Ramana Siddanth Emani (Auditoria AI) · **Date:** 2026-07-29
- Human attention and the developer's harness are the main bottlenecks for production finance agents.
- Git worktrees let parallel sub-agents work in isolated folders without conflicts.
- Organizational Skills (workflows) plus MCP connections (auth gateways, logging) standardize execution.
- "Goals" and "Dreaming" gradually take humans out of the loop.
- **Keywords:** finance agents, git worktrees, skills, MCP, goals, dreaming

### [How to Build Financial Agents That Work Across the Web](https://www.youtube.com/watch?v=DZ24Xbm9Joc)
- **Speakers:** Jay Sahnan & Arik Bird (Browserbase) · **Date:** 2026-10-25
- Browser agents reach protected sites, login portals and anti-bot walls that have no API or MCP. Use cases at Ramp, Bill and Stripe.
- Stagehand's primitives: Observe (find elements), Act (interact), Extract (turn page data into Zod schemas).
- Scales across many corporate sites (SEC filings, investor pages, registries) without captcha interruptions.
- **Keywords:** browser agents, Stagehand, Zod, web extraction

### [How to Test Your Agents on Real Tasks With Harbor](https://www.youtube.com/watch?v=kRJjSOYqW0I)
- **Speaker:** Xander Song (Arize AI) · **Date:** 2026-10-26
- Harbor is open source and evaluates agents on real tasks in isolated Docker sandboxes.
- Verifiers check side effects after a run and return a binary reward.
- Hold tasks and verifiers constant and iterate on the harness: ship on evidence, not vibes.
- Ecosystem: local and hosted UIs, experiment tracking, metrics, and an MCP server for Claude, Codex and Cursor.
- **Keywords:** Harbor, verifiers, evals, Docker, MCP

## Glossary
| Term | Definition |
|---|---|
| Focus mode | A constrained state (e.g. planning, research) that limits an agent's actions and inputs to improve quality |
| Harbor | Open-source framework: tasks in Markdown, Docker environments, and verifiers |
| Verifier | A post-task script that checks side effects and returns pass/fail |
| Git worktree | An extra linked checkout of the same repo, so parallel agents work in separate folders |
| Stagehand | Browser-automation SDK with Observe / Act / Extract primitives |
| RLM | Recursive Language Model: the model recursively calls itself or sub-agents over parts of a large context |
| Agent orchestration | Coordinating many parallel or sequential sub-agents on one large task |
| Speed to understanding | Prioritizing correct grasp of intent over fast output |

## Background and context
- **Git worktrees:** one repository can have several working trees, so more than one branch can be checked out at a time. Linked worktrees share refs but keep per-worktree files such as `HEAD` and `index` ([git-worktree docs](https://git-scm.com/docs/git-worktree)). This is why they work for parallel agents.
- **Recursive Language Models:** Zhang, Kraska and Khattab (MIT CSAIL) define RLMs as an inference paradigm that treats a long prompt as part of an external environment, a variable in a Python REPL, which the model examines, decomposes and recursively calls itself over ([arXiv 2512.24601](https://arxiv.org/abs/2512.24601)).
  - The paper reports handling inputs more than 10× beyond the context window.
  - Reported median gains with GPT-5: 26% over compaction and 13% over Claude Code ([arXiv 2512.24601](https://arxiv.org/abs/2512.24601)).
  - Listed limitations include possibly exploding sub-call costs and slow blocking sub-calls ([arXiv 2512.24601](https://arxiv.org/abs/2512.24601)).
- **Context rot:** the same paper notes that model quality degrades as prompts get longer, even within the context limit. That is the motivation for compaction and for RLMs ([arXiv 2512.24601](https://arxiv.org/abs/2512.24601)).
- **Stagehand:** Browserbase describes it as "the SDK to extract data and interact with any site on the web" ([GitHub](https://github.com/browserbase/stagehand)).
- **Harbor:** its repo describes it as a "framework for evaluating and improving agents" ([GitHub](https://github.com/laude-institute/harbor)).

## References
- Videos: [rcsliSIy_YU](https://www.youtube.com/watch?v=rcsliSIy_YU) · [7CrPrHgoEYk](https://www.youtube.com/watch?v=7CrPrHgoEYk) · [8oyalrfwgjw](https://www.youtube.com/watch?v=8oyalrfwgjw) · [XLEYtv3cMlw](https://www.youtube.com/watch?v=XLEYtv3cMlw) · [z0sh8HyTrDo](https://www.youtube.com/watch?v=z0sh8HyTrDo) · [DZ24Xbm9Joc](https://www.youtube.com/watch?v=DZ24Xbm9Joc) · [kRJjSOYqW0I](https://www.youtube.com/watch?v=kRJjSOYqW0I)
- https://git-scm.com/docs/git-worktree
- https://arxiv.org/abs/2512.24601
- https://github.com/browserbase/stagehand
- https://github.com/laude-institute/harbor
- Gemini notebook `14e84e61-f27e-4ed6-ac2b-362594801b45` (Nabat account)
- Index: [[README]]
