---
title: "Posts: Context engineering, 4 failure modes"
note: "[[notes/context-engineering-failure-modes]]"
research: "[[research/context-engineering-failure-modes]]"
pillars: [evals-and-reliability, demo-vs-production]
status: draft, needs Mahdi's review and [FILL]s
---

# Posts: Context engineering

Credit line: *Idea from IBM Technology's "Context Engineering for AI Agents: 4 Failure Modes to Avoid": https://www.youtube.com/watch?v=BwXremQ-i6I (failure-mode names from Drew Breunig's "How Long Contexts Fail")*

## LinkedIn

**Hook options**
1. A bigger context window doesn't make an AI agent smarter. Often it makes it worse.
2. The best fix for a confused AI agent is usually deleting things.
3. An AI agent can get better at long tasks by holding less.

**Post (≈220 words)**

> A bigger context window doesn't make an AI agent smarter. Often it makes it worse.
>
> In 2025, Chroma tested 18 models and found performance dropped as input got longer, even on simple tasks. They called it "context rot".
>
> IBM Technology has a good video on what this looks like inside an agent. Four ways the context goes bad:
>
> 1. Poisoning: the agent writes down a wrong conclusion and treats it as fact.
> 2. Distraction: the history gets so long the agent just repeats what it already did.
> 3. Confusion: too many tools. In one example a small model failed a task with 46 tools and passed it with 19.
> 4. Clash: the wrong note and its correction both sit in the context.
>
> The fixes all remove something:
> → Validate before saving a conclusion.
> → Compact long history into a summary and keep details in files.
> → Give the agent only the tools the job needs.
> → Delete superseded information, or start fresh.
>
> For business leaders, the point is simple: an agent that "has access to everything" is not automatically more reliable. Someone has to decide what it sees at each step.
>
> On my team, [FILL: one real practice, e.g. how you limit tools or validate agent notes].
>
> Which of the four have you hit?
>
> Video: https://www.youtube.com/watch?v=BwXremQ-i6I
> Context Rot report: https://www.trychroma.com/research/context-rot

**Hashtags:** #AIAgents #ContextEngineering #LLM #AIReliability

## X single post

**Hook options**
1. An AI agent can get better at long tasks by holding less.
2. More context ≠ more reliable agent.

**Post (≈250 chars)**
> An AI agent can get better at long tasks by holding less.
> Poisoned note → validate
> Long history → compact
> Too many tools → curate
> Contradictions → prune
> From IBM Technology: https://www.youtube.com/watch?v=BwXremQ-i6I
> #AIAgents

## X thread (7 posts)

**Hook options**
1. A bigger context window doesn't make your agent smarter. 🧵
2. 4 ways an AI agent's context goes bad, and the fix for each. 🧵

1/ A bigger context window doesn't make your agent smarter. Often it makes it worse. 🧵

2/ Chroma tested 18 models in 2025: performance dropped as input got longer, even on simple tasks. "Context rot."
https://www.trychroma.com/research/context-rot

3/ Poisoning: the agent misreads a doc, writes down a wrong conclusion, then treats its own note as fact.
Fix: validate before you save it.

4/ Distraction: after an hour of steps, the history is the strongest pattern, so the agent repeats itself.
Fix: compact into a summary, keep details in files.

5/ Confusion: every tool definition sits in context. One small model failed a task with 46 tools and passed with 19.
Fix: give it only the tools the job needs.

6/ Clash: the wrong note and its correction both stay in context.
Fix: delete the old version, or restart with the current state.

7/ Every fix removes something.
Credit: IBM Technology, "Context Engineering for AI Agents: 4 Failure Modes to Avoid"
https://www.youtube.com/watch?v=BwXremQ-i6I

**Hashtags (X):** #AIAgents #ContextEngineering

## Visual suggestion
A 2×2 grid: each square has the failure mode name, a one-line symptom and the fix verb in bold (Validate / Compact / Curate / Prune). Optional second slide: a stacked bar of what fills an agent's window (system prompt, task, tools, history, tool results).

## Best posting time
- LinkedIn: Tue-Thu, 11:30 Tehran time (09:00 CET) or 17:30 Tehran time (09:00 US Eastern). [FILL: main audience region]
- X: 17:30-19:30 Tehran time.
