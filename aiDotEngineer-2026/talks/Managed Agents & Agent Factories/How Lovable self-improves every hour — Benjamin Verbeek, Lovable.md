---
title: "How Lovable self-improves every hour"
speaker: ["Benjamin Verbeek"]
company: Lovable
date: 2026-06-02
url: https://www.youtube.com/watch?v=KA5kPbdkK2E
batch: "Managed Agents & Agent Factories"
format: talk (~18.5 min, slides, no Q&A in captions)
tags: [continual-learning, stuck-detection, knowledge-injection, holdout-ablation, agent-feedback-tool, self-improving-product]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Managed Agents & Agent Factories]]

# How Lovable self-improves every hour — Benjamin Verbeek (Lovable)

Name is captioned "Benjamin van Beek". Metadata gives Verbeek, and he self-identifies as member of "technical staff of Lovable" ([0:35](https://youtu.be/KA5kPbdkK2E?t=35)). Caption issues: "ripples" probably means repos, "fixing tent" probably fixing intent, "end bar" is env var, "Frame Motion" is Framer Motion, "event tool" is the vent tool, and "Lava" is Lovable. Growth and metric claims are his own, and the metric charts were shown on slides with no numbers spoken. **Coverage:** I read all 558 available caption segments (0:15–18:43). There are no caption-free stretches of 10 s or more. Slides were not seen. He skipped one slide ("I will skip this one").

## TL;DR
- Goal: "continuous learning" at scale ([1:00](https://youtu.be/KA5kPbdkK2E?t=60)) so a mistake happens once, never again. Users explain "same thing over and over" ([1:11](https://youtu.be/KA5kPbdkK2E?t=71)) is the failure to eliminate.
- Context: Lovable "coined the term vibe" coding ([1:33](https://youtu.be/KA5kPbdkK2E?t=93)) and builds for "the 99% who can't code" ([2:37](https://youtu.be/KA5kPbdkK2E?t=157)). It grew from "a few thousand users" ([3:34](https://youtu.be/KA5kPbdkK2E?t=214)) to "over 200,000 projects per day" ([3:36](https://youtu.be/KA5kPbdkK2E?t=216)). On his first day "GitHub banned us" for creating too many repos ([3:51](https://youtu.be/KA5kPbdkK2E?t=231)).
- Non-technical users hit a technical block and walk away ([4:38](https://youtu.be/KA5kPbdkK2E?t=278)). The goal is that nobody gets permanently stuck ([4:57](https://youtu.be/KA5kPbdkK2E?t=297)).
- Mechanism 1: a "Stack Overflow" for Lovable ([7:01](https://youtu.be/KA5kPbdkK2E?t=421)).
  - An "LLM judge" ([5:46](https://youtu.be/KA5kPbdkK2E?t=346)) flags stuck sessions: repeated asks, complaints, explicit failures, abandonment.
  - Stuck→unstuck transitions are high-signal samples. Example: laggy scroll whose real cause was overlay text with "individual gradients" ([8:11](https://youtu.be/KA5kPbdkK2E?t=491)).
  - The question asked of each sample: what should have been injected at the start? That becomes a "Stack Overflow knowledge entry" ([8:53](https://youtu.be/KA5kPbdkK2E?t=533)), with "clustering" ([8:57](https://youtu.be/KA5kPbdkK2E?t=537)) to avoid overfitting.
  - An "external reviewer" agent ([9:18](https://youtu.be/KA5kPbdkK2E?t=558)), with a human if uncertain, runs a quick eval.
  - A "lightweight model" ([9:47](https://youtu.be/KA5kPbdkK2E?t=587)) injects entries at runtime. A sample gets "a blank" ([9:58](https://youtu.be/KA5kPbdkK2E?t=598)) as a holdout, so they can compare project success and up- or down-weight each entry.
  - Entries get "stale" with new models and features ([10:35](https://youtu.be/KA5kPbdkK2E?t=635)–[10:39](https://youtu.be/KA5kPbdkK2E?t=639)). Pruning avoids "context rot" ([10:55](https://youtu.be/KA5kPbdkK2E?t=655)).
  - Results are early and charted, not numbered: fewer stuck messages and more people who "deploy" ([11:17](https://youtu.be/KA5kPbdkK2E?t=677)). Top models in the internal ranking use this knowledge.
- Mechanism 2: unsolvable-without-a-fix issues. The agent gets a "vent tool" ([13:36](https://youtu.be/KA5kPbdkK2E?t=816)) to complain to its creators, prompted to fire only when really frustrated, unlike external reviewers with "low signal-to-noise" ([13:14](https://youtu.be/KA5kPbdkK2E?t=794)).
  - Vents go to Slack. Example: "Frame Motion's TypeScript" types ([14:42](https://youtu.be/KA5kPbdkK2E?t=882)).
  - The "copy tool" ([15:26](https://youtu.be/KA5kPbdkK2E?t=926)) failed on filenames with spaces: "20 complaints" in the first hour ([15:49](https://youtu.be/KA5kPbdkK2E?t=949)). The root cause was a macOS/WhatsApp "non-breaking space" ([16:10](https://youtu.be/KA5kPbdkK2E?t=970)).
  - An agent now dedupes vents, investigates, and is "creating a PR" ([17:02](https://youtu.be/KA5kPbdkK2E?t=1022)). Devs review and merge.
  - Vent spikes tracked an "incident" ([17:25](https://youtu.be/KA5kPbdkK2E?t=1045)), so the tool doubles as incident detection. The inline agent's intelligence is cheap compared with an external reviewer ([17:53](https://youtu.be/KA5kPbdkK2E?t=1073)).
  - The agent once gave "meta feedback" ([18:05](https://youtu.be/KA5kPbdkK2E?t=1085)): it was "ashamed" of what it sent ([18:10](https://youtu.be/KA5kPbdkK2E?t=1090)).

## Architecture
```mermaid
flowchart LR
  S[User sessions] --> J[LLM judge stuck detector]
  J --> T[Stuck to unstuck samples]
  T --> C[Cluster and write knowledge entry]
  C --> R[Reviewer agent eval]
  R --> KB[Lovable Stack Overflow bank]
  KB --> INJ[Lightweight injector with blank holdout]
  INJ --> A[Main agent]
  INJ --> AB[Compare success rerank prune]
  A --> V[Vent tool]
  V --> SL[Slack]
  SL --> FX[Triage agent opens PR]
  FX --> DEV[Dev review and merge]
```

## Evidence
- Anecdotes and charts. The metric directions are spoken, but no numbers are. 20 complaints in the first hour is the only spoken count.

## Lessons
- Build a holdout into knowledge injection so stale advice is measured and pruned.
- Let the in-loop agent report environment faults, because it holds the context that users and external reviewers don't.

## Quotes
- "It gets stale whenever a new model is released." ([10:35](https://youtu.be/KA5kPbdkK2E?t=635)) Partial; the rest is paraphrased.

## Q&A
None in captions.

## Our analysis: layered context for Mahdi
- **Reliable AI:** "inject a blank" is a production A/B test of context, a rigorous pattern.
- **Software factories:** the vent→PR loop is a self-maintaining factory station that keeps humans at merge.

## Key concepts (prospective pages)
[[Continual learning]] · [[Stuck detection]] · [[Knowledge injection]] · [[Holdout ablation]] · [[Agent vent tool]] · [[Context rot]]

## Open questions
- How do they keep the vent tool from being gamed or flooded once the agent knows about it?

## References
- Talk: https://www.youtube.com/watch?v=KA5kPbdkK2E
