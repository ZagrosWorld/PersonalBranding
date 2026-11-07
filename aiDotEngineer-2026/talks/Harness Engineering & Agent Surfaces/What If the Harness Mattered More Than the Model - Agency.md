---
title: "What if the harness mattered more than the model?"
speaker: [Aditya Bhargava]
company: Etsy
date: 2026-07-07
url: https://www.youtube.com/watch?v=2e9ANoOEn28
batch: "Harness Engineering & Agent Surfaces"
format: talk + live coding (~32 min)
tags: [harness-engineering, open-models, local-models, agency-language, interrupts, partial-function-application, react-loop, subagents, gepa, harnessbench]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Harness Engineering & Agent Surfaces]]

# What If the Harness Mattered More Than the Model? — Aditya Bhargava (Etsy)

The name comes from the metadata title. In the captions he introduces himself as "Audit" and the sign-off is rendered "Aditya Parikh"; he says he wrote *Grokking Algorithms*.

Coverage (audit 2026-11-07): all 815 caption segments, 0:01–32:00, read end to end from the saved JSON. A talk with no Q&A.

## TL;DR
- He pushes back on the models-are-so-good-keep-the-harness-simple view, because that makes us reliant on proprietary models that can't run locally. Instead, build a harness good enough that **local open-source models** approach frontier performance ([1:04](https://youtu.be/2e9ANoOEn28?t=64)).
- Evidence: **HarnessBench** (106 tasks), same model and same evaluation, different harnesses, scored "from 52.4% to 76.2%". The **harness matters more for weaker models** ([2:08](https://youtu.be/2e9ANoOEn28?t=128)).
- His second controversial take is that good harnesses need **language-level support**. He spent about 6 months building **Agency**, a TypeScript-like language with some Python syntax for building agents.
- A seven-step harness ladder on one bug (median of an even-length list):
  1. Bare model: can't read the file.
  2. Tools: any function becomes a tool, with the docstring as its description. Unsafe file access is blocked by default.
  3. Handlers for **interrupts**: human approval. Safe but slow.
  4. **Partial function application**: lock the directory argument so the LLM can't even see it. Safe and autonomous.
  5. **ReAct loop**: read, run tests, observe, repeat until green.
  6. **Subagents as plain functions**: coding agent plus Wikipedia agent, run in parallel.
  7. **Self-optimization**: mark variables `optimize` and run the built-in GEPA optimizer against a goal (baseline objective 0.2).
- Killer feature: interrupts really **pause and resume** execution, even inside loops, tool calls or subagents. The state can be serialized and resumed "a week later".

## The problem
Dependence on a handful of model labs. Agents need capability to act, but "not so much capability that they do something unsafe" ([6:47](https://youtu.be/2e9ANoOEn28?t=407)). Too many unrelated tools in context make agents pick the wrong one ([24:35](https://youtu.be/2e9ANoOEn28?t=1475)).

## Solution architecture
```mermaid
flowchart TB
  M[1 Model only] --> T[2 Tools: any function,<br/>docstring = description]
  T --> H[3 Interrupt handlers<br/>human approval]
  H --> P[4 Partial function application<br/>lock dir arg → safe + autonomous]
  P --> R[5 ReAct loop<br/>read → run tests → observe → repeat]
  R --> S[6 Subagents as functions<br/>coding agent ‖ Wikipedia agent]
  S --> O[7 GEPA optimizer<br/>optimize-marked prompts vs goal]
  subgraph Runtime[Agency runtime]
    PR[Pause/resume anywhere<br/>serializable execution]
    LG[Built-in logs + log viewer]
  end
```

## Additional source detail (audit)
- **Speaker** ([0:01](https://youtu.be/2e9ANoOEn28?t=1)): staff engineer at Etsy and Etsy's "IC initiative lead for agent of commerce" (as captioned; probably agentic commerce).
- **Agency basics** ([8:20](https://youtu.be/2e9ANoOEn28?t=500)–[11:40](https://youtu.be/2e9ANoOEn28?t=700)): the entry point is `node main`. The first program passes a prompt string to the `llm` function and prints the result. The tool demo is `greet`: the JSON schema comes from the function, and the docstring becomes the description. The built-in log viewer shows the tool call, its parameters and the response.
- **Default-deny error** ([12:17](https://youtu.be/2e9ANoOEn28?t=737)–[13:00](https://youtu.be/2e9ANoOEn28?t=780)): running read/write tools without a handler crashes with "interrupt standard read was not handled", shows the message "Are you sure you want to read this file?" with the file name, and points to the handlers guide. The handler uses a `handle` block plus the built-in `input` function for approval.
- **ReAct run** ([18:30](https://youtu.be/2e9ANoOEn28?t=1110)–[20:30](https://youtu.be/2e9ANoOEn28?t=1230)): the agent reads both files, runs the tests (they fail), writes the fix, and reruns to confirm success.
- **Subagent demo** ([21:30](https://youtu.be/2e9ANoOEn28?t=1290)–[23:40](https://youtu.be/2e9ANoOEn28?t=1420)): the prompt is to fix the failing test, then research Jensen's inequality for medians with the Wikipedia agent and explain it as a limerick (captioned "network form"). Sub-agents run in parallel, and callbacks print tool calls.
- **Optimizer demo** ([25:30](https://youtu.be/2e9ANoOEn28?t=1530)–[27:40](https://youtu.be/2e9ANoOEn28?t=1660)): very bare initial prompts, with the goal "Fix the bug in median.py using TDD". It finds the prompts to optimize, runs a baseline (objective 0.2), and in the earlier full run hit the objective in iteration one with a rewritten prompt. Agency has "a few optimizers built in"; GEPA is one.

## Numbers (speaker claims)
- HarnessBench: 106 tasks; scores ranged from 52.4% to 76.2%, "more than a 20-point difference, and only the harness changed" ([2:08](https://youtu.be/2e9ANoOEn28?t=128)).
- Agency is about 6 months old.
- Optimizer baseline objective 0.2; it reached the objective "in the first iteration" on his earlier run ([27:14](https://youtu.be/2e9ANoOEn28?t=1634)).

## What failed / tried first
- "none of the existing tools or frameworks of were able to do what I wanted" ([3:09](https://youtu.be/2e9ANoOEn28?t=189)).
- The PFA step agent proposed a fix but asked permission rather than editing; the ReAct loop fixed that.
- Other frameworks make subagents "their own concept and make them kind of hard to grasp" ([22:32](https://youtu.be/2e9ANoOEn28?t=1352)).

## Lessons
- Constrain capability by shaping tool signatures (PFA), not only by approval prompts.
- Destructive or sensitive standard-library functions should interrupt by default.
- Feedback loops (tests) turn proposals into verified changes.
- Group tools under subagents to keep each context clean.
- Replace guess-and-check prompt tuning with an optimizer and an objective.

## Quotes
- "for weaker models, the harness matters more" ([2:08](https://youtu.be/2e9ANoOEn28?t=128))
- "I think building a good harness actually requires language-level support" ([3:40](https://youtu.be/2e9ANoOEn28?t=220))
- "Partial function application is a really great way to constrain the capabilities of your agent." ([16:42](https://youtu.be/2e9ANoOEn28?t=1002))
- "in agency, a sub-agent is just another function" ([22:32](https://youtu.be/2e9ANoOEn28?t=1352))

## Tools and companies
Agency (agencylang.com; installed with npm, plus an API key), HarnessBench (paper), GEPA ("Japa" in the auto-caption), the ReAct pattern, Claude Code / Opus (used as his example of what agent vs harness means), Wikipedia search tool, Etsy, ducktyped.org, Bluesky. An Alan Kay quote is cited.

## Q&A
None recorded.

## Our analysis: layered context for Mahdi
- **Reliable AI:** PFA is a neat, testable safety primitive, the code-level twin of narrow agent scope in [[How Secrets Leak Through AI Agents]].
- **Software factory:** HarnessBench's 20+ point spread is the evidence behind investing in our own harness. Pairs with [[Harness Engineering - Humans Steer, Agents Execute]].
- **Personal brand:** harness over model, for local-first independence, is a good fit for an Iran-based builder facing API access limits.
- **Founder:** a strong harness on local open models could cut cost and dependency for an offline survival app.
- **Caveat:** the demo is a toy bug, and Agency is new. The HarnessBench numbers come from a paper he cited, not his own work.

## Key concepts
[[Harness over model]] · [[HarnessBench]] · [[Partial function application]] · [[Interrupts and resumable execution]] · [[ReAct loop]] · [[GEPA]]

## Open questions
- Do local models close the gap on real tasks with the Agency harness? (his stated goal, not shown)

## References
- Talk: https://www.youtube.com/watch?v=2e9ANoOEn28
- agencylang.com
