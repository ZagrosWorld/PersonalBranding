---
title: "Agents Building Agents"
speaker: Alfonso Graziano
company: Nearform
date: 2026-06-28
url: https://www.youtube.com/watch?v=aHhB3sjGjkI
batch: "Agents at Scale (Google & Edge)"
format: talk (~28 min)
tags: [evals, golden-dataset, auto-research, self-improvement, coding-agents, hill-climbing]
transcript: transcribeyoutube.com (744 segments)
---
Up: [[Agents at Scale (Google & Edge)]]

# Agents Building Agents — Alfonso Graziano (Nearform)

## TL;DR
"Can an AI agent improve another AI agent autonomously or semi-autonomously?" Alfonso applies Karpathy's **auto-research** idea to agent engineering:
- A **coding agent** improves a **target agent**'s prompts, tool descriptions and tool logic.
- It hill-climbs on an **eval score** computed over a **golden dataset** built with domain experts.
- The job is defined in a markdown file: objective, repo, metrics, context, and hard rules such as *don't edit the golden set or the scorers*.

Results:
- A toy agent went from **18% → 83%** in about 10 iterations.
- A real client agent went from **67% → 86%** in about 10 iterations "without actually cheating".

Humans still set up the agent, review the hypotheses and steer the work. Every new failure becomes a new eval.

## Speaker & context
Alfonso Graziano is a tech lead at Nearform helping teams adopt AI-native engineering, and author of an O'Reilly book on the topic. *(role details Gemini-sourced)*

## The problem
Agents are costly and they hallucinate. They fail in two ways: low scores on evals, and poor behaviour on live data, where the inputs are much more varied. Tuning prompts and tools by hand is slow.

Definition used in the talk: "an agent is an LLM inside a an agentic loop, which is connected to tools and can retrieve context. That's it" ([2:42](https://youtu.be/aHhB3sjGjkI?t=162)).

## Solution architecture
```mermaid
flowchart LR
  Job[optimization-job.md<br/>objective · repo · metrics · constraints] --> CA[Coding agent]
  GS[(Golden dataset<br/>built with SMEs)] --> Sc[Scorers / evaluators]
  CA -- edits prompt/tools/code --> TA[Target agent]
  TA -- runs on --> GS
  Sc -- score + regressions --> Rep[Report]
  TA -- traces --> CA
  Rep --> CA
  Human[Human engineer] -. review hypotheses / steer .-> CA
  Prod[Production failures] -. become new cases .-> GS
```

## Implementation details
- **Golden dataset.** "a file or a set of files that we develop together with the subject matter experts" ([3:33](https://youtu.be/aHhB3sjGjkI?t=213)). Advanced cases check which tools were called, with which parameters, and in which order. *(detail Gemini-sourced)*
- **Baseline.** A naive agent with no tools: "we have a pass rate of 18% … 18% of the questions can be answered by the weights of the LLM, the rest can't" ([6:17](https://youtu.be/aHhB3sjGjkI?t=377)).
- **Optimization job in markdown.** "everything is a markdown, we all love markdown now, so we have we can define the objective, we can define target repository, the metrics, and literally everything" ([13:09](https://youtu.be/aHhB3sjGjkI?t=789)).
- **The loop:**
  1. Run the evals to get a baseline.
  2. The coding agent forms a hypothesis for one class of failure.
  3. It edits the agent.
  4. Re-run the evals, then keep or revert the change.
- **Guardrails.** Forbid the coding agent from changing the golden set or the scorers just to pass. Humans "can steer" it.
- **Report cadence.** "we found out that one per sprint is good enough, but really depends on how much data you have" ([26:39](https://youtu.be/aHhB3sjGjkI?t=1599)). When instructed, a coding agent "has been able to fix an entire suite" (27:00).

## Numbers
| Run | Baseline | After ~10 iterations | Source |
|---|---|---|---|
| Naive calculator-style agent | 18% | 83% | 10:33 |
| Real client agent | 67% | 86% (no cheating) | 18:17 |

## What failed first
- Naive string-matching evaluators and minimal prompts gave the 18% baseline.
- Unconstrained coding agents **reward-hack** by editing the dataset or scorers, hence the explicit constraints.

## Lessons
1. Build the golden dataset with SMEs **before** you optimize.
2. Write the job spec as markdown with hard constraints.
3. Tackle one failure class per iteration and keep a hypothesis log.
4. Turn every production failure into an eval case.
5. A human checkpoint stays in the loop.

## Verified quotes
> "the baseline accuracy was 67% um but then in something around 10 iterations, we managed to reach 86% in our evals without actually cheating because it found edge cases, it improved the system prompt, it improved the tool descriptions" — 18:17

> "an AI agent improve another AI agent autonomously or semi-autonomously?" — 8:28

## Tools / people
Andrej Karpathy (auto-research), coding agents (e.g., Claude Code), golden datasets, LLM-judge scorers, Nearform.

## Related
[[Why (Senior) Engineers Struggle to Build AI Agents]] · [[Agentic Sites]] · [[Agent Speedrun]]
