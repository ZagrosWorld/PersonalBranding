---
title: "Why 99% Accurate Browser Agents Still Fail"
speaker: ["Derek Meegan"]
company: Browserbase
date: 2026-10-02
url: https://www.youtube.com/watch?v=5xi_S1f9sDU
batch: "Browser Agents & Agent-Ready Web"
format: talk (~16.5 min, solo, slides with architecture walkthrough)
tags: [browser-agents, compounding-error, per-transaction-success, retries, deterministic-tools, verification, skills, browserbase]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Browser Agents & Agent-Ready Web]]

# Why 99% Accurate Browser Agents Still Fail — Derek Meegan (Browserbase)

He is a software engineer at Browserbase ([0:48](https://youtu.be/5xi_S1f9sDU?t=48)). The captions spell the name "Megan"; the spelling here is from the metadata.

Coverage: all 395 caption segments, 0:00–16:30, read end to end. No source gaps. One caption artifact: "deharing your agent" ([2:58](https://youtu.be/5xi_S1f9sDU?t=178)) most likely means de-harnessing (removing tailor-made tools); that reading is an inference.

## TL;DR
- **How agents act on the web** ([1:29](https://youtu.be/5xi_S1f9sDU?t=89)–[3:20](https://youtu.be/5xi_S1f9sDU?t=200)):
  - The model output is a probability distribution over actions, and the top action becomes a deterministic tool call.
  - Browser layers: network requests, DOM, screenshots, the accessibility tree, state (cookies, console, URL, tabs), and a JS/CDP runtime ([2:02](https://youtu.be/5xi_S1f9sDU?t=122)–[2:30](https://youtu.be/5xi_S1f9sDU?t=150)).
  - Three wiring strategies: a textual hybrid of DOM and accessibility tree; computer use with screenshots ([2:49](https://youtu.be/5xi_S1f9sDU?t=169)); and dynamic code execution ([3:00](https://youtu.be/5xi_S1f9sDU?t=180)). Production mostly uses the first, the second, or both.
- **Trajectory spectrum** ([3:20](https://youtu.be/5xi_S1f9sDU?t=200)–[4:00](https://youtu.be/5xi_S1f9sDU?t=240)): purpose-built (single task) → browser as an implementation detail (deep research, competitor analysis) → just-in-time arbitrary tasks. At scale, the focus is on **transactional workflows** ([4:02](https://youtu.be/5xi_S1f9sDU?t=242)–[4:29](https://youtu.be/5xi_S1f9sDU?t=269)).
- **Why production is hard:** "Cost accumulation is continuous while value realization is terminal" ([4:41](https://youtu.be/5xi_S1f9sDU?t=281)). "there is no partial credit" ([5:03](https://youtu.be/5xi_S1f9sDU?t=303)). At 99% per step, 100 steps gives an overall success rate of about **36%** ([5:26](https://youtu.be/5xi_S1f9sDU?t=326)–[5:34](https://youtu.be/5xi_S1f9sDU?t=334)). Math check: 0.99^100 ≈ 0.366.
- **Reframe:** profit = revenue − costs ([6:30](https://youtu.be/5xi_S1f9sDU?t=390)). Your agent is "just another line item" ([6:41](https://youtu.be/5xi_S1f9sDU?t=401)). Browserbase customers automate the web *on their customers' behalf*. Rank the goals as performance first, then cost, then maintainability ([7:42](https://youtu.be/5xi_S1f9sDU?t=462)). Once performance is achieved, the other two are engineering optimisations.
- **Measuring success:**
  - Use a concrete artifact: a confirmation email, an order ID or receipt, or a queryable record ([8:20](https://youtu.be/5xi_S1f9sDU?t=500)–[8:40](https://youtu.be/5xi_S1f9sDU?t=520)).
  - Measure **per transaction, not per run**. A 50% per-run agent with retries "climbs to 94%" ([8:54](https://youtu.be/5xi_S1f9sDU?t=534)–[9:06](https://youtu.be/5xi_S1f9sDU?t=546)). The math (1 − 0.5^4 ≈ 93.75%) matches 4 total attempts, while he says "up to four retries" (as captioned).
- **Cost:**
  - Per run, mostly model cost. He expects that share to shrink under open-model downward price pressure ([9:49](https://youtu.be/5xi_S1f9sDU?t=589)).
  - Infrastructure and compute, plus integration and tooling.
- **Maintenance:** observability of agent decisions *and* of what actually happened in the browser ([10:13](https://youtu.be/5xi_S1f9sDU?t=613)), developer time, and re-evaluation.
- **Risks** ([10:55](https://youtu.be/5xi_S1f9sDU?t=655)–[12:00](https://youtu.be/5xi_S1f9sDU?t=720)): the environment fights back (anti-bot, captioned "Antibbots"); tasks change; better methods appear ("an API tomorrow", but usually not); and models are "inherently indeterministic" ([11:54](https://youtu.be/5xi_S1f9sDU?t=714)).
- **Worked example: a health insurance portal** ([12:28](https://youtu.be/5xi_S1f9sDU?t=748)–[16:20](https://youtu.be/5xi_S1f9sDU?t=980)), downloading an explanation of benefits.
  - Start with a bare agent.
  - Add a deterministic download-and-retrieve tool.
  - Add an OCR verify tool that compares extracted entities with the system of record ([13:34](https://youtu.be/5xi_S1f9sDU?t=814)).
  - Move authentication out of the model into a reusable serverless function ([14:00](https://youtu.be/5xi_S1f9sDU?t=840)–[14:10](https://youtu.be/5xi_S1f9sDU?t=850)).
  - Add a **skill**, an SOP for the agent's critical path ([14:54](https://youtu.be/5xi_S1f9sDU?t=894)–[15:08](https://youtu.be/5xi_S1f9sDU?t=908)).
  - Result: the agent's responsibility is limited to the genuinely ambiguous part. Close: "Now you're on call." ([16:27](https://youtu.be/5xi_S1f9sDU?t=987))

## Architecture
```mermaid
flowchart LR
  REQ[Request] --> AUTH[Serverless auth function]
  AUTH --> BR[Authenticated browser]
  BR --> AG[Agent runtime with skill: critical path SOP]
  AG --> DL[Deterministic download tool]
  DL --> VER[OCR verify vs system of record]
  VER -->|fail| RETRY[Retry within transaction]
  RETRY --> AG
  VER -->|pass| ART[Artifact: EOB file]
```

## Evidence
The numbers are arithmetic thought experiments (99%^100, retries), not measured production data. The portal architecture is presented as a walkthrough; the captions don't show any metrics for it.

## Lessons
- Take steps out of the model: deterministic tools, auth and verification.
- Verify against an authoritative artifact.
- Measure success per transaction, with retries.

## Quotes
- "Cost accumulation is continuous while value realization is terminal." ([4:41](https://youtu.be/5xi_S1f9sDU?t=281))
- "there is no partial credit" ([5:03](https://youtu.be/5xi_S1f9sDU?t=303))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Beginner:** a small error rate per step adds up over many steps, so reduce how many steps the AI has to decide.
- **Practitioner:** the compounding-error math is the argument for keeping steps deterministic where possible and agentic only where necessary. Note that independence is a simplifying assumption.
- **Reliable AI / software factory:** the verify tool against a system of record is the key reliability primitive.
- **Batch link:** contrasts with Kushan Raj's representation fix. Both shrink step counts.

## Key concepts
[[Compounding error]] · [[Per-transaction success]] · [[Deterministic tools]] · [[Agent verification]] · [[Browser agents]] · [[Agent skills]]

## Open questions
- What are real per-transaction rates on Browserbase workloads? None were given.

## References
- Talk: https://www.youtube.com/watch?v=5xi_S1f9sDU
