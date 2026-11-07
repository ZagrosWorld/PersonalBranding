---
title: "Your Agents Need a Save Button"
speaker: [Hamza Tahir]
company: ZenML
date: 2026-07-18
url: https://www.youtube.com/watch?v=bZISsg7H7DA
batch: "Harness Engineering & Agent Surfaces"
format: talk + demo (~17 min)
tags: [checkpointing, replay, durable-runtime, what-if-analysis, cohort-evals, model-swap, tool-mocking, kitaru, zenml]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Harness Engineering & Agent Surfaces]]

# Your Agents Need a Save Button — Hamza Tahir (ZenML)

Coverage (audit 2026-11-07): all 476 caption segments, 0:00–17:06, read end to end from the saved JSON.

## TL;DR
- Traces are read-only telemetry "disconnected from the runtime". Variables in state, the file system in flight, code decisions and the code itself are lost ([0:31](https://youtu.be/bZISsg7H7DA?t=31)).
- A **save button** means the durable runtime under the harness checkpoints each step: code, artifacts and environment (Docker image or sandbox) alongside the OTel spans.
- This enables **replay and what-if** questions: swap the model, mock or degrade a tool, and replay from a checkpoint while skipping the unchanged earlier steps.
- Loop: **checkpoint → replay → diff → decide** on production cohorts (expensive, long or risky runs). Diff the forks side by side, then have an agent read the cohort JSON through the MCP server to analyze it.
- Demo, a chargeback-refund support agent: a single replay with GPT-5 Nano looked cheaper with the same outcome, but cohort analysis concluded "**don't ship**".
- He's honest that "having a naive model swap usually or often times doesn't work". He cites a Braintrust "false economy" study and τ-bench consistency, so "one replay is just an anecdote".

## The problem
You can't ask "What if it had done a different thing? Would it have been cheaper? Would it have been faster?" without state ([0:00](https://youtu.be/bZISsg7H7DA?t=0)). Observability spans and execution aren't connected ([1:03](https://youtu.be/bZISsg7H7DA?t=63)).

## Solution architecture
```mermaid
flowchart LR
  H[Agent harness / framework] --> RT[Durable runtime: Kitaru<br/>checkpoint each step:<br/>code, artifacts, env]
  RT --> TR[OTel traces augmented]
  PROD[Production runs] --> COH[Cohort: expensive / long / risky]
  COH --> RP[Replay from checkpoint N<br/>swap model / mock tool]
  RT --> RP
  RP --> DF[Diff vs baseline<br/>cost, latency, decision artifacts]
  DF --> AN[Agent analysis via MCP<br/>over cohort JSON]
  AN --> DEC{Ship / route / hold}
  DEC --> HUM[Human in loop at the end]
```

## Additional source detail (audit)
- **Speaker role** ([5:02](https://youtu.be/bZISsg7H7DA?t=302)–[5:20](https://youtu.be/bZISsg7H7DA?t=320)): he is "one of the co-founders" of ZenML, a long-standing orchestration player. His name isn't spoken in the captions. Kitaru sits as a runtime layer below the harness and connects to traces.
- **Checkpoint inspection** ([5:30](https://youtu.be/bZISsg7H7DA?t=330)–[6:10](https://youtu.be/bZISsg7H7DA?t=370)): clicking a checkpoint shows its configuration, where it ran, the code it took, and its input and output artifacts.
- **Model-swap replay** ([7:00](https://youtu.be/bZISsg7H7DA?t=420)–[7:40](https://youtu.be/bZISsg7H7DA?t=460)): replaying from a given tool call with GPT-5 Nano launched a new execution ("from 71", as captioned). The first three checkpoints were skipped because their state was already stored.
- **Tool-mock replay** ([8:00](https://youtu.be/bZISsg7H7DA?t=480)–[8:40](https://youtu.be/bZISsg7H7DA?t=520)): the `lookup policy` tool was mocked with another function in the code base, holding the model constant. Because the runtime has the code, these experiments are easy.
- **Diff outcome detail** ([10:00](https://youtu.be/bZISsg7H7DA?t=600)–[10:40](https://youtu.be/bZISsg7H7DA?t=640)): in all three runs the agent restricted the chargeback ("count charge" in captions). The baseline and the model-swap fork ended as "needs review". The mocked-policy fork ended as "safe to answer". Both forks used fewer input and output tokens.
- **Cohort replay** ([11:04](https://youtu.be/bZISsg7H7DA?t=664)–[12:00](https://youtu.be/bZISsg7H7DA?t=720)): cohorts are selected, for example sorted by cost. A cohort command ("replay many", as captioned) emits JSON. He doesn't run it live ("this is going to take a while"). An agent analyzes the JSON through the Kitaru MCP server, which matters at "thousands" of runs.
- **Cost caveat** ([14:55](https://youtu.be/bZISsg7H7DA?t=895)–[15:05](https://youtu.be/bZISsg7H7DA?t=905)): cohort replays "can get very expensive", so choose carefully what to replay.
- **Verdict caveat** ([16:00](https://youtu.be/bZISsg7H7DA?t=960)–[16:15](https://youtu.be/bZISsg7H7DA?t=975)): the "don't ship" applies to this data. "This might be different for your data." Kitaru is open source and free to use. No Q&A.

## Numbers (speaker claims and citations)
- He cites DoorDash (blog "on the 1st of June"): from hours to "5 minutes" with hundreds of simulations, "90% less hallucinations", "two points within" production ([4:14](https://youtu.be/bZISsg7H7DA?t=254)). This is secondhand.
- He cites τ-bench: "a model that passes 60% of the time is only self-consistent about a quarter of the time" ([14:09](https://youtu.be/bZISsg7H7DA?t=849)).
- Demo: the replay skipped the first three checkpoints; the cheaper forks used fewer tokens.

## What failed / tried first
- Read-only traces in a separate tool.
- A naive model swap judged on cost alone: "there could be a false economy" ([14:09](https://youtu.be/bZISsg7H7DA?t=849)). The demo's single-replay success was overturned by the cohort.

## Lessons
- Start from real production state, not synthetic data.
- Never ship on one or two replays; analyze cohorts.
- Judge value created, not just tokens saved.
- Use agents to analyze large replay sets, and keep a human at the end.

## Quotes
- "save allows you to replay" ([1:35](https://youtu.be/bZISsg7H7DA?t=95))
- "checkpoint replay diff decide" ([3:42](https://youtu.be/bZISsg7H7DA?t=222))
- "one replay is just an anecdote" ([14:39](https://youtu.be/bZISsg7H7DA?t=879))

## Tools and companies
Kitaru (ZenML's new open-source runtime; "Kitaro" and "Guitar Ru" in captions), ZenML, OpenTelemetry ("Odel" in captions), GPT-5 Nano, MCP, DoorDash (cited blog), Braintrust (cited study), τ-bench ("towel bench" in captions), Docker.

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Reliable AI:** an honest vendor talk, since its own demo ends in "don't ship". Cohort replay is the right standard for model-swap decisions.
- **Software factory:** checkpointed steps plus replay are the same thesis as [[The Log Is the Agent - Omnara]], and sim-on-production-state echoes [[SimulationMaxxing - How Nubank Ships Agents 20x Faster]].
- **Personal brand:** one-replay-is-an-anecdote is a strong evals line.
- **Founder:** before switching to a cheaper model, replay a sample of real sessions and compare the outcomes.

## Key concepts
[[Agent checkpointing]] · [[Replay and what-if analysis]] · [[Cohort evals]] · [[False economy of model swaps]] · [[Durable runtime]]

## Open questions
- What does checkpointing cost in storage and latency? (not covered)
- How are side-effecting tools handled during replay? (mocking shown; real side effects not discussed)

## References
- Talk: https://www.youtube.com/watch?v=bZISsg7H7DA
