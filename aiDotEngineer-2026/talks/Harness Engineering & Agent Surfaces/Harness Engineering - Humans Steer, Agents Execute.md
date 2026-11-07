---
title: "Harness Engineering: How to Build Software When Humans Steer, Agents Execute"
speaker: [Ryan Lopopolo]
company: OpenAI
date: 2026-04-16
url: https://www.youtube.com/watch?v=am_oeAoUhew
batch: "Harness Engineering & Agent Surfaces"
format: keynote (~18 min) + moderated Q&A (~27 min)
tags: [harness-engineering, code-is-free, non-functional-requirements, review-agents, custom-lints, garbage-collection-day, monorepo-structure, codex, skills]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Harness Engineering & Agent Surfaces]]

# Harness Engineering — Ryan Lopopolo (OpenAI)

Captions spell the name "Lepopolo"; the metadata title says Lopopolo. The Q&A moderator, from Latent Space, is not named in the transcript.

Coverage (audit 2026-11-07): all 1,249 caption segments, 0:05–46:13 (keynote 0:05–18:28, then Q&A with a Latent Space host), read end to end from the saved JSON.

## TL;DR
- For 9 months his team built software only through agents, and he banned his team from touching their editors. "Code is free"; the scarce resources are **human time, human and model attention, and model context window** ([4:44](https://youtu.be/am_oeAoUhew?t=284)).
- A good patch involves around 500 small decisions about underspecified **non-functional requirements**. The engineer's job is to write those down where agents see them: docs, ADRs, persona docs, lints, tests and review agents. "Everything I've talked about here today is a prompt." ([15:10](https://youtu.be/am_oeAoUhew?t=910))
- Context gets compacted away over a long run, so requirements have to be re-injected **just in time**: lint and test failures carrying remediation text, and reviewer agents (security, reliability, front-end architect) running on every push.
- They test the source code itself: files ≤350 lines, package privacy, dependency edges, deduplicated Zod schemas, a single async helper. The monorepo grew to 750 pnpm packages.
- **Garbage collection day** (Fridays): turn the week's review feedback into lints, docs and review-agent personas so slop goes away permanently.
- "Every time I have to type continue to the agent is like a failure of the harness." ([33:19](https://youtu.be/am_oeAoUhew?t=1999))

## The problem
Agents produce code freely, but humans become the blocker on review and merge. On a team of three, each engineer producing "three to five PRs per day" made merge conflicts "super miserable" ([37:04](https://youtu.be/am_oeAoUhew?t=2224)). Agents also optimize "for local coherence of a package rather than using like our shared utilities" ([21:56](https://youtu.be/am_oeAoUhew?t=1316)).

## Solution architecture
```mermaid
flowchart LR
  T[Ticket] --> CX[Codex = entry point<br/>5-10 skills: launch app,<br/>observability stack, Chrome DevTools daemon]
  CX --> P[Patch]
  P --> L[Custom ESLint + source-structure tests<br/>≤350 lines, package privacy, dep edges,<br/>one async helper, deduped Zod]
  L -->|failure message = remediation prompt| CX
  P --> RA[Persona review agents on every push<br/>security, reliability, front-end, QA plan]
  RA -->|P2+ findings| CX
  RA --> PR[PR hub: humans + agents<br/>implementer may accept, defer, reject]
  PR --> M[Merge]
  HF[Human review feedback] --> GC[Friday garbage collection day]
  GC --> DOCS[Docs, lints, reviewer personas in repo]
  DOCS --> L
  DOCS --> RA
```
- Outside in: the repo is set up so Codex invokes the tools itself, rather than being spawned inside a shell ([20:23](https://youtu.be/am_oeAoUhew?t=1223)). When they switched from raw CDP to a daemon, he didn't notice "for like 3 weeks" ([22:59](https://youtu.be/am_oeAoUhew?t=1379)).
- Don't over-constrain feedback: requiring every comment to be addressed risks "your coding agent being bullied by all of the reviewers" ([29:44](https://youtu.be/am_oeAoUhew?t=1784)).

## Additional source detail (audit)
- **Free code changes prioritization** ([5:12](https://youtu.be/am_oeAoUhew?t=312)–[6:15](https://youtu.be/am_oeAoUhew?t=375)): P3s that never got done now "get kicked off immediately. Maybe 4X in parallel" and you pick one. Internal tools ship with localization from day one, for colleagues in London, Dublin, Paris, Brussels, Zurich and Munich.
- **Migrations finish** ([7:16](https://youtu.be/am_oeAoUhew?t=436)–[8:20](https://youtu.be/am_oeAoUhew?t=500)): with "15 agents" you can drive the last parts of a six-month migration to completion, which makes the codebase "the same" and keeps tokens predictable.
- **Bespoke lint example** ([12:20](https://youtu.be/am_oeAoUhew?t=740)–[13:20](https://youtu.be/am_oeAoUhew?t=800)): a lint that checks every `fetch` call is wrapped with a retry and a timeout. Security and reliability review agents check things like "are there timeouts and retries on this bit of network code?" and whether interfaces are "impossible to misuse".
- **Just-in-time React example** ([25:30](https://youtu.be/am_oeAoUhew?t=1530)–[26:20](https://youtu.be/am_oeAoUhew?t=1580)): let the agent prototype UI freely, then at lint or test time require small, stateless components with local hook dependencies for snapshot tests.
- **More prompt surfaces** ([15:22](https://youtu.be/am_oeAoUhew?t=922)–[16:25](https://youtu.be/am_oeAoUhew?t=985)): agent SDKs embedded in tests review the code for acceptability. He had Codex turn OpenAI's prompting cookbooks into a prompt-writing skill.
- **QA-plan leverage** ([16:25](https://youtu.be/am_oeAoUhew?t=985)–[17:40](https://youtu.be/am_oeAoUhew?t=1060)): one product-minded engineer documented features, critical user journeys and how to write a QA plan. Every user-facing PR now needs one, and a review agent checks what media is attached as proof.
- **Car setup** ([32:47](https://youtu.be/am_oeAoUhew?t=1967)–[33:20](https://youtu.be/am_oeAoUhew?t=2000)): kick off a task, tether to the phone, and let skills say "go until the tests are green". The dream is "50 agents running 24/7".
- **Uniformity** ([34:35](https://youtu.be/am_oeAoUhew?t=2075)–[35:40](https://youtu.be/am_oeAoUhew?t=2140)): one bounded-concurrency helper, one instrumented side-effect command, one ORM, one language, one CI-script style. "empower someone on your team to be a dictator", or agree it together.
- **Plans** ([39:44](https://youtu.be/am_oeAoUhew?t=2384)–[40:40](https://youtu.be/am_oeAoUhew?t=2440)): he has used ExecPlans ("exact plans", a published proto-skill for milestones and acceptance criteria), but not harness plan mode; he expects a ticket to suffice.
- **Future** ([42:55](https://youtu.be/am_oeAoUhew?t=2575)–[45:45](https://youtu.be/am_oeAoUhew?t=2745)): the agents' QA smoke-testing of built artifacts started at zero, so agents had to build their own tools to download, launch and probe critical journeys.

## Numbers (speaker claims)
- 9 months of agent-only development; GPT 5.2 (late 2025) was "the magic moment" ([3:12](https://youtu.be/am_oeAoUhew?t=192)).
- Host: "over a billion output tokens a day. That's like over a thousand dollars" ([18:51](https://youtu.be/am_oeAoUhew?t=1131)).
- About 500 decisions per patch ([8:55](https://youtu.be/am_oeAoUhew?t=535)); a 350-line file cap ([13:37](https://youtu.be/am_oeAoUhew?t=817)); "750 packages in the PNPM workspace" ([34:24](https://youtu.be/am_oeAoUhew?t=2064)).
- 3–5 PRs per engineer per day on a team of 3.
- Token split is roughly "a third a third a third": planning/tickets/docs, implementation, and CI ([39:43](https://youtu.be/am_oeAoUhew?t=2383)).
- A 30-minute commute run with the laptop buckled into the backseat.

## What failed / tried first
- A single-package Electron app turned into "a mess" with no package privacy, which led to the 750-package restructure ([33:52](https://youtu.be/am_oeAoUhew?t=2032)).
- Human code review as the gate, which caused long-open PRs and merge conflicts.
- Plans approved without reading them encode bad instructions. If you use plans, put them up as their own PRs with line-by-line human review ([40:45](https://youtu.be/am_oeAoUhew?t=2445)).

## Lessons
- Make the codebase uniform: one ORM, one language, one concurrency helper. That makes tokens predictable and context transferable.
- Write lint and test errors as remediation prompts ("parse don't validate at the edge").
- Keep skills few and deep, and hide fast-changing infrastructure behind them.
- Ride first-party harnesses (Codex, Claude Code), since labs post-train models inside them.
- Code as a build artifact: the "LLM as fuzzy compiler", with the harness as the optimization passes. Swapping models is like swapping LLVM for Cranelift ([42:19](https://youtu.be/am_oeAoUhew?t=2539)).
- Getting started: use agents to write tests for existing code, then automate wherever your own time goes.

## Quotes
- "Code is free." ([2:11](https://youtu.be/am_oeAoUhew?t=131))
- "The important thing is not the code, but the prompt and the guardrails that got you there." ([6:52](https://youtu.be/am_oeAoUhew?t=412))
- "You can just prompt things." ([15:10](https://youtu.be/am_oeAoUhew?t=910))
- "All the harness should do is surface instructions to the model at the right time." ([24:30](https://youtu.be/am_oeAoUhew?t=1470))

## Tools and companies
OpenAI Codex (app server, SDK), GPT-5.2 and GPT-5.4 (auto-compaction), Chrome DevTools Protocol, ESLint, pnpm, Zod, Electron, GitHub, Symphony (OpenAI's agent orchestrator, code as a spec-compiled artifact), ExecPlans ("exact plans" in captions), Claude Code, OpenCode, Kafka (analogy), LLVM/Cranelift (analogy), Latent Space, Slido.

## Q&A
Covered above: workflow (ticket → Codex with skills), avoiding the bitter lesson (minimal just-in-time context will never become obsolete), harness choice, collaboration through markdown plus GitHub PRs, getting started, the car setup, progressive disclosure through repo structure, code review at speed, token split and plan mode, code as a disposable artifact, and the future (a quarter's token budget plus ranked priorities and metrics, with agents also covering QA smoke tests, triage, PII checks and runbooks).

## Our analysis: layered context for Mahdi
- **Reliable AI:** the core loop is to turn each repeated human review comment into a mechanical check. It's the most concrete harness recipe in the corpus so far.
- **Software factory:** garbage collection day plus persona review agents is a direct template for our pipeline. Our verify_deep checker is the same idea: a failure message that tells the agent what to fix. See [[Software Factories]] and [[Trust in Software Factories]].
- **Personal brand:** every-continue-is-a-harness-failure is highly quotable.
- **Founder:** for a solo founder, a few deep skills plus structure tests deliver most of the leverage; there's no need for 750 packages early on.
- **Caveat:** the context is an internal OpenAI team with very large token budgets.

## Key concepts
[[Harness engineering]] · [[Code is free]] · [[Non-functional requirements]] · [[Just-in-time context]] · [[Review agents]] · [[Garbage collection day]] · [[LLM as fuzzy compiler]]

## Open questions
- How do they measure the slop reduction? (described as "reduce, reduce, reduce", no metric)
- What does a billion tokens a day cost compared with the output value? (not discussed)

## References
- Talk: https://www.youtube.com/watch?v=am_oeAoUhew
- Ryan Lopopolo, "Harness Engineering" (article, mentioned); Latent Space episode (mentioned)
