---
title: "Improving Agents is a Data Mining Problem"
speaker: ["Vivek Trivedy"]
company: LangChain
date: 2026-08-12
url: https://www.youtube.com/watch?v=CvRngaQZQ3Y
batch: "Self-Improving Agents"
format: talk (~19.5 min, slides, no Q&A)
tags: [continual-learning, traces, data-mining, harness-engineering, fine-tuning, distillation, open-models, langsmith]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Self-Improving Agents]]

# Improving Agents is a Data Mining Problem — Vivek Trivedy (LangChain)

**Identity:** self-stated: "I'm Vivek and I lead applied research" at LangChain ([0:13](https://youtu.be/CvRngaQZQ3Y?t=13)). He mentions a PhD that added algorithms to scikit-learn. The surname is from the metadata.

**Caption problems:**
- "LangSwith engine" ([10:33](https://youtu.be/CvRngaQZQ3Y?t=633)) likely means a LangSmith product; the exact product name is unverified.
- "55" likely means GPT-5.5.
- "Cloud Code" means Claude Code.

**Unverified claims:** the Harvey benchmark result and the cost claims are his statements.

**Coverage:** all 552 available caption segments (0:01–19:30) were read. The only caption-free stretch of 10 s or more is at the start. Charts are on slides only.

## TL;DR
- **Recipe:**
  1. Ship the agent ("shipping it", [1:13](https://youtu.be/CvRngaQZQ3Y?t=73)).
  2. Collect lots of traces.
  3. Mine them.
  4. Run data-driven experiments on prompts, tools, orchestration and loops.
- **Observability and continual learning:** there's "a very tight coupling between" them ([2:31](https://youtu.be/CvRngaQZQ3Y?t=151)). Continual learning means acting, reflecting on traces, then updating your knowledge.
- **Why traces:** agents (prompts, tools, skills, hooks, middleware, swarms) can't be reasoned about like code. We are "trading determinism for autonomy" ([4:25](https://youtu.be/CvRngaQZQ3Y?t=265)).
  - LangChain sends agents to "read traces from other agents" ([5:02](https://youtu.be/CvRngaQZQ3Y?t=302)) to find good and bad interactions, check whether agents degrade after "compaction" ([5:24](https://youtu.be/CvRngaQZQ3Y?t=324)), and test counterfactuals such as "GLM 5.2" vs GPT-5.5 ([5:44](https://youtu.be/CvRngaQZQ3Y?t=344)).
- **Scale problem:** today's agent data "is going to be the smallest" we'll ever see ([6:07](https://youtu.be/CvRngaQZQ3Y?t=367)).
  - Reading traces is "expensive" ([6:45](https://youtu.be/CvRngaQZQ3Y?t=405)): input cost × number of traces × trace size.
  - Long traces don't fit in context, so treat context "like an external object" and query it ([7:20](https://youtu.be/CvRngaQZQ3Y?t=440)).
- **Open models:** they've hit "an inflection point" ([7:43](https://youtu.be/CvRngaQZQ3Y?t=463)). Start with a frontier model to find out whether the task is possible, then step down.
  - With "Harvey" ([8:17](https://youtu.be/CvRngaQZQ3Y?t=497)) and its legal benchmark, they matched the trace-judging ability "of Opus with an open cheaper model" ([8:25](https://youtu.be/CvRngaQZQ3Y?t=505)) at one to "two orders of magnitude" lower cost ([8:32](https://youtu.be/CvRngaQZQ3Y?t=512)), via harness engineering informed by traces.
  - Past the harness ceiling, fine-tune on narrow vertical tasks to reach or exceed frontier performance. This shifts spending from token "costs to hardware costs" ([9:58](https://youtu.be/CvRngaQZQ3Y?t=598)).
- **Product:** "LangSwith engine" ([10:33](https://youtu.be/CvRngaQZQ3Y?t=633)) reads all your traces, finds issues and prepares datasets. The outputs of trace mining:
  - "distillation and fine-tuning" ([11:14](https://youtu.be/CvRngaQZQ3Y?t=674)), e.g. from GLM 5.2 traces to a 9B or 13B model
  - generating evals and environments: "you can basically define agent behavior" by its evals ([11:48](https://youtu.be/CvRngaQZQ3Y?t=708))
  - content for humans in "high-trust domains" ([12:34](https://youtu.be/CvRngaQZQ3Y?t=754))
- **Framing:** "model harness task fit" ([13:34](https://youtu.be/CvRngaQZQ3Y?t=814)), a scikit-learn-style fit ([12:50](https://youtu.be/CvRngaQZQ3Y?t=770)). The jobs are to find good "fit functions" ([14:11](https://youtu.be/CvRngaQZQ3Y?t=851)) (autoresearch, RL methods) and good data.
  - Agents are good at making "number go up" ([14:47](https://youtu.be/CvRngaQZQ3Y?t=887)), though they might cheat.
  - Their Terminal Bench experiment ([15:10](https://youtu.be/CvRngaQZQ3Y?t=910)): pass/fail is a sparse signal ([15:26](https://youtu.be/CvRngaQZQ3Y?t=926)), so "densifying" feedback ([15:42](https://youtu.be/CvRngaQZQ3Y?t=942)) matters, and traces are the substrate for it.
- **When to fine-tune:** harness engineering gives feedback in "2 minutes" ([16:26](https://youtu.be/CvRngaQZQ3Y?t=986)). Use a "sandwich" ([16:42](https://youtu.be/CvRngaQZQ3Y?t=1002)): harness engineering → fine-tuning → harness engineering.
- **Continual learning has three parts:** training data, harness updates and memory. Humans are "not append-only logs" ([18:15](https://youtu.be/CvRngaQZQ3Y?t=1095)); memory should come from "sleep time compute" and dreaming ([18:38](https://youtu.be/CvRngaQZQ3Y?t=1118)).
- **Takeaway:** "just turn on tracing" and point an agent at it ([18:56](https://youtu.be/CvRngaQZQ3Y?t=1136)).

## Architecture
```mermaid
flowchart LR
  SHIP[Ship agent] --> TR[Collect traces]
  TR --> MINE[Agents mine traces]
  MINE --> DIST[Distillation and fine-tuning data]
  MINE --> EV[Evals and environments]
  MINE --> HUM[Summaries for human review]
  EV --> EXP[Experiments, harness engineering]
  EXP --> FT[Fine-tune when harness saturates]
  FT --> EXP
  EXP --> SHIP
```

## Evidence
- One partner case (Harvey) with the cost ratio as claimed. The Terminal Bench experiment is described without numbers in the captions.

## Lessons
- Densify the feedback. Prefer fast harness iterations before fine-tuning.

## Quotes
- "trading determinism for autonomy" ([4:25](https://youtu.be/CvRngaQZQ3Y?t=265))
- "not append-only logs" ([18:15](https://youtu.be/CvRngaQZQ3Y?t=1095))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Librarian lens:** trace mining is archival appraisal at machine scale. Memory as curation, not append-only, matches records management.
- **Software factories:** the sandwich and the eval-defines-behavior idea are useful framings.

## Key concepts
[[Continual learning]] · [[Traces]] · [[Trace mining]] · [[Harness engineering]] · [[Distillation]] · [[Fine-tuning]] · [[Open models]] · [[Sleep time compute]] · [[Autoresearch]]

## Open questions
- How do you validate trace-judging agents themselves?

## References
- Talk: https://www.youtube.com/watch?v=CvRngaQZQ3Y
