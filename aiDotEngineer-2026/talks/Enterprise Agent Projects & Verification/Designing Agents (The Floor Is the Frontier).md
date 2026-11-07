---
title: "Designing Agents (The Floor Is the Frontier)"
speaker: ["Ben Hylak"]
company: Raindrop
date: 2026-08-12
url: https://www.youtube.com/watch?v=jHMiYtjoJfA
batch: "Enterprise Agent Projects & Verification"
format: talk (~19 min; planned Q&A dropped for time)
tags: [floor-raising, evals-as-code, issue-detection, production-monitoring, clusters-vs-issues, code-mode-classifiers, anomaly-detection]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Enterprise Agent Projects & Verification]]

# Designing Agents (The Floor Is the Frontier) — Ben Hylak (Raindrop)

Coverage (audit 2026-11-07): all 612 caption segments, 0:01–19:27, read end to end from the saved JSON. The planned Q&A didn't happen (time ran out).

## TL;DR
- In practice, "there's really not that much continual learning" in real products. Eval advice is still "stuck in this chatbot era" (1,000-item datasets) that "break as soon as you have a new model" or harness. Avoid "theater" and "big eval".
- **Benchmark maxer vs floor raiser:** companies borrow lab language but have different responsibilities. The **ceiling** is the most surprising capability; the **floor** is the worst thing your agent can do (recommend a competitor, delete data, send an AI slop email). The floor is what breaks trust (he cites the "4o" sycophancy episode, captioned "400 kind of psychophancy").
- Responsibility depends on the product shape: tab-complete (easy to delete) → Claude Code/Codex (user error is plausible) → Devin → AI doctors.
- **Offline evals should look like code:** unit and end-to-end tests run locally (Sentry's Vitest evals; OpenAI calls these "macro evals"). Managed prompt playgrounds are rare now because "the prompt is actually like the whole thing now".
- Floor raising has three parts: discover unknown issues; for each, know **when it started** and **what percentage of users** it affects; choose an approach by user count (experiments on a free-tier sample at scale, not with 5 users).
- Three tactical lessons:
  1. **Clusters are not issues.** They're hard to track over time, have no boundary control, and group different root causes together ("wrong price quoted" vs "wrong refund calculated").
  2. **Code mode scales for traces:** write classifiers and run them in a sandbox at production scale.
  3. **Agents are bad at anomaly detection:** find anomalies deterministically (e.g. keyword frequency spikes), then have agents investigate.
- Raindrop provides issue detection for agents ("like Sentry"), fix verification and simulation. They also make the open-source Workshop tracing tool and howtoeval.com.

## The problem
Agents get creative when blocked ("decompile this"), which can be "catastrophic" ([3:08](https://youtu.be/jHMiYtjoJfA?t=188)). Teams won't delay a model upgrade two weeks to update eval sets.

## Solution architecture
```mermaid
flowchart LR
  T[Production traces] --> D[Deterministic signals: keyword frequency, classifiers in sandbox]
  D --> AN[Anomaly found]
  AN --> AG[Agent investigates root cause]
  AG --> IS[Issue: start time + % users]
  IS --> FX[Fix]
  FX --> TE[Evals as code: unit/e2e tests locally]
  TE --> SIM[Verify/simulate before prod]
  SIM --> T
```

## Additional source detail (audit)
- Ben Hylak is CTO and co-founder of Raindrop ([5:21](https://youtu.be/jHMiYtjoJfA?t=321)).
- Workshop is recommended for self-healing loops: "if there's anything it can't do, uh your agent can just like add it" ([6:09](https://youtu.be/jHMiYtjoJfA?t=369)–[6:40](https://youtu.be/jHMiYtjoJfA?t=400)).
- The howtoeval.com quiz asks whether your users are domain experts, and whether the agent replaces or augments them ([9:12](https://youtu.be/jHMiYtjoJfA?t=552)–[9:40](https://youtu.be/jHMiYtjoJfA?t=580)).
- On novelty: an issue that "started yesterday" makes you ask what changed (the model, something downstream). Three users versus 100,000 changes the priority ([13:17](https://youtu.be/jHMiYtjoJfA?t=797)–[14:17](https://youtu.be/jHMiYtjoJfA?t=857)).
- His first question to customers is "How many users do you have?" ([14:17](https://youtu.be/jHMiYtjoJfA?t=857)).

## Numbers
- Customers range from "five" users to "10, 20, 100 million" messages a day. "thousands of people" use Workshop. No measured results.

## What failed / tried first
- Large static eval datasets.
- Tool-call assertions that broke after a harness switch ("now 80% of your evals suck", rhetorical).
- Naive trace clustering, including by competitors.

## Lessons
- Prioritize issues by novelty and reach.
- Keep evals in the repo.
- Use deterministic detection with agentic investigation.

## Quotes
- "you want more safety but you you don't want theater" ([4:39](https://youtu.be/jHMiYtjoJfA?t=279))
- "the floor is like what is the worst thing your agent can do?" ([10:20](https://youtu.be/jHMiYtjoJfA?t=620))
- "agents are very, very bad at anomaly detection" ([18:38](https://youtu.be/jHMiYtjoJfA?t=1118))

## Tools and companies
Raindrop, Workshop (open source), howtoeval.com, Sentry (Vitest evals), OpenAI, Claude Code, Codex, Cursor, Devin, Vercel, Speak, Framer (named customers), "Fable" (model, as captioned).

## Q&A
None; time ran out.

## Our analysis: layered context for Mahdi
- **Reliable AI:** the floor/ceiling framing is the clearest risk vocabulary in the corpus. It complements Sonar's verification loops in [[In the Land of AI Agents, the Verifiers Are King]].
- **Software factory:** our verify_deep is a code eval, the right approach per this talk.
- **Personal brand:** "Clusters are not issues" is a contrarian post.
- **Founder:** with few users, skip A/B tests and focus on floor issues.

## Key concepts
[[Floor raising]] · [[Evals as code]] · [[Clusters are not issues]] · [[Deterministic anomaly detection]]

## Open questions
- The slides he skipped at the end weren't presented.

## References
- Talk: https://www.youtube.com/watch?v=jHMiYtjoJfA
- https://howtoeval.com
