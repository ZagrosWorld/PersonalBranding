---
title: "Posts: Agentic coding for modernization"
note: "[[notes/agentic-coding]]"
research: "[[research/agentic-coding]]"
pillars: [demo-vs-production, business-first-ai, leading-an-ai-team]
status: draft, needs Mahdi's review and [FILL]s
---

# Posts: Agentic coding for modernization

Credit line: *Idea from IBM Technology's "What Is Agentic Coding? How AI Agents Modernize Code": https://www.youtube.com/watch?v=PjrXaC5UsIw*

## LinkedIn

**Hook options**
1. The hard part of legacy code isn't the code. It's the knowledge nobody wrote down.
2. Same input, two services, compare the outputs. Still the safest way to modernize, with or without AI.
3. Developers spend about 58% of their time understanding code. That's where agents help most.

**Post (≈214 words)**

> The hard part of legacy code isn't the code. It's the knowledge nobody wrote down.
>
> IBM Technology walks through a bank modernizing a Java 8 monolith to add real-time AI risk scoring. The blockers will sound familiar:
> → Two modules quietly sharing a database table
> → A Java 8 to 17 upgrade surfacing old library issues
> → External systems with strict formats nobody documented
>
> The agent-assisted cycle they describe:
> 1. Analyze the codebase into a map of call paths and data flows
> 2. Propose safe boundaries for extraction
> 3. Generate tests around real behavior, edge cases included
> 4. Developers review and approve every step
> 5. Run old and new side by side and flag any difference
>
> In their example, step 1 found an undocumented order of credit checks, watch-list review and compliance validation. Missing that would have broken loan decisions.
>
> Two reality checks:
> • The video says 60-70% of dev time goes to understanding code. The best-known field study found about 58%.
> • METR's 2025 trial found experienced developers were 19% slower with AI tools on mature repos, while believing they were faster.
>
> So keep the guardrails: human approval, everything in Git, no autonomous deployment.
>
> [FILL: a migration you led and what the parallel run caught]
>
> How is your team handling legacy systems?
>
> Video: https://www.youtube.com/watch?v=PjrXaC5UsIw

**Hashtags:** #AgenticCoding #LegacyModernization #SoftwareEngineering #AI

## X single post

**Hook options**
1. Legacy code's problem is lost understanding.
2. No autonomous deployment. Still the rule.

**Post (237 chars)**
> Legacy modernization with AI agents, the safe version:
> map the code → find boundaries → generate tests → humans approve → run old and new side by side.
> No autonomous deployment.
> IBM Technology: https://www.youtube.com/watch?v=PjrXaC5UsIw

## X thread (6 posts)

**Hook options**
1. How AI agents help modernize legacy code. 🧵
2. Java 8 monolith + AI agents: the safe playbook. 🧵

1/ How AI agents help modernize legacy code, safely. 🧵

2/ The problem isn't old code. It's lost understanding: hidden shared tables, old frameworks, undocumented external formats.

3/ Step 1: the agent maps call paths and data flows. In IBM's example it found an undocumented order of credit, watch-list and compliance checks.

4/ Steps 2-4: propose safe boundaries, generate edge-case tests, developers review and approve.

5/ Step 5: run old and new side by side. Same input, compare outputs, flag differences.

6/ Reality check: METR's 2025 trial found experienced devs 19% slower with AI on mature repos. Keep humans approving and nothing auto-deployed.
https://www.youtube.com/watch?v=PjrXaC5UsIw

**Hashtags (X):** #AgenticCoding #AI

## Visual suggestion
An iceberg: visible code on top; below the waterline 'shared tables', 'Java 8', 'credit bureau formats', 'why the 2 am job runs'.

## Best posting time
- LinkedIn: Tue-Thu, 11:30 Tehran time (09:00 CET) or 17:30 Tehran time (09:00 US Eastern). [FILL: main audience region]
- X: 17:30-19:30 Tehran time.
